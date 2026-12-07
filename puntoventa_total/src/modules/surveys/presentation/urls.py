from django.urls import path

from src.modules.surveys.presentation.views.encuestas_view import (
    cambiar_estado,
    detalle_encuesta,
    editar_encuesta,
    editar_pregunta,
    eliminar_pregunta,
    encuestas_disponibles,
    gestion_encuestas,
    responder_encuesta,
    resultados_encuesta,
)

app_name = "surveys"

urlpatterns = [
    path("", encuestas_disponibles, name="disponibles"),
    path("gestion/", gestion_encuestas, name="gestion"),
    path("gestion/<uuid:encuesta_id>/", detalle_encuesta, name="detalle"),
    path("gestion/<uuid:encuesta_id>/editar/", editar_encuesta, name="editar"),
    path(
        "gestion/<uuid:encuesta_id>/preguntas/<uuid:pregunta_id>/editar/",
        editar_pregunta,
        name="editar_pregunta",
    ),
    path(
        "gestion/<uuid:encuesta_id>/preguntas/<uuid:pregunta_id>/eliminar/",
        eliminar_pregunta,
        name="eliminar_pregunta",
    ),
    path(
        "gestion/<uuid:encuesta_id>/estado/<str:estado>/",
        cambiar_estado,
        name="cambiar_estado",
    ),
    path(
        "gestion/<uuid:encuesta_id>/resultados/",
        resultados_encuesta,
        name="resultados",
    ),
    path("<uuid:encuesta_id>/responder/", responder_encuesta, name="responder"),
]
