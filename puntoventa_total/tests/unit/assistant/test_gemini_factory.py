from django.test import override_settings

from src.modules.assistant.infrastructure.adapters.gemini_provider import GeminiProvider
from src.modules.assistant.infrastructure.factories import build_answer_question


def test_factory_uses_gemini_settings():
    with override_settings(
        GEMINI_API_KEY="test-key",
        GEMINI_MODEL="gemini-test",
    ):
        use_case = build_answer_question()

    assert isinstance(use_case.provider, GeminiProvider)
    assert use_case.provider.api_key == "test-key"
    assert use_case.provider.model == "gemini-test"
