from typing import Any

from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository
from src.shared.domain.clock import utc_now
from src.shared.domain.exceptions.validation_exception import ValidationException


class RegistrarRespuesta:
    def __init__(self, repositorio: EncuestaRepository):
        self._repositorio = repositorio

    def ejecutar(self, encuesta_id: str, usuario_id: int, respuestas: dict[str, dict[str, Any]]) -> None:
        encuesta = self._repositorio.buscar_por_id(encuesta_id)
        if encuesta is None or not encuesta.esta_disponible(utc_now()):
            raise ValidationException("La encuesta no está disponible")
        if self._repositorio.ya_respondio(encuesta_id, usuario_id):
            raise ValidationException("Ya registraste una respuesta para esta encuesta")
        encuesta.validar_respuestas(respuestas)
        self._repositorio.guardar_respuesta(encuesta_id, usuario_id, respuestas)
