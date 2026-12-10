import json
from types import SimpleNamespace

from django.core.cache import cache
from django.test import RequestFactory, override_settings
from django.urls import reverse

from src.modules.assistant.application.exceptions import AssistantProviderError
from src.modules.assistant.presentation.views import answer_question


class AnswerQuestionFake:
    def __init__(self, *, error=None):
        self.error = error

    def execute(self, **_kwargs):
        if self.error:
            raise self.error
        return "Consulta el catálogo en /catalogo/."


def build_request():
    request = RequestFactory().post(
        reverse("assistant:answer"),
        data=json.dumps({"question": "¿Dónde está el catálogo?", "history": []}),
        content_type="application/json",
    )
    request.user = SimpleNamespace(is_authenticated=True, pk=456_789)
    request.session = {"rol": "CAJERO"}
    return request


def test_gemini_endpoint_requires_gemini_key():
    with override_settings(GEMINI_API_KEY=""):
        response = answer_question(build_request())

    assert response.status_code == 503
    assert b"no est" in response.content


def test_gemini_endpoint_returns_provider_answer_without_database(monkeypatch):
    cache.clear()
    monkeypatch.setattr(
        "src.modules.assistant.presentation.views.build_answer_question",
        lambda: AnswerQuestionFake(),
    )

    with override_settings(GEMINI_API_KEY="test-key"):
        response = answer_question(build_request())

    assert response.status_code == 200
    assert json.loads(response.content) == {"answer": "Consulta el catálogo en /catalogo/."}


def test_gemini_endpoint_logs_provider_cause_without_credentials(monkeypatch, caplog):
    cache.clear()
    provider_error = AssistantProviderError()
    cause = ValueError("API key not valid: secret-test-key")
    cause.code = 401
    cause.status = "UNAUTHENTICATED"
    provider_error.__cause__ = cause
    monkeypatch.setattr(
        "src.modules.assistant.presentation.views.build_answer_question",
        lambda: AnswerQuestionFake(error=provider_error),
    )

    with override_settings(GEMINI_API_KEY="secret-test-key"):
        response = answer_question(build_request())

    assert response.status_code == 503
    assert b"El asistente no est" in response.content
    assert "tipo=ValueError codigo=401 estado=UNAUTHENTICATED" in caplog.text
    assert "API key not valid: [REDACTED]" in caplog.text
    assert "secret-test-key" not in caplog.text
