from openai import OpenAI, OpenAIError

from src.modules.assistant.application.exceptions import (
    AssistantConfigurationError,
    AssistantProviderError,
)


class OpenAIProvider:
    def __init__(self, *, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    def answer(self, *, instructions: str, question: str, history: list[dict[str, str]]) -> str:
        if not self.api_key:
            raise AssistantConfigurationError

        input_messages = [
            {"role": item["role"], "content": item["content"]}
            for item in history
        ]
        input_messages.append({"role": "user", "content": question})

        try:
            response = OpenAI(api_key=self.api_key, timeout=20.0, max_retries=0).responses.create(
                model=self.model,
                instructions=instructions,
                input=input_messages,
                max_output_tokens=350,
            )
        except OpenAIError as exc:
            raise AssistantProviderError from exc

        answer = response.output_text
        if not isinstance(answer, str) or not answer.strip():
            raise AssistantProviderError
        return answer.strip()
