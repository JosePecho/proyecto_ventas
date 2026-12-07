from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class EncuestaInputDTO:
    titulo: str
    descripcion: str = ""
    fecha_inicio: datetime | None = None
    fecha_fin: datetime | None = None


@dataclass(frozen=True)
class PreguntaInputDTO:
    texto: str
    tipo: str
    obligatoria: bool
    opciones: tuple[str, ...] = ()
