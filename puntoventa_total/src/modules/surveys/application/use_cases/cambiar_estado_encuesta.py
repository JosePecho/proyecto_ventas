from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository
from src.shared.domain.exceptions.validation_exception import ValidationException


class CambiarEstadoEncuesta:
    def __init__(self, repositorio: EncuestaRepository):
        self._repositorio = repositorio

    def ejecutar(self, encuesta_id: str, estado: EstadoEncuesta) -> None:
        encuesta = self._repositorio.buscar_por_id(encuesta_id)
        if encuesta is None:
            raise ValidationException("La encuesta no existe")
        if estado == EstadoEncuesta.PUBLICADA:
            encuesta.publicar()
        elif estado == EstadoEncuesta.CERRADA:
            encuesta.cerrar()
        else:
            raise ValidationException("Estado de encuesta no permitido")
        self._repositorio.guardar_encuesta(encuesta)
