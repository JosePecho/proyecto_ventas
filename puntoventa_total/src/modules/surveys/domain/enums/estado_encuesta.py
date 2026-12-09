from enum import Enum


class EstadoEncuesta(str, Enum):
    BORRADOR = "BORRADOR"
    PUBLICADA = "PUBLICADA"
    CERRADA = "CERRADA"

    @classmethod
    def opciones(cls) -> list[tuple[str, str]]:
        return [(estado.value, estado.value.title()) for estado in cls]
