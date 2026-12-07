from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.domain.enums.tipo_pregunta import TipoPregunta
from src.shared.domain.entities.base_entity import BaseEntity
from src.shared.domain.exceptions.validation_exception import ValidationException


@dataclass(frozen=True)
class OpcionPregunta:
    id: str
    texto: str

    def __post_init__(self) -> None:
        if not self.texto.strip() or len(self.texto) > 160:
            raise ValidationException("La opción debe tener entre 1 y 160 caracteres")


@dataclass(frozen=True)
class PreguntaEncuesta:
    id: str
    texto: str
    tipo: TipoPregunta
    obligatoria: bool
    opciones: tuple[OpcionPregunta, ...] = ()

    def __post_init__(self) -> None:
        if not self.texto.strip() or len(self.texto) > 300:
            raise ValidationException("La pregunta debe tener entre 1 y 300 caracteres")
        if not isinstance(self.tipo, TipoPregunta):
            object.__setattr__(self, "tipo", TipoPregunta(self.tipo))
        if self.tipo == TipoPregunta.TEXTO and self.opciones:
            raise ValidationException("Las preguntas de texto no admiten opciones")
        if self.tipo != TipoPregunta.TEXTO and len(self.opciones) < 2:
            raise ValidationException("Las preguntas de selección requieren al menos dos opciones")
        if len(self.opciones) > 20:
            raise ValidationException("Una pregunta admite hasta 20 opciones")
        if len({opcion.texto.casefold() for opcion in self.opciones}) != len(self.opciones):
            raise ValidationException("No se permiten opciones duplicadas")


@dataclass
class Encuesta(BaseEntity):
    titulo: str = ""
    descripcion: str = ""
    estado: EstadoEncuesta = EstadoEncuesta.BORRADOR
    fecha_inicio: datetime | None = None
    fecha_fin: datetime | None = None
    creador_id: str = ""
    preguntas: list[PreguntaEncuesta] = field(default_factory=list)

    def __post_init__(self) -> None:
        self._requerir(self.titulo, "título", 120)
        if not isinstance(self.estado, EstadoEncuesta):
            self.estado = EstadoEncuesta(self.estado)
        if self.fecha_inicio and self.fecha_fin and self.fecha_fin <= self.fecha_inicio:
            raise ValidationException("La fecha de cierre debe ser posterior al inicio")

    def editar(
        self,
        titulo: str,
        descripcion: str,
        fecha_inicio: datetime | None,
        fecha_fin: datetime | None,
    ) -> None:
        if self.estado != EstadoEncuesta.BORRADOR:
            raise ValidationException("Solo se pueden editar encuestas en borrador")
        self.titulo = titulo
        self.descripcion = descripcion
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.__post_init__()
        self.marcar_actualizado()

    def publicar(self) -> None:
        if self.estado != EstadoEncuesta.BORRADOR:
            raise ValidationException("Solo se puede publicar una encuesta en borrador")
        if not self.preguntas:
            raise ValidationException("Agrega al menos una pregunta antes de publicar")
        self.estado = EstadoEncuesta.PUBLICADA
        self.marcar_actualizado()

    def cerrar(self) -> None:
        if self.estado != EstadoEncuesta.PUBLICADA:
            raise ValidationException("Solo se puede cerrar una encuesta publicada")
        self.estado = EstadoEncuesta.CERRADA
        self.marcar_actualizado()

    def esta_disponible(self, momento: datetime) -> bool:
        if self.estado != EstadoEncuesta.PUBLICADA:
            return False
        if self.fecha_inicio and momento < self.fecha_inicio:
            return False
        return not self.fecha_fin or momento < self.fecha_fin

    def validar_respuestas(self, respuestas: dict[str, dict[str, Any]]) -> None:
        ids_validos = {str(pregunta.id) for pregunta in self.preguntas}
        if set(respuestas) - ids_validos:
            raise ValidationException("La respuesta contiene preguntas ajenas a esta encuesta")
        for pregunta in self.preguntas:
            respuesta = respuestas.get(str(pregunta.id), {})
            texto = str(respuesta.get("texto") or "").strip()
            opciones = respuesta.get("opciones") or []
            if pregunta.obligatoria and not texto and not opciones:
                raise ValidationException(f"La pregunta «{pregunta.texto}» es obligatoria")
            if pregunta.tipo == TipoPregunta.TEXTO:
                if opciones:
                    raise ValidationException("Una pregunta de texto no acepta opciones")
                if len(texto) > 2000:
                    raise ValidationException("La respuesta de texto supera 2000 caracteres")
                continue
            if texto:
                raise ValidationException("Una pregunta de selección no acepta texto libre")
            opciones_validas = {opcion.id for opcion in pregunta.opciones}
            if not set(opciones).issubset(opciones_validas):
                raise ValidationException("Se seleccionó una opción que no pertenece a la pregunta")
            if len(set(opciones)) != len(opciones):
                raise ValidationException("No se puede seleccionar dos veces la misma opción")
            if pregunta.tipo == TipoPregunta.OPCION_UNICA and len(opciones) > 1:
                raise ValidationException("Selecciona una sola opción")
