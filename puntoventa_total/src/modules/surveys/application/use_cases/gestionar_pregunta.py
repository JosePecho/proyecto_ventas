from uuid import uuid4

from src.modules.surveys.application.dto.encuesta_input import PreguntaInputDTO
from src.modules.surveys.domain.entities.encuesta import Encuesta, OpcionPregunta, PreguntaEncuesta
from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.domain.enums.tipo_pregunta import TipoPregunta
from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository
from src.shared.domain.exceptions.validation_exception import ValidationException


class GestionarPregunta:
    def __init__(self, repositorio: EncuestaRepository):
        self._repositorio = repositorio

    def agregar(self, encuesta_id: str, datos: PreguntaInputDTO) -> None:
        encuesta = self._obtener_borrador(encuesta_id)
        pregunta_id = str(uuid4())
        pregunta = self._construir_pregunta(pregunta_id, datos)
        encuesta.preguntas.append(pregunta)
        self._repositorio.guardar_pregunta(encuesta_id, pregunta)

    def actualizar(self, encuesta_id: str, pregunta_id: str, datos: PreguntaInputDTO) -> None:
        encuesta = self._obtener_borrador(encuesta_id)
        if self._repositorio.tiene_respuestas(encuesta_id):
            raise ValidationException("No se pueden cambiar preguntas con respuestas registradas")
        if not any(str(pregunta.id) == pregunta_id for pregunta in encuesta.preguntas):
            raise ValidationException("La pregunta no existe")
        self._repositorio.actualizar_pregunta(encuesta_id, self._construir_pregunta(pregunta_id, datos))

    def eliminar(self, encuesta_id: str, pregunta_id: str) -> None:
        self._obtener_borrador(encuesta_id)
        if self._repositorio.tiene_respuestas(encuesta_id):
            raise ValidationException("No se pueden cambiar preguntas con respuestas registradas")
        self._repositorio.eliminar_pregunta(encuesta_id, pregunta_id)

    def _obtener_borrador(self, encuesta_id: str) -> Encuesta:
        encuesta = self._repositorio.buscar_por_id(encuesta_id)
        if encuesta is None:
            raise ValidationException("La encuesta no existe")
        if encuesta.estado != EstadoEncuesta.BORRADOR:
            raise ValidationException("Las preguntas solo se pueden cambiar en borrador")
        return encuesta

    @staticmethod
    def _construir_pregunta(pregunta_id: str, datos: PreguntaInputDTO) -> PreguntaEncuesta:
        tipo = TipoPregunta(datos.tipo)
        opciones = tuple(OpcionPregunta(id=str(uuid4()), texto=texto) for texto in datos.opciones)
        return PreguntaEncuesta(
            id=pregunta_id,
            texto=datos.texto,
            tipo=tipo,
            obligatoria=datos.obligatoria,
            opciones=opciones,
        )
