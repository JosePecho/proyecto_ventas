from collections.abc import Sequence
from typing import Any
from uuid import UUID, uuid4

from django.db import IntegrityError, transaction
from django.db.models import Count
from django.utils import timezone

from src.modules.surveys.domain.entities.encuesta import Encuesta, PreguntaEncuesta
from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.domain.enums.tipo_pregunta import TipoPregunta
from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository
from src.modules.surveys.infrastructure.persistence.django_models.encuesta_model import (
    EncuestaModel,
    OpcionPreguntaModel,
    PreguntaModel,
    RespuestaEncuestaModel,
    RespuestaPreguntaModel,
    SeleccionOpcionModel,
)
from src.modules.surveys.infrastructure.persistence.mappers.encuesta_mapper import EncuestaMapper
from src.shared.domain.exceptions.validation_exception import ValidationException


class DjangoEncuestaRepository(EncuestaRepository):
    def __init__(self):
        self._mapper = EncuestaMapper()

    def guardar_encuesta(self, encuesta: Encuesta) -> Encuesta:
        modelo = EncuestaModel.objects.filter(pk=encuesta.id).first()
        self._mapper.a_modelo(encuesta, modelo).save()
        return encuesta

    def buscar_por_id(self, encuesta_id: str) -> Encuesta | None:
        modelo = self._queryset().filter(pk=encuesta_id).first()
        return self._mapper.a_dominio(modelo) if modelo else None

    def listar(self, solo_publicadas: bool = False) -> Sequence[Encuesta]:
        queryset = self._queryset()
        if solo_publicadas:
            queryset = queryset.filter(estado=EstadoEncuesta.PUBLICADA.value)
        return [self._mapper.a_dominio(modelo) for modelo in queryset]

    def guardar_pregunta(self, encuesta_id: str, pregunta: PreguntaEncuesta) -> None:
        with transaction.atomic():
            encuesta = EncuestaModel.objects.select_for_update().get(pk=encuesta_id)
            if encuesta.estado != EstadoEncuesta.BORRADOR.value:
                raise ValidationException("Las preguntas solo se pueden cambiar en borrador")
            orden = encuesta.preguntas.count()
            modelo = PreguntaModel.objects.create(
                id=UUID(pregunta.id),
                encuesta=encuesta,
                texto=pregunta.texto,
                tipo=pregunta.tipo.value,
                obligatoria=pregunta.obligatoria,
                orden=orden,
            )
            OpcionPreguntaModel.objects.bulk_create(
                [
                    OpcionPreguntaModel(
                        id=UUID(opcion.id), pregunta=modelo, texto=opcion.texto, orden=orden_opcion
                    )
                    for orden_opcion, opcion in enumerate(pregunta.opciones)
                ]
            )

    def actualizar_pregunta(self, encuesta_id: str, pregunta: PreguntaEncuesta) -> None:
        with transaction.atomic():
            encuesta = EncuestaModel.objects.select_for_update().get(pk=encuesta_id)
            if encuesta.estado != EstadoEncuesta.BORRADOR.value:
                raise ValidationException("Las preguntas solo se pueden cambiar en borrador")
            if encuesta.respuestas.exists():
                raise ValidationException("No se pueden cambiar preguntas con respuestas registradas")
            modelo = (
                PreguntaModel.objects.select_for_update().filter(pk=pregunta.id, encuesta=encuesta).first()
            )
            if modelo is None:
                raise ValidationException("La pregunta no existe")
            modelo.texto = pregunta.texto
            modelo.tipo = pregunta.tipo.value
            modelo.obligatoria = pregunta.obligatoria
            modelo.save(update_fields=["texto", "tipo", "obligatoria"])
            modelo.opciones.all().delete()
            OpcionPreguntaModel.objects.bulk_create(
                [
                    OpcionPreguntaModel(id=UUID(opcion.id), pregunta=modelo, texto=opcion.texto, orden=orden)
                    for orden, opcion in enumerate(pregunta.opciones)
                ]
            )

    def eliminar_pregunta(self, encuesta_id: str, pregunta_id: str) -> None:
        with transaction.atomic():
            encuesta = (
                EncuestaModel.objects.select_for_update()
                .filter(pk=encuesta_id, estado=EstadoEncuesta.BORRADOR.value)
                .first()
            )
            if encuesta is None or encuesta.respuestas.exists():
                raise ValidationException("Las preguntas solo se pueden eliminar en borrador")
            pregunta = PreguntaModel.objects.filter(pk=pregunta_id, encuesta=encuesta).first()
            if pregunta is None:
                raise ValidationException("La pregunta no existe")
            pregunta.delete()
            for orden, restante in enumerate(
                PreguntaModel.objects.filter(encuesta=encuesta).order_by("orden", "id")
            ):
                if restante.orden != orden:
                    restante.orden = orden
                    restante.save(update_fields=["orden"])

    def tiene_respuestas(self, encuesta_id: str) -> bool:
        return RespuestaEncuestaModel.objects.filter(encuesta_id=encuesta_id).exists()

    def ya_respondio(self, encuesta_id: str, usuario_id: int) -> bool:
        return RespuestaEncuestaModel.objects.filter(encuesta_id=encuesta_id, usuario_id=usuario_id).exists()

    def guardar_respuesta(
        self, encuesta_id: str, usuario_id: int, respuestas: dict[str, dict[str, Any]]
    ) -> None:
        try:
            with transaction.atomic():
                encuesta = EncuestaModel.objects.select_for_update().get(pk=encuesta_id)
                ahora = timezone.now()
                if (
                    encuesta.estado != EstadoEncuesta.PUBLICADA.value
                    or encuesta.fecha_inicio
                    and ahora < encuesta.fecha_inicio
                    or encuesta.fecha_fin
                    and ahora >= encuesta.fecha_fin
                ):
                    raise ValidationException("La encuesta ya no está disponible")
                respuesta = RespuestaEncuestaModel.objects.create(
                    id=uuid4(), encuesta=encuesta, usuario_id=usuario_id
                )
                preguntas = {
                    str(pregunta.id): pregunta
                    for pregunta in encuesta.preguntas.prefetch_related("opciones").all()
                }
                for pregunta_id, datos in respuestas.items():
                    pregunta = preguntas[pregunta_id]
                    texto = str(datos.get("texto") or "").strip()
                    opciones = datos.get("opciones") or []
                    if not texto and not opciones:
                        continue
                    respuesta_pregunta = RespuestaPreguntaModel.objects.create(
                        id=uuid4(), respuesta=respuesta, pregunta=pregunta, texto=texto
                    )
                    if opciones:
                        permitidas = set(
                            pregunta.opciones.filter(pk__in=opciones).values_list("id", flat=True)
                        )
                        if len(permitidas) != len(opciones):
                            raise ValidationException("Opción de respuesta inválida")
                        SeleccionOpcionModel.objects.bulk_create(
                            [
                                SeleccionOpcionModel(
                                    respuesta_pregunta=respuesta_pregunta, opcion_id=opcion_id
                                )
                                for opcion_id in permitidas
                            ]
                        )
        except IntegrityError as exc:
            if self.ya_respondio(encuesta_id, usuario_id):
                raise ValidationException("Ya registraste una respuesta para esta encuesta") from exc
            raise

    def consultar_resultados(self, encuesta_id: str) -> dict[str, Any]:
        encuesta = EncuestaModel.objects.get(pk=encuesta_id)
        total = encuesta.respuestas.count()
        preguntas = []
        for pregunta in encuesta.preguntas.prefetch_related("opciones").all():
            respuestas = RespuestaPreguntaModel.objects.filter(pregunta=pregunta)
            respondidas = respuestas.count()
            datos = {
                "pregunta": pregunta.texto,
                "tipo": TipoPregunta(pregunta.tipo),
                "total_respuestas": respondidas,
            }
            if pregunta.tipo == TipoPregunta.TEXTO.value:
                datos["respuestas_texto"] = list(
                    respuestas.exclude(texto="").order_by("id").values_list("texto", flat=True)
                )
            else:
                datos["opciones"] = []
                conteos = dict(
                    SeleccionOpcionModel.objects.filter(respuesta_pregunta__pregunta=pregunta)
                    .values_list("opcion_id")
                    .annotate(total=Count("id"))
                    .values_list("opcion_id", "total")
                )
                for opcion in pregunta.opciones.all():
                    cantidad = conteos.get(opcion.id, 0)
                    datos["opciones"].append(
                        {
                            "texto": opcion.texto,
                            "cantidad": cantidad,
                            "porcentaje": round(cantidad * 100 / respondidas, 1) if respondidas else 0,
                        }
                    )
            preguntas.append(datos)
        return {"encuesta": encuesta.titulo, "total_respuestas": total, "preguntas": preguntas}

    @staticmethod
    def _queryset():
        return EncuestaModel.objects.prefetch_related("preguntas__opciones").select_related("creador")
