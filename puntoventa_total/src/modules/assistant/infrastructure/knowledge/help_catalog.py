class StaticHelpCatalog:
    _ENTRIES = (
        ("Catálogo", "Consulta productos y categorías en el módulo Catálogo (/catalogo/).", frozenset()),
        ("Promociones", "Consulta promociones activas en Promociones (/promociones/).", frozenset()),
        ("Encuestas", "Consulta y responde encuestas disponibles en Encuestas (/encuestas/).", frozenset()),
        (
            "Pedidos",
            "Consulta tus pedidos desde Mis pedidos (/pedidos/mis-pedidos/). No se muestran datos "
            "de pedidos en el asistente.",
            frozenset({"pedidos.consultar"}),
        ),
        (
            "Gestión del catálogo",
            "El personal autorizado puede administrar productos y categorías desde Catálogo "
            "(/catalogo/productos/admin/).",
            frozenset({"catalogo.gestionar"}),
        ),
        (
            "Ventas",
            "El personal autorizado puede operar el punto de venta (/pos/) y consultar ventas "
            "(/pos/ventas/).",
            frozenset({"ventas.cobrar", "ventas.consultar"}),
        ),
        (
            "Caja",
            "El personal autorizado puede abrir y gestionar su turno en Caja (/caja/apertura/).",
            frozenset({"caja.abrir", "caja.cerrar", "caja.arqueo"}),
        ),
        (
            "Inventario",
            "El personal autorizado gestiona existencias y alertas en Inventario (/inventario/).",
            frozenset({"inventario.recibir", "inventario.ajustar", "inventario.merma"}),
        ),
        (
            "Reportes",
            "Los roles autorizados consultan reportes desde Reportes (/reportes/).",
            frozenset({"reportes.ver"}),
        ),
        (
            "Administración",
            "Solo el administrador gestiona usuarios (/usuarios/) y consulta auditoría "
            "(/auditoria/).",
            frozenset({"usuarios.gestionar", "auditoria.ver"}),
        ),
        (
            "Gestión de encuestas",
            "Administradores y gerentes pueden crear encuestas y consultar resultados desde "
            "Encuestas (/encuestas/gestion/).",
            frozenset({"encuestas.gestionar"}),
        ),
    )

    def context_for(self, role: str, permissions: set[str]) -> str:
        entries = []
        for title, description, required_permissions in self._ENTRIES:
            if required_permissions and not required_permissions.issubset(permissions):
                continue
            entries.append(f"- {title}: {description}")
        return "\n".join(entries)
