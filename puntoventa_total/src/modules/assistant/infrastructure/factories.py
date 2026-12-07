from django.conf import settings

from src.modules.assistant.application.use_cases.answer_question import AnswerQuestion
from src.modules.assistant.infrastructure.adapters.gemini_provider import GeminiProvider
from src.modules.assistant.infrastructure.adapters.role_permissions import IdentityRolePermissions
from src.modules.assistant.infrastructure.knowledge.help_catalog import StaticHelpCatalog


def build_answer_question() -> AnswerQuestion:
    provider = GeminiProvider(
        api_key=settings.GEMINI_API_KEY,
        model=settings.GEMINI_MODEL,
    )
    return AnswerQuestion(
        provider=provider,
        help_catalog=StaticHelpCatalog(),
        role_permissions=IdentityRolePermissions(),
    )
