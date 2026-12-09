"""Vínculo estable entre una identidad del negocio y su usuario Django."""
from django.conf import settings
from django.db import models


class UsuarioAuthVinculoModel(models.Model):
    usuario = models.OneToOneField(
        "identity.UsuarioModel",
        on_delete=models.PROTECT,
        related_name="auth_vinculo",
    )
    auth_user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="identity_vinculo",
    )
    fecha_vinculacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "identity_usuario_auth_vinculo"

    def __str__(self) -> str:
        return f"{self.usuario_id}:{self.auth_user_id}"
