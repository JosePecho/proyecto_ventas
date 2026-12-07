from typing import Protocol


class RolePermissions(Protocol):
    def permissions_for(self, role: str) -> set[str] | None:
        """Devuelve permisos del rol o None si no es válido."""
