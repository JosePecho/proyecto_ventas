import json
import logging
import re

from django.conf import settings
from django.core.cache import cache
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from redis.exceptions import RedisError

from src.modules.assistant.application.exceptions import (
    AssistantConfigurationError,
    AssistantProviderError,
    InvalidAssistantRoleError,
)
from src.modules.assistant.infrastructure.factories import build_answer_question
from src.modules.identity.domain.enums.rol_usuario import RolUsuario

logger = logging.getLogger(__name__)
MAX_BODY_BYTES = 12_000
MAX_QUESTION_LENGTH = 1_200
MAX_HISTORY_MESSAGES = 6
MAX_HISTORY_MESSAGE_LENGTH = 800
REQUESTS_PER_MINUTE = 10


def _validate_history(history):
    if not isinstance(history, list) or len(history) > MAX_HISTORY_MESSAGES:
        return None

    validated = []
    for item in history:
        if not isinstance(item, dict):
            return None
        role = item.get("role")
        content = item.get("content")
        if role not in {"user", "assistant"} or not isinstance(content, str):
            return None
        content = content.strip()
        if not content or len(content) > MAX_HISTORY_MESSAGE_LENGTH:
            return None
        validated.append({"role": role, "content": content})
    return validated


def _consume_rate_limit(user_id: int) -> bool | None:
    cache_key = f"assistant-rate:{user_id}"
    try:
        for _ in range(2):
            cache.add(cache_key, 0, timeout=60)
            try:
                return cache.incr(cache_key) <= REQUESTS_PER_MINUTE
            except ValueError:
                continue
        logger.error("El contador de solicitudes del asistente expiró durante el incremento.")
        return None
    except RedisError:
        logger.exception("No se pudo consultar el limitador del asistente IA.")
        return None


def _provider_failure_details(error: AssistantProviderError) -> tuple[str, str, str, str]:
    cause = error.__cause__
    if cause is None:
        return type(error).__name__, "", "", "sin causa proporcionada"

    detail = getattr(cause, "message", None)
    if not isinstance(detail, str) or not detail:
        detail = str(cause)

    api_key = settings.GEMINI_API_KEY
    if api_key:
        detail = detail.replace(api_key, "[REDACTED]")
    detail = re.sub(r"(?i)(?:AIza|AQ\.)[A-Za-z0-9._~-]+", "[REDACTED]", detail)
    detail = " ".join(detail.split())[:400]

    return (
        type(cause).__name__,
        str(getattr(cause, "code", "")),
        str(getattr(cause, "status", "")),
        detail,
    )


@require_POST
def answer_question(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Inicia sesión para usar el asistente."}, status=401)

    if request.content_type != "application/json":
        return JsonResponse({"error": "La solicitud debe ser JSON."}, status=415)
    raw_length = request.META.get("CONTENT_LENGTH")
    if raw_length and not raw_length.isdecimal():
        return JsonResponse({"error": "La longitud de la solicitud no es válida."}, status=400)
    if raw_length and int(raw_length) > MAX_BODY_BYTES:
        return JsonResponse({"error": "La solicitud excede el tamaño permitido."}, status=413)
    body = request.body
    if len(body) > MAX_BODY_BYTES:
        return JsonResponse({"error": "La solicitud excede el tamaño permitido."}, status=413)

    try:
        payload = json.loads(body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "La solicitud no contiene JSON válido."}, status=400)
    if not isinstance(payload, dict):
        return JsonResponse({"error": "La solicitud no tiene el formato esperado."}, status=400)

    question = payload.get("question")
    if not isinstance(question, str):
        return JsonResponse({"error": "Escribe una pregunta para continuar."}, status=400)
    question = question.strip()
    if not question or len(question) > MAX_QUESTION_LENGTH:
        return JsonResponse(
            {"error": f"La pregunta debe tener entre 1 y {MAX_QUESTION_LENGTH} caracteres."},
            status=400,
        )

    history = _validate_history(payload.get("history", []))
    if history is None:
        return JsonResponse({"error": "El historial de conversación no es válido."}, status=400)

    try:
        role = RolUsuario(request.session.get("rol", ""))
    except ValueError:
        return JsonResponse({"error": "No se pudo validar el rol de la sesión."}, status=403)

    if not settings.GEMINI_API_KEY:
        return JsonResponse(
            {"error": "El asistente de IA no está configurado. Contacta al administrador."},
            status=503,
        )

    allowed = _consume_rate_limit(request.user.pk)
    if allowed is None:
        return JsonResponse(
            {"error": "El asistente no está disponible temporalmente. Inténtalo más tarde."},
            status=503,
        )
    if not allowed:
        return JsonResponse(
            {"error": "Alcanzaste el límite temporal. Inténtalo de nuevo en un minuto."},
            status=429,
        )

    try:
        answer = build_answer_question().execute(
            question=question,
            role=role.value,
            history=history,
        )
    except AssistantConfigurationError:
        return JsonResponse(
            {"error": "El asistente de IA no está configurado. Contacta al administrador."},
            status=503,
        )
    except InvalidAssistantRoleError:
        return JsonResponse({"error": "No se pudo validar el rol de la sesión."}, status=403)
    except AssistantProviderError as exc:
        error_type, status_code, status, detail = _provider_failure_details(exc)
        logger.warning(
            "Gemini no completó la solicitud: tipo=%s codigo=%s estado=%s detalle=%s",
            error_type,
            status_code or "-",
            status or "-",
            detail,
        )
        return JsonResponse(
            {"error": "El asistente no está disponible en este momento. Inténtalo más tarde."},
            status=503,
        )

    return JsonResponse({"answer": answer})
