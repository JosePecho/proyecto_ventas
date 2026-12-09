from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import Any

from src.modules.surveys.domain.entities.encuesta import Encuesta, PreguntaEncuesta


class EncuestaRepository(ABC):
    @abstractmethod
    def guardar_encuesta(self, encuesta: Encuesta) -> Encuesta: ...

    @abstractmethod
    def buscar_por_id(self, encuesta_id: str) -> Encuesta | None: ...

    @abstractmethod
    def listar(self, solo_publicadas: bool = False) -> Sequence[Encuesta]: ...

    @abstractmethod
    def guardar_pregunta(self, encuesta_id: str, pregunta: PreguntaEncuesta) -> None: ...

    @abstractmethod
    def actualizar_pregunta(self, encuesta_id: str, pregunta: PreguntaEncuesta) -> None: ...

    @abstractmethod
    def eliminar_pregunta(self, encuesta_id: str, pregunta_id: str) -> None: ...

    @abstractmethod
    def tiene_respuestas(self, encuesta_id: str) -> bool: ...

    @abstractmethod
    def ya_respondio(self, encuesta_id: str, usuario_id: int) -> bool: ...

    @abstractmethod
    def guardar_respuesta(
        self, encuesta_id: str, usuario_id: int, respuestas: dict[str, dict[str, Any]]
    ) -> None: ...

    @abstractmethod
    def consultar_resultados(self, encuesta_id: str) -> dict[str, Any]: ...
