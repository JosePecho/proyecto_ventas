from typing import Any

from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository
from src.shared.domain.exceptions.validation_exception import ValidationException


class ConsultarResultados:
    def __init__(self, repositorio: EncuestaRepository):
        self._repositorio = repositorio

    def ejecutar(self, encuesta_id: str) -> dict[str, Any]:
        if self._repositorio.buscar_por_id(encuesta_id) is None:
            raise ValidationException("La encuesta no existe")
        return self._repositorio.consultar_resultados(encuesta_id)
