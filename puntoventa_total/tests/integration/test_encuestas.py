from uuid import uuid4

import pytest
from django.contrib.auth.models import User
from django.urls import reverse

from src.modules.surveys.infrastructure.persistence.django_models.encuesta_model import (
    EncuestaModel,
    PreguntaModel,
    RespuestaEncuestaModel,
    SeleccionOpcionModel,
)

pytestmark = [pytest.mark.integration, pytest.mark.django_db]


def usuario_autenticado(client, rol=None):
    user = User.objects.create_user(username=f"encuesta_{uuid4().hex[:12]}")
    client.force_login(user)
    if rol:
        session = client.session
        session["rol"] = rol
        session["usuario_id"] = str(uuid4())
        session.save()
    return user


def crear_y_publicar_encuesta(client):
    administrador = usuario_autenticado(client, "ADMINISTRADOR")
    response = client.post(
        reverse("surveys:gestion"),
        {"titulo": "Atención en tienda", "descripcion": "Encuesta de satisfacción"},
    )
    assert response.status_code == 302
    encuesta = EncuestaModel.objects.get(titulo="Atención en tienda")
    client.post(
        reverse("surveys:detalle", args=[encuesta.id]),
        {
            "texto": "¿Cómo calificarías la atención?",
            "tipo": "OPCION_UNICA",
            "obligatoria": "on",
            "opciones": "Buena\nRegular\nMala",
        },
    )
    pregunta = PreguntaModel.objects.get(encuesta=encuesta)
    assert pregunta.opciones.count() == 3
    response = client.post(
        reverse(
            "surveys:cambiar_estado",
            args=[encuesta.id, "PUBLICADA"],
        )
    )
    assert response.status_code == 302
    encuesta.refresh_from_db()
    assert encuesta.estado == "PUBLICADA"
    return encuesta, pregunta, administrador


def test_usuario_autenticado_responde_una_vez_y_administrador_consulta_resultados(client):
    encuesta, pregunta, administrador = crear_y_publicar_encuesta(client)
    participante = User.objects.create_user(username="participante_encuesta")
    opciones = list(pregunta.opciones.order_by("orden"))
    response_url = reverse("surveys:responder", args=[encuesta.id])

    client.force_login(participante)
    response = client.get(response_url)
    assert response.status_code == 200
    response = client.post(response_url, {f"pregunta_{pregunta.id}": str(opciones[0].id)})
    assert response.status_code == 302
    assert RespuestaEncuestaModel.objects.filter(encuesta=encuesta, usuario=participante).count() == 1
    assert SeleccionOpcionModel.objects.filter(opcion=opciones[0]).count() == 1

    response = client.post(response_url, {f"pregunta_{pregunta.id}": str(opciones[1].id)})
    assert response.status_code == 302
    assert RespuestaEncuestaModel.objects.filter(encuesta=encuesta, usuario=participante).count() == 1

    client.force_login(administrador)
    session = client.session
    session["rol"] = "ADMINISTRADOR"
    session.save()
    response = client.get(reverse("surveys:resultados", args=[encuesta.id]))
    assert response.status_code == 200
    assert response.context["resultados"]["total_respuestas"] == 1
    resultado = response.context["resultados"]["preguntas"][0]["opciones"]
    assert resultado[0] == {"texto": "Buena", "cantidad": 1, "porcentaje": 100.0}


def test_opcion_manipulada_no_persiste_respuesta(client):
    encuesta, pregunta, _ = crear_y_publicar_encuesta(client)
    usuario = usuario_autenticado(client)

    response = client.post(
        reverse("surveys:responder", args=[encuesta.id]),
        {f"pregunta_{pregunta.id}": str(uuid4())},
    )

    assert response.status_code == 200
    assert response.context["form"].errors
    assert not RespuestaEncuestaModel.objects.filter(encuesta=encuesta, usuario=usuario).exists()


def test_gestion_restringida_a_administrador_y_gerente(client):
    usuario_autenticado(client, "CAJERO")

    response = client.get(reverse("surveys:gestion"))

    assert response.status_code == 302
    assert not EncuestaModel.objects.exists()


def test_pregunta_no_valida_no_se_guarda_y_no_permite_publicar_sin_preguntas(client):
    usuario_autenticado(client, "ADMINISTRADOR")
    client.post(reverse("surveys:gestion"), {"titulo": "Encuesta sin preguntas"})
    encuesta = EncuestaModel.objects.get()

    response = client.post(
        reverse("surveys:detalle", args=[encuesta.id]),
        {
            "texto": "¿Te gustó?",
            "tipo": "OPCION_UNICA",
            "opciones": "Sí",
        },
    )
    assert response.status_code == 200
    assert response.context["pregunta_form"].errors
    assert not PreguntaModel.objects.filter(encuesta=encuesta).exists()

    response = client.post(reverse("surveys:cambiar_estado", args=[encuesta.id, "PUBLICADA"]))
    assert response.status_code == 302
    encuesta.refresh_from_db()
    assert encuesta.estado == "BORRADOR"


def test_pregunta_y_opciones_se_pueden_editar_en_borrador(client):
    administrador = usuario_autenticado(client, "ADMINISTRADOR")
    client.post(reverse("surveys:gestion"), {"titulo": "Borrador editable"})
    encuesta = EncuestaModel.objects.get(titulo="Borrador editable")
    client.post(
        reverse("surveys:detalle", args=[encuesta.id]),
        {
            "texto": "¿Recomendarías el servicio?",
            "tipo": "OPCION_UNICA",
            "opciones": "Sí\nNo",
        },
    )
    pregunta = PreguntaModel.objects.get(encuesta=encuesta)
    client.force_login(administrador)

    response = client.post(
        reverse("surveys:editar_pregunta", args=[encuesta.id, pregunta.id]),
        {
            "texto": "¿Volverías a comprar?",
            "tipo": "OPCION_MULTIPLE",
            "opciones": "Sí\nTal vez\nNo",
        },
    )

    assert response.status_code == 302
    pregunta.refresh_from_db()
    assert pregunta.texto == "¿Volverías a comprar?"
    assert pregunta.tipo == "OPCION_MULTIPLE"
    assert list(pregunta.opciones.order_by("orden").values_list("texto", flat=True)) == [
        "Sí",
        "Tal vez",
        "No",
    ]


def test_usuario_autenticado_envia_texto_y_seleccion_multiple(client):
    usuario_autenticado(client, "GERENTE")
    client.post(reverse("surveys:gestion"), {"titulo": "Preferencias"})
    encuesta = EncuestaModel.objects.get(titulo="Preferencias")
    client.post(
        reverse("surveys:detalle", args=[encuesta.id]),
        {
            "texto": "¿Qué mejorarías?",
            "tipo": "TEXTO",
            "obligatoria": "on",
        },
    )
    client.post(
        reverse("surveys:detalle", args=[encuesta.id]),
        {
            "texto": "¿Qué servicios utilizas?",
            "tipo": "OPCION_MULTIPLE",
            "opciones": "Compra en tienda\nPedidos web\nPromociones",
        },
    )
    preguntas = list(PreguntaModel.objects.filter(encuesta=encuesta).order_by("orden"))
    assert len(preguntas) == 2
    client.post(reverse("surveys:cambiar_estado", args=[encuesta.id, "PUBLICADA"]))

    participante = User.objects.create_user(username="usuario_autenticado_encuesta")
    client.force_login(participante)
    opciones = list(preguntas[1].opciones.order_by("orden"))
    response = client.post(
        reverse("surveys:responder", args=[encuesta.id]),
        {
            f"pregunta_{preguntas[0].id}": "Más variedad de productos",
            f"pregunta_{preguntas[1].id}": [str(opciones[0].id), str(opciones[2].id)],
        },
    )

    assert response.status_code == 302
    resultado = RespuestaEncuestaModel.objects.get(encuesta=encuesta, usuario=participante)
    assert resultado.respuestas_pregunta.count() == 2
    assert resultado.respuestas_pregunta.get(pregunta=preguntas[0]).texto == ("Más variedad de productos")
    assert SeleccionOpcionModel.objects.filter(respuesta_pregunta__respuesta=resultado).count() == 2
