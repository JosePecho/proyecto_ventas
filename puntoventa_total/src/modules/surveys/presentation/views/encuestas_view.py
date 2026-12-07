from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from src.modules.identity.presentation.permissions.role_required import role_required
from src.modules.surveys.application.dto.encuesta_input import (
    EncuestaInputDTO,
    PreguntaInputDTO,
)
from src.modules.surveys.application.use_cases.actualizar_encuesta import ActualizarEncuesta
from src.modules.surveys.application.use_cases.cambiar_estado_encuesta import CambiarEstadoEncuesta
from src.modules.surveys.application.use_cases.consultar_resultados import ConsultarResultados
from src.modules.surveys.application.use_cases.crear_encuesta import CrearEncuesta
from src.modules.surveys.application.use_cases.gestionar_pregunta import GestionarPregunta
from src.modules.surveys.application.use_cases.registrar_respuesta import RegistrarRespuesta
from src.modules.surveys.domain.enums.estado_encuesta import EstadoEncuesta
from src.modules.surveys.infrastructure.factories import construir_encuesta_repository
from src.modules.surveys.presentation.forms.encuesta_form import (
    EncuestaForm,
    PreguntaForm,
    RespuestaEncuestaForm,
)
from src.shared.domain.exceptions.validation_exception import ValidationException


@login_required
@role_required("ADMINISTRADOR", "GERENTE")
def gestion_encuestas(request):
    repositorio = construir_encuesta_repository()
    form = EncuestaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            encuesta = CrearEncuesta(repositorio).ejecutar(_datos_encuesta(form), str(request.user.pk))
        except ValidationException as exc:
            form.add_error(None, str(exc))
        else:
            messages.success(request, "Encuesta creada como borrador")
            return redirect("surveys:detalle", encuesta_id=encuesta.id)
    return render(
        request,
        "surveys/gestion.html",
        {"form": form, "encuestas": repositorio.listar()},
    )


@login_required
@role_required("ADMINISTRADOR", "GERENTE")
def detalle_encuesta(request, encuesta_id):
    repositorio = construir_encuesta_repository()
    encuesta = repositorio.buscar_por_id(str(encuesta_id))
    if encuesta is None:
        return _no_encontrada()
    pregunta_form = PreguntaForm()
    if request.method == "POST":
        pregunta_form = PreguntaForm(request.POST)
        if pregunta_form.is_valid():
            datos = pregunta_form.cleaned_data
            try:
                GestionarPregunta(repositorio).agregar(
                    str(encuesta_id),
                    PreguntaInputDTO(
                        texto=datos["texto"],
                        tipo=datos["tipo"],
                        obligatoria=datos["obligatoria"],
                        opciones=tuple(datos["opciones_lista"]),
                    ),
                )
            except ValidationException as exc:
                pregunta_form.add_error(None, str(exc))
            else:
                messages.success(request, "Pregunta agregada")
                return redirect("surveys:detalle", encuesta_id=encuesta_id)
        return render(
            request,
            "surveys/detalle.html",
            {"encuesta": encuesta, "pregunta_form": pregunta_form},
        )
    return render(
        request,
        "surveys/detalle.html",
        {"encuesta": encuesta, "pregunta_form": pregunta_form},
    )


@login_required
@role_required("ADMINISTRADOR", "GERENTE")
def editar_encuesta(request, encuesta_id):
    repositorio = construir_encuesta_repository()
    encuesta = repositorio.buscar_por_id(str(encuesta_id))
    if encuesta is None:
        return _no_encontrada()
    if repositorio.tiene_respuestas(str(encuesta_id)):
        messages.error(request, "No se puede editar una encuesta con respuestas")
        return redirect("surveys:detalle", encuesta_id=encuesta_id)
    form = EncuestaForm(
        request.POST or None,
        initial={
            "titulo": encuesta.titulo,
            "descripcion": encuesta.descripcion,
            "fecha_inicio": encuesta.fecha_inicio,
            "fecha_fin": encuesta.fecha_fin,
        },
    )
    if request.method == "POST" and form.is_valid():
        try:
            ActualizarEncuesta(repositorio).ejecutar(str(encuesta_id), _datos_encuesta(form))
        except ValidationException as exc:
            form.add_error(None, str(exc))
        else:
            messages.success(request, "Encuesta actualizada")
            return redirect("surveys:detalle", encuesta_id=encuesta_id)
    return render(request, "surveys/editar.html", {"encuesta": encuesta, "form": form})


@login_required
@role_required("ADMINISTRADOR", "GERENTE")
def editar_pregunta(request, encuesta_id, pregunta_id):
    repositorio = construir_encuesta_repository()
    encuesta = repositorio.buscar_por_id(str(encuesta_id))
    if encuesta is None:
        return _no_encontrada()
    pregunta = next((item for item in encuesta.preguntas if str(item.id) == str(pregunta_id)), None)
    if pregunta is None:
        return _no_encontrada()
    if encuesta.estado != EstadoEncuesta.BORRADOR or repositorio.tiene_respuestas(str(encuesta_id)):
        messages.error(request, "Solo se pueden editar preguntas de encuestas en borrador")
        return redirect("surveys:detalle", encuesta_id=encuesta_id)
    form = PreguntaForm(
        request.POST or None,
        initial={
            "texto": pregunta.texto,
            "tipo": pregunta.tipo.value,
            "obligatoria": pregunta.obligatoria,
            "opciones": "\n".join(opcion.texto for opcion in pregunta.opciones),
        },
    )
    if request.method == "POST" and form.is_valid():
        datos = form.cleaned_data
        try:
            GestionarPregunta(repositorio).actualizar(
                str(encuesta_id),
                str(pregunta_id),
                PreguntaInputDTO(
                    texto=datos["texto"],
                    tipo=datos["tipo"],
                    obligatoria=datos["obligatoria"],
                    opciones=tuple(datos["opciones_lista"]),
                ),
            )
        except ValidationException as exc:
            form.add_error(None, str(exc))
        else:
            messages.success(request, "Pregunta actualizada")
            return redirect("surveys:detalle", encuesta_id=encuesta_id)
    return render(
        request,
        "surveys/editar_pregunta.html",
        {"encuesta": encuesta, "pregunta": pregunta, "form": form},
    )


@login_required
@role_required("ADMINISTRADOR", "GERENTE")
@require_POST
def eliminar_pregunta(request, encuesta_id, pregunta_id):
    try:
        GestionarPregunta(construir_encuesta_repository()).eliminar(str(encuesta_id), str(pregunta_id))
    except ValidationException as exc:
        messages.error(request, str(exc))
    else:
        messages.success(request, "Pregunta eliminada")
    return redirect("surveys:detalle", encuesta_id=encuesta_id)


@login_required
@role_required("ADMINISTRADOR", "GERENTE")
@require_POST
def cambiar_estado(request, encuesta_id, estado):
    try:
        nuevo_estado = EstadoEncuesta(estado)
        CambiarEstadoEncuesta(construir_encuesta_repository()).ejecutar(str(encuesta_id), nuevo_estado)
    except (ValueError, ValidationException) as exc:
        messages.error(request, str(exc) or "Estado de encuesta inválido")
    else:
        messages.success(
            request,
            "Encuesta publicada" if nuevo_estado == EstadoEncuesta.PUBLICADA else "Encuesta cerrada",
        )
    return redirect("surveys:detalle", encuesta_id=encuesta_id)


@login_required
def encuestas_disponibles(request):
    repositorio = construir_encuesta_repository()
    usuario_id = request.user.pk
    ahora = timezone.now()
    encuestas = [
        {
            "encuesta": encuesta,
            "respondida": repositorio.ya_respondio(str(encuesta.id), usuario_id),
        }
        for encuesta in repositorio.listar(solo_publicadas=True)
        if encuesta.esta_disponible(ahora)
    ]
    return render(request, "surveys/disponibles.html", {"encuestas": encuestas})


@login_required
def responder_encuesta(request, encuesta_id):
    repositorio = construir_encuesta_repository()
    encuesta = repositorio.buscar_por_id(str(encuesta_id))
    if encuesta is None:
        return _no_encontrada()
    if not encuesta.esta_disponible(timezone.now()):
        messages.error(request, "La encuesta no está disponible")
        return redirect("surveys:disponibles")
    if repositorio.ya_respondio(str(encuesta_id), request.user.pk):
        messages.info(request, "Ya registraste una respuesta para esta encuesta")
        return redirect("surveys:disponibles")
    form = RespuestaEncuestaForm(
        request.POST or None,
        preguntas=encuesta.preguntas,
    )
    if request.method == "POST" and form.is_valid():
        try:
            RegistrarRespuesta(repositorio).ejecutar(str(encuesta_id), request.user.pk, form.respuestas())
        except ValidationException as exc:
            form.add_error(None, str(exc))
        else:
            messages.success(request, "Tu respuesta fue registrada")
            return redirect("surveys:disponibles")
    return render(
        request,
        "surveys/responder.html",
        {"encuesta": encuesta, "form": form},
    )


@login_required
@role_required("ADMINISTRADOR", "GERENTE")
def resultados_encuesta(request, encuesta_id):
    repositorio = construir_encuesta_repository()
    encuesta = repositorio.buscar_por_id(str(encuesta_id))
    if encuesta is None:
        return _no_encontrada()
    resultados = ConsultarResultados(repositorio).ejecutar(str(encuesta_id))
    return render(
        request,
        "surveys/resultados.html",
        {"encuesta": encuesta, "resultados": resultados},
    )


def _datos_encuesta(form):
    datos = form.cleaned_data
    return EncuestaInputDTO(
        titulo=datos["titulo"].strip(),
        descripcion=datos["descripcion"].strip(),
        fecha_inicio=datos["fecha_inicio"],
        fecha_fin=datos["fecha_fin"],
    )


def _no_encontrada():
    from django.http import Http404

    raise Http404("Encuesta no encontrada")
