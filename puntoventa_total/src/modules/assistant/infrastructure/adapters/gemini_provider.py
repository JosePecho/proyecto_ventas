import httpx
from google import genai
from google.genai import errors, types

from src.modules.assistant.application.exceptions import (
    AssistantConfigurationError,
    AssistantProviderError,
)


class GeminiProvider:
    def __init__(self, *, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    def answer(self, *, instructions: str, question: str, history: list[dict[str, str]]) -> str:
        if not self.api_key:
            raise AssistantConfigurationError

        contents = [
            types.Content(
                role="model" if item["role"] == "assistant" else "user",
                parts=[types.Part.from_text(text=item["content"])],
            )
            for item in history
        ]
        contents.append(
            types.Content(role="user", parts=[types.Part.from_text(text=question)])
        )

        try:
            with genai.Client(
                api_key=self.api_key,
                http_options=types.HttpOptions(timeout=20_000),
            ) as client:
                response = client.models.generate_content(
                    model=self.model,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=instructions,
                        max_output_tokens=350,
                    ),
                )
        except (errors.APIError, httpx.HTTPError) as exc:
            raise AssistantProviderError from exc

        answer = response.text
        if not isinstance(answer, str) or not answer.strip():
            raise AssistantProviderError
        return answer.strip()
