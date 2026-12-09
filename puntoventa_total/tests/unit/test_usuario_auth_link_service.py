from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock
from uuid import uuid4

import pytest

from src.modules.identity.infrastructure import usuario_auth_link_service as service
from src.modules.identity.infrastructure.persistence.django_models.usuario_auth_vinculo_model import (
    UsuarioAuthVinculoModel,
)
from src.modules.identity.infrastructure.persistence.django_models.usuario_model import UsuarioModel


def _identity(usuario_id):
    return SimpleNamespace(
        pk=usuario_id,
        username="nombre_de_negocio",
        activo=True,
        estado="ACTIVO",
    )


def _prepare_service(monkeypatch, identity, existing_link=None, username_exists=False):
    identity_manager = MagicMock()
    identity_manager.select_for_update.return_value.get.return_value = identity
    link_manager = MagicMock()
    link_manager.select_related.return_value.filter.return_value.first.return_value = existing_link
    auth_manager = MagicMock()
    auth_manager.filter.return_value.exists.return_value = username_exists

    auth_user = MagicMock()
    auth_user_model = MagicMock(return_value=auth_user)
    auth_user_model.objects = auth_manager

    monkeypatch.setattr(UsuarioModel, "objects", identity_manager)
    monkeypatch.setattr(UsuarioAuthVinculoModel, "objects", link_manager)
    monkeypatch.setattr(service, "get_user_model", lambda: auth_user_model)
    monkeypatch.setattr(service.transaction, "atomic", nullcontext)
    return auth_user_model, auth_user, link_manager


def test_username_django_interno_es_opaco_y_determinista():
    usuario_id = uuid4()

    username = service.username_auth_interno(usuario_id)

    assert username == f"identity_{usuario_id.hex}"
    assert username != "nombre_de_negocio"
    assert service.username_auth_interno(str(usuario_id)) == username


@pytest.mark.parametrize(
    ("is_active", "is_staff", "is_superuser"),
    [(False, False, False), (True, True, False), (True, False, True)],
)
def test_rechaza_cuentas_django_inactivas_o_privilegiadas(is_active, is_staff, is_superuser):
    auth_user = SimpleNamespace(
        is_active=is_active,
        is_staff=is_staff,
        is_superuser=is_superuser,
    )

    with pytest.raises(service.VinculoAuthError):
        service._validar_auth_user(auth_user)


def test_crea_usuario_django_sin_privilegios_ni_password_reutilizable(monkeypatch):
    usuario_id = uuid4()
    identity = _identity(usuario_id)
    auth_user_model, auth_user, link_manager = _prepare_service(monkeypatch, identity)
    vinculo = object()
    link_manager.create.return_value = vinculo

    result = service.obtener_o_crear_vinculo(usuario_id)

    assert result is vinculo
    auth_user_model.assert_called_once_with(
        username=f"identity_{usuario_id.hex}",
        is_active=True,
        is_staff=False,
        is_superuser=False,
    )
    auth_user.set_unusable_password.assert_called_once_with()
    auth_user.save.assert_called_once_with(force_insert=True)
    link_manager.create.assert_called_once_with(usuario=identity, auth_user=auth_user)


def test_resuelve_un_vinculo_existente_solo_si_la_cuenta_es_segura(monkeypatch):
    usuario_id = uuid4()
    auth_user = SimpleNamespace(is_active=True, is_staff=False, is_superuser=False)
    vinculo = SimpleNamespace(auth_user=auth_user)
    auth_user_model, _, link_manager = _prepare_service(
        monkeypatch,
        _identity(usuario_id),
        existing_link=vinculo,
    )

    result = service.obtener_o_crear_vinculo(usuario_id)

    assert result is vinculo
    auth_user_model.assert_not_called()
    link_manager.create.assert_not_called()


@pytest.mark.parametrize(
    ("activo", "estado"),
    [(False, "ACTIVO"), (True, "INACTIVO")],
)
def test_no_crea_vinculos_para_identidades_inactivas(monkeypatch, activo, estado):
    usuario_id = uuid4()
    identity = _identity(usuario_id)
    identity.activo = activo
    identity.estado = estado
    auth_user_model, _, link_manager = _prepare_service(monkeypatch, identity)

    with pytest.raises(service.VinculoAuthError, match="no está activa"):
        service.obtener_o_crear_vinculo(usuario_id)

    auth_user_model.assert_not_called()
    link_manager.create.assert_not_called()


def test_no_adopta_usuario_django_que_ocupa_el_nombre_interno(monkeypatch):
    usuario_id = uuid4()
    auth_user_model, auth_user, link_manager = _prepare_service(
        monkeypatch,
        _identity(usuario_id),
        username_exists=True,
    )

    with pytest.raises(service.VinculoAuthError, match="ya está ocupado"):
        service.obtener_o_crear_vinculo(usuario_id)

    auth_user_model.assert_not_called()
    auth_user.save.assert_not_called()
    link_manager.create.assert_not_called()
