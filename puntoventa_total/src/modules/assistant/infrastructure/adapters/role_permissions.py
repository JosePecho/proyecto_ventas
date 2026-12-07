from src.modules.identity.domain.enums.rol_usuario import RolUsuario
from src.modules.identity.domain.services.politica_permisos import PoliticaPermisos


class IdentityRolePermissions:
    def permissions_for(self, role: str) -> set[str] | None:
        try:
            rol = RolUsuario(role)
        except ValueError:
            return None

        permissions = PoliticaPermisos.permisos_de(rol)
        if rol in {RolUsuario.ADMINISTRADOR, RolUsuario.GERENTE}:
            permissions.add("encuestas.gestionar")
        return permissions
