from enum import Enum


class EstadoEncuesta(str, Enum):
    BORRADOR = "BORRADOR"
    PUBLICADA = "PUBLICADA"
    CERRADA = "CERRADA"
