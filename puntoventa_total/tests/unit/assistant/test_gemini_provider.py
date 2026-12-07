import httpx
import pytest
from google.genai import errors

from src.modules.assistant.application.exceptions import (
    AssistantConfigurationError,
    AssistantProviderError,
)
from src.modules.assistant.infrastructure.adapters.gemini_provider import GeminiProvider


class ResponseFake:
    text = "  Respuesta de Gemini  "


class ModelsFake:
    def __init__(self, *, error=None, response=None):
        self.error = error
        self.response = response or ResponseFake()
        self.request = None

    def generate_content(self, **kwargs):
        self.request = kwargs
        if self.error:
            raise self.error
        return self.response


class ClientFake:
    def __init__(self, *, models):
        self.models = models
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        self.closed = True


def test_gemini_provider_sends_system_prompt_history_and_limits_output(monkeypatch):
    models = ModelsFake()
    client = ClientFake(models=models)
    client_options = {}

    def create_client(**kwargs):
        client_options.update(kwargs)
        return client

    monkeypatch.setattr(
        "src.modules.assistant.infrastructure.adapters.gemini_provider.genai.Client",
        create_client,
    )
    provider = GeminiProvider(api_key="test-key", model="gemini-test")

    answer = provider.answer(
        instructions="Usa solo la guía.",
        question="¿Dónde está el catálogo?",
        history=[
            {"role": "user", "content": "Necesito ayuda."},
            {"role": "assistant", "content": "Claro."},
        ],
    )

    assert answer == "Respuesta de Gemini"
    assert client_options["api_key"] == "test-key"
    assert client_options["http_options"].timeout == 20_000
    assert client.closed
    request = models.request
    assert request["model"] == "gemini-test"
    assert request["config"].system_instruction == "Usa solo la guía."
    assert request["config"].max_output_tokens == 350
    assert [(content.role, content.parts[0].text) for content in request["contents"]] == [
        ("user", "Necesito ayuda."),
        ("model", "Claro."),
        ("user", "¿Dónde está el catálogo?"),
    ]


@pytest.mark.parametrize(
    "error",
    [
        errors.APIError(code=429, response_json={"error": {"message": "quota"}}),
        httpx.ConnectError("network unavailable", request=httpx.Request("POST", "https://example.test")),
    ],
)
def test_gemini_provider_maps_api_and_connection_errors(monkeypatch, error):
    models = ModelsFake(error=error)
    client = ClientFake(models=models)
    monkeypatch.setattr(
        "src.modules.assistant.infrastructure.adapters.gemini_provider.genai.Client",
        lambda **_kwargs: client,
    )
    provider = GeminiProvider(api_key="test-key", model="gemini-test")

    with pytest.raises(AssistantProviderError):
        provider.answer(instructions="Guía", question="Pregunta", history=[])


def test_gemini_provider_rejects_missing_key_and_empty_output(monkeypatch):
    with pytest.raises(AssistantConfigurationError):
        GeminiProvider(api_key="", model="gemini-test").answer(
            instructions="Guía",
            question="Pregunta",
            history=[],
        )

    models = ModelsFake(response=type("EmptyResponse", (), {"text": "  "})())
    monkeypatch.setattr(
        "src.modules.assistant.infrastructure.adapters.gemini_provider.genai.Client",
        lambda **_kwargs: ClientFake(models=models),
    )

    with pytest.raises(AssistantProviderError):
        GeminiProvider(api_key="test-key", model="gemini-test").answer(
            instructions="Guía",
            question="Pregunta",
            history=[],
        )
