from typing import Protocol


class HelpCatalog(Protocol):
    def context_for(self, role: str, permissions: set[str]) -> str:
        """Devuelve únicamente la documentación de ayuda autorizada para el rol."""
