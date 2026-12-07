from enum import Enum


class TipoPregunta(str, Enum):
    TEXTO = "TEXTO"
    OPCION_UNICA = "OPCION_UNICA"
    OPCION_MULTIPLE = "OPCION_MULTIPLE"
