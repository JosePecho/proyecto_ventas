from src.modules.surveys.domain.entities.encuesta import Encuesta, OpcionPregunta, PreguntaEncuesta
from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.domain.enums.tipo_pregunta import TipoPregunta
from src.modules.surveys.infrastructure.persistence.django_models.encuesta_model import (
    EncuestaModel,
)


class EncuestaMapper:
    @staticmethod
    def a_dominio(modelo: EncuestaModel) -> Encuesta:
        preguntas = [
            PreguntaEncuesta(
                id=str(pregunta.id),
                texto=pregunta.texto,
                tipo=TipoPregunta(pregunta.tipo),
                obligatoria=pregunta.obligatoria,
                opciones=tuple(
                    OpcionPregunta(id=str(opcion.id), texto=opcion.texto)
                    for opcion in pregunta.opciones.all()
                ),
            )
            for pregunta in modelo.preguntas.all()
        ]
        return Encuesta(
            id=modelo.id,
            titulo=modelo.titulo,
            descripcion=modelo.descripcion,
            estado=EstadoEncuesta(modelo.estado),
            fecha_inicio=modelo.fecha_inicio,
            fecha_fin=modelo.fecha_fin,
            creador_id=str(modelo.creador_id),
            preguntas=preguntas,
            fecha_creacion=modelo.fecha_creacion,
            fecha_actualizacion=modelo.fecha_actualizacion,
        )

    @staticmethod
    def a_modelo(encuesta: Encuesta, modelo: EncuestaModel | None = None) -> EncuestaModel:
        modelo = modelo or EncuestaModel(id=encuesta.id)
        modelo.id = encuesta.id
        modelo.titulo = encuesta.titulo
        modelo.descripcion = encuesta.descripcion
        modelo.estado = encuesta.estado.value
        modelo.fecha_inicio = encuesta.fecha_inicio
        modelo.fecha_fin = encuesta.fecha_fin
        modelo.creador_id = encuesta.creador_id
        return modelo
