from typing import Protocol


class AIProvider(Protocol):
    def answer(self, *, instructions: str, question: str, history: list[dict[str, str]]) -> str:
        """Genera una respuesta a partir de la guía autorizada y la consulta."""
