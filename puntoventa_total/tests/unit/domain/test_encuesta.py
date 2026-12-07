from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from src.modules.surveys.domain.entities.encuesta import (
    Encuesta,
    OpcionPregunta,
    PreguntaEncuesta,
)
from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.domain.enums.tipo_pregunta import TipoPregunta
from src.shared.domain.exceptions.validation_exception import ValidationException

pytestmark = pytest.mark.unit


def test_encuesta_no_se_publica_sin_preguntas():
    encuesta = Encuesta(titulo="Opinión")

    with pytest.raises(ValidationException, match="al menos una pregunta"):
        encuesta.publicar()


def test_encuesta_publicada_respeta_su_periodo_de_vigencia():
    inicio = datetime(2026, 12, 1, tzinfo=UTC)
    fin = inicio + timedelta(days=2)
    encuesta = Encuesta(
        titulo="Opinión",
        fecha_inicio=inicio,
        fecha_fin=fin,
        preguntas=[
            PreguntaEncuesta(
                id=str(uuid4()),
                texto="¿Cómo calificarías la atención?",
                tipo=TipoPregunta.TEXTO,
                obligatoria=True,
            )
        ],
    )
    encuesta.publicar()

    assert encuesta.esta_disponible(inicio)
    assert not encuesta.esta_disponible(inicio - timedelta(seconds=1))
    assert not encuesta.esta_disponible(fin)
    encuesta.cerrar()
    assert encuesta.estado == EstadoEncuesta.CERRADA
    assert not encuesta.esta_disponible(inicio)


@pytest.mark.parametrize(
    "respuesta",
    [
        {},
        {"texto": "", "opciones": []},
        {"texto": "", "opciones": [str(uuid4())]},
        {"texto": "respuesta libre", "opciones": []},
    ],
)
def test_pregunta_obligatoria_rechaza_respuestas_incompletas_o_invalidas(respuesta):
    opcion = OpcionPregunta(id=str(uuid4()), texto="Buena")
    pregunta = PreguntaEncuesta(
        id=str(uuid4()),
        texto="¿Cómo fue la atención?",
        tipo=TipoPregunta.OPCION_UNICA,
        obligatoria=True,
        opciones=(opcion, OpcionPregunta(id=str(uuid4()), texto="Regular")),
    )
    encuesta = Encuesta(titulo="Opinión", preguntas=[pregunta])

    with pytest.raises(ValidationException):
        encuesta.validar_respuestas({str(pregunta.id): respuesta})


def test_encuesta_rechaza_preguntas_ajenas_y_opciones_repetidas_en_seleccion_unica():
    opcion_a = OpcionPregunta(id=str(uuid4()), texto="Sí")
    opcion_b = OpcionPregunta(id=str(uuid4()), texto="No")
    pregunta = PreguntaEncuesta(
        id=str(uuid4()),
        texto="¿Lo recomendarías?",
        tipo=TipoPregunta.OPCION_UNICA,
        obligatoria=False,
        opciones=(opcion_a, opcion_b),
    )
    encuesta = Encuesta(titulo="Opinión", preguntas=[pregunta])

    with pytest.raises(ValidationException, match="preguntas ajenas"):
        encuesta.validar_respuestas({str(uuid4()): {"texto": "", "opciones": []}})
    with pytest.raises(ValidationException, match="una sola opción"):
        encuesta.validar_respuestas({str(pregunta.id): {"texto": "", "opciones": [opcion_a.id, opcion_b.id]}})


def test_encuesta_cerrada_no_se_puede_editar():
    encuesta = Encuesta(
        titulo="Opinión",
        estado=EstadoEncuesta.PUBLICADA,
        preguntas=[
            PreguntaEncuesta(
                id=str(uuid4()),
                texto="Comentario",
                tipo=TipoPregunta.TEXTO,
                obligatoria=False,
            )
        ],
    )

    with pytest.raises(ValidationException, match="borrador"):
        encuesta.editar("Nueva opinión", "", None, None)


def test_pregunta_multiple_rechaza_opciones_duplicadas_en_respuesta():
    opcion = OpcionPregunta(id=str(uuid4()), texto="Compra web")
    pregunta = PreguntaEncuesta(
        id=str(uuid4()),
        texto="¿Qué canales usas?",
        tipo=TipoPregunta.OPCION_MULTIPLE,
        obligatoria=False,
        opciones=(opcion, OpcionPregunta(id=str(uuid4()), texto="Tienda")),
    )
    encuesta = Encuesta(titulo="Canales", preguntas=[pregunta])

    with pytest.raises(ValidationException, match="dos veces"):
        encuesta.validar_respuestas({str(pregunta.id): {"texto": "", "opciones": [opcion.id, opcion.id]}})
