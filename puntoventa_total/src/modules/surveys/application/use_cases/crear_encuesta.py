from src.modules.surveys.application.dto.encuesta_input import EncuestaInputDTO
from src.modules.surveys.domain.entities.encuesta import Encuesta
from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository


class CrearEncuesta:
    def __init__(self, repositorio: EncuestaRepository):
        self._repositorio = repositorio

    def ejecutar(self, datos: EncuestaInputDTO, creador_id: str) -> Encuesta:
        encuesta = Encuesta(
            titulo=datos.titulo,
            descripcion=datos.descripcion,
            fecha_inicio=datos.fecha_inicio,
            fecha_fin=datos.fecha_fin,
            creador_id=creador_id,
        )
        return self._repositorio.guardar_encuesta(encuesta)
