from src.modules.surveys.application.dto.encuesta_input import EncuestaInputDTO
from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository
from src.shared.domain.exceptions.validation_exception import ValidationException


class ActualizarEncuesta:
    def __init__(self, repositorio: EncuestaRepository):
        self._repositorio = repositorio

    def ejecutar(self, encuesta_id: str, datos: EncuestaInputDTO):
        encuesta = self._repositorio.buscar_por_id(encuesta_id)
        if encuesta is None:
            raise ValidationException("La encuesta no existe")
        if self._repositorio.tiene_respuestas(encuesta_id):
            raise ValidationException("No se puede editar una encuesta con respuestas")
        encuesta.editar(datos.titulo, datos.descripcion, datos.fecha_inicio, datos.fecha_fin)
        return self._repositorio.guardar_encuesta(encuesta)
