from enum import Enum


class TipoPregunta(str, Enum):
    TEXTO = "TEXTO"
    OPCION_UNICA = "OPCION_UNICA"
    OPCION_MULTIPLE = "OPCION_MULTIPLE"

    @classmethod
    def opciones(cls) -> list[tuple[str, str]]:
        return [(tipo.value, tipo.value.replace("_", " ").title()) for tipo in cls]
