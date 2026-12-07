"""Configuracion de produccion aislada para TiDB Cloud."""

from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

from .base import BASE_DIR, env
from .production import *  # noqa: F401,F403


def _required_tidb_setting(name: str) -> str:
    value = env(name, default="").strip()
    if not value:
        raise ImproperlyConfigured(f"Produccion TiDB requiere la variable {name}.")
    return value


_ca_file = Path(_required_tidb_setting("TIDB_SSL_CA")).expanduser()
if not _ca_file.is_absolute():
    _ca_file = BASE_DIR / _ca_file
if not _ca_file.is_file():
    raise ImproperlyConfigured("TIDB_SSL_CA debe apuntar a un archivo CA disponible.")

DATABASES = {
    "default": {
        "ENGINE": "mysql.connector.django",
        "NAME": _required_tidb_setting("TIDB_DB_NAME"),
        "USER": _required_tidb_setting("TIDB_DB_USER"),
        "PASSWORD": _required_tidb_setting("TIDB_DB_PASSWORD"),
        "HOST": _required_tidb_setting("TIDB_DB_HOST"),
        "PORT": env.int("TIDB_DB_PORT", default=4000),
        "CONN_MAX_AGE": 0,
        "OPTIONS": {
            "charset": "utf8mb4",
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
            "ssl_ca": str(_ca_file),
            "ssl_verify_cert": True,
            "ssl_verify_identity": True,
            "ssl_disabled": False,
        },
    }
}
