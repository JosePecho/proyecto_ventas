from src.modules.surveys.domain.repositories.encuesta_repository import EncuestaRepository
from src.modules.surveys.infrastructure.persistence.repositories.django_encuesta_repository import (
    DjangoEncuestaRepository,
)


def construir_encuesta_repository() -> EncuestaRepository:
    return DjangoEncuestaRepository()
