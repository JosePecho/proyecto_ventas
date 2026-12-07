import pytest
from openai import OpenAIError

from src.modules.assistant.application.exceptions import (
    AssistantConfigurationError,
    AssistantProviderError,
)
from src.modules.assistant.infrastructure.adapters.openai_provider import OpenAIProvider


class ResponseFake:
    output_text = "  Respuesta real del adaptador  "


class ClientFake:
    def __init__(self, *, error=None):
        self.error = error
        self.responses = self
        self.request = None

    def create(self, **kwargs):
        self.request = kwargs
        if self.error:
            raise self.error
        return ResponseFake()


def test_openai_provider_calls_responses_api_with_bounded_timeout(monkeypatch):
    client = ClientFake()
    openai_options = {}

    def openai_client(**kwargs):
        openai_options.update(kwargs)
        return client

    monkeypatch.setattr(
        "src.modules.assistant.infrastructure.adapters.openai_provider.OpenAI",
        openai_client,
    )
    provider = OpenAIProvider(api_key="test-key", model="test-model")

    answer = provider.answer(
        instructions="Responde con la guía.",
        question="¿Dónde está el catálogo?",
        history=[],
    )

    assert answer == "Respuesta real del adaptador"
    assert openai_options == {"api_key": "test-key", "timeout": 20.0, "max_retries": 0}
    assert client.request["model"] == "test-model"
    assert client.request["max_output_tokens"] == 350
    assert client.request["input"] == [{"role": "user", "content": "¿Dónde está el catálogo?"}]


def test_openai_provider_maps_sdk_errors_and_empty_output(monkeypatch):
    client = ClientFake(error=OpenAIError("provider error"))
    monkeypatch.setattr(
        "src.modules.assistant.infrastructure.adapters.openai_provider.OpenAI",
        lambda **kwargs: client,
    )
    provider = OpenAIProvider(api_key="test-key", model="test-model")

    with pytest.raises(AssistantProviderError):
        provider.answer(instructions="Guía", question="Pregunta", history=[])

    class EmptyClient(ClientFake):
        def create(self, **kwargs):
            return type("Response", (), {"output_text": "  "})()

    monkeypatch.setattr(
        "src.modules.assistant.infrastructure.adapters.openai_provider.OpenAI",
        lambda **kwargs: EmptyClient(),
    )
    with pytest.raises(AssistantProviderError):
        provider.answer(instructions="Guía", question="Pregunta", history=[])


def test_openai_provider_rejects_missing_api_key():
    provider = OpenAIProvider(api_key="", model="test-model")

    with pytest.raises(AssistantConfigurationError):
        provider.answer(instructions="Guía", question="Pregunta", history=[])
