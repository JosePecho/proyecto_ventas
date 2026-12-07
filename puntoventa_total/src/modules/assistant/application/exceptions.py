class AssistantConfigurationError(Exception):
    """La integración del proveedor no tiene configuración suficiente."""


class AssistantProviderError(Exception):
    """El proveedor no pudo completar una respuesta."""


class InvalidAssistantRoleError(Exception):
    """La sesión contiene un rol desconocido para el sistema."""
