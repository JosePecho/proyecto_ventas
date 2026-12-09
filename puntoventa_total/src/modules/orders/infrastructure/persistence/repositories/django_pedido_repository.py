from collections.abc import Sequence

from src.modules.orders.domain.aggregates.pedido_aggregate import PedidoAggregate
from src.modules.orders.domain.repositories.pedido_repository import PedidoRepository
from src.modules.orders.infrastructure.persistence.django_models.pedido_model import PedidoModel
from src.modules.orders.infrastructure.persistence.mappers.pedido_mapper import PedidoMapper


class DjangoPedidoRepository(PedidoRepository):
    def buscar_por_id(self, pedido_id) -> PedidoAggregate | None:
        from django.db import connection
        qs = PedidoModel.objects.filter(pk=pedido_id)
        if connection.in_atomic_block:
            qs = qs.select_for_update()
        m = qs.prefetch_related("detalles").first()
        return PedidoMapper.agregado_a_dominio(m) if m else None

    def buscar_por_numero(self, numero: str) -> PedidoAggregate | None:
        m = PedidoModel.objects.filter(numero=numero).prefetch_related("detalles").first()
        return PedidoMapper.agregado_a_dominio(m) if m else None

    def desde_modelo(self, modelo: PedidoModel) -> PedidoAggregate:
        """Mapea a agregado el pedido recibido, que debe traer sus detalles prefetcheados."""
        return PedidoMapper.agregado_a_dominio(modelo)

    def guardar(self, agregado: PedidoAggregate) -> PedidoAggregate:
        PedidoMapper.guardar_agregado(agregado)
        return agregado

    def listar_por_cliente(self, cliente_id: str) -> Sequence[PedidoAggregate]:
        qs = PedidoModel.objects.filter(cliente_id=cliente_id).prefetch_related("detalles")
        return [PedidoMapper.agregado_a_dominio(m) for m in qs]

    def listar_por_estado(self, estado: str) -> Sequence[PedidoAggregate]:
        qs = PedidoModel.objects.filter(estado=estado).prefetch_related("detalles")
        return [PedidoMapper.agregado_a_dominio(m) for m in qs]

    def siguiente_numero(self) -> str:
        from uuid import uuid4
        # No COUNT+1: concurrent carts must not receive the same number.
        return f"P{uuid4().hex[:19].upper()}"

