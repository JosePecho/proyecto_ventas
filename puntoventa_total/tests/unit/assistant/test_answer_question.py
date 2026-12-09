from src.modules.assistant.application.use_cases.answer_question import AnswerQuestion
from src.modules.assistant.infrastructure.adapters.role_permissions import IdentityRolePermissions
from src.modules.assistant.infrastructure.knowledge.help_catalog import StaticHelpCatalog


class ProviderFake:
    def answer(self, *, instructions, question, history):
        self.call = (instructions, question, history)
        return "Usa el módulo autorizado."


class HelpCatalogFake:
    def context_for(self, role, permissions):
        self.call = (role, permissions)
        return "Catálogo y ventas."


class RolePermissionsFake:
    def permissions_for(self, role):
        self.role = role
        return {"ventas.consultar"}


def test_answer_question_supplies_role_filtered_context_and_history():
    provider = ProviderFake()
    catalog = HelpCatalogFake()
    role_permissions = RolePermissionsFake()
    use_case = AnswerQuestion(provider, catalog, role_permissions)
    history = [{"role": "user", "content": "¿Dónde está el catálogo?"}]

    answer = use_case.execute(
        question="¿Cómo consulto productos?",
        role="CAJERO",
        history=history,
    )

    assert answer == "Usa el módulo autorizado."
    assert role_permissions.role == "CAJERO"
    assert catalog.call == ("CAJERO", {"ventas.consultar"})
    assert provider.call[0].find("Rol autenticado: CAJERO") >= 0
    assert provider.call[1:] == ("¿Cómo consulto productos?", history)


def test_answer_question_rejects_unknown_role():
    from src.modules.assistant.application.exceptions import InvalidAssistantRoleError

    class InvalidRolePermissions:
        def permissions_for(self, role):
            return None

    use_case = AnswerQuestion(ProviderFake(), HelpCatalogFake(), InvalidRolePermissions())

    try:
        use_case.execute(question="Ayuda", role="UNKNOWN", history=[])
    except InvalidAssistantRoleError:
        pass
    else:
        raise AssertionError("El caso de uso debe rechazar roles desconocidos.")


def test_help_catalog_discloses_only_complete_authorized_permission_groups():
    catalog = StaticHelpCatalog()
    cashier_permissions = IdentityRolePermissions().permissions_for("CAJERO")
    customer_permissions = IdentityRolePermissions().permissions_for("CLIENTE")

    cashier_context = catalog.context_for("CAJERO", cashier_permissions)
    customer_context = catalog.context_for("CLIENTE", customer_permissions)

    assert "Ventas" in cashier_context
    assert "Gestión del catálogo" in cashier_context
    assert "Administración" not in cashier_context
    assert "Gestión de encuestas" not in cashier_context
    assert "Pedidos" in customer_context
    assert "Ventas" not in customer_context
    assert "Administración" not in customer_context


def test_help_catalog_does_not_disclose_a_group_on_partial_permission_match():
    context = StaticHelpCatalog().context_for("LIMITED", {"ventas.consultar"})

    assert "Ventas" not in context
