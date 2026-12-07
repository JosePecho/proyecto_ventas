"""Creación y resolución segura de cuentas puente para Django."""
from __future__ import annotations

from uuid import UUID

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction

from src.modules.identity.domain.enums.estado_usuario import EstadoUsuario
from src.modules.identity.infrastructure.persistence.django_models.usuario_auth_vinculo_model import (
    UsuarioAuthVinculoModel,
)
from src.modules.identity.infrastructure.persistence.django_models.usuario_model import UsuarioModel

AUTH_USERNAME_PREFIX = "identity_"


class VinculoAuthError(RuntimeError):
    """La identidad no tiene un vínculo Django seguro que pueda resolverse."""


def username_auth_interno(usuario_id: UUID | str) -> str:
    try:
        identidad_uuid = UUID(str(usuario_id))
    except (AttributeError, TypeError, ValueError) as exc:
        raise VinculoAuthError("El identificador de identidad no es válido.") from exc
    return f"{AUTH_USERNAME_PREFIX}{identidad_uuid.hex}"


def _validar_auth_user(auth_user) -> None:
    if not auth_user.is_active:
        raise VinculoAuthError("La cuenta Django vinculada está inactiva.")
    if auth_user.is_staff or auth_user.is_superuser:
        raise VinculoAuthError("La cuenta vinculada tiene privilegios Django no permitidos.")


def obtener_o_crear_vinculo(usuario_id: UUID | str) -> UsuarioAuthVinculoModel:
    try:
        with transaction.atomic():
            try:
                usuario = UsuarioModel.objects.select_for_update().get(pk=usuario_id)
            except UsuarioModel.DoesNotExist as exc:
                raise VinculoAuthError("La cuenta de identidad no existe.") from exc

            if not usuario.activo or usuario.estado != EstadoUsuario.ACTIVO.value:
                raise VinculoAuthError("La cuenta de identidad no está activa.")

            vinculo = (
                UsuarioAuthVinculoModel.objects.select_related("auth_user")
                .filter(usuario_id=usuario.pk)
                .first()
            )
            if vinculo is not None:
                _validar_auth_user(vinculo.auth_user)
                return vinculo

            auth_model = get_user_model()
            username = username_auth_interno(usuario.pk)
            if auth_model.objects.filter(username=username).exists():
                raise VinculoAuthError(
                    "El nombre interno de la cuenta Django ya está ocupado; requiere revisión."
                )

            auth_user = auth_model(
                username=username,
                is_active=True,
                is_staff=False,
                is_superuser=False,
            )
            auth_user.set_unusable_password()
            auth_user.save(force_insert=True)
            return UsuarioAuthVinculoModel.objects.create(usuario=usuario, auth_user=auth_user)
    except IntegrityError as exc:
        raise VinculoAuthError(
            "No se pudo crear el vínculo por un conflicto de unicidad; requiere revisión."
        ) from exc
