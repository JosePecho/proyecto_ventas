"""Configuración MySQL aislada para validar el módulo de encuestas."""

import environ
from django.core.exceptions import ImproperlyConfigured

from .base import BASE_DIR
from .testing import *  # noqa: F401,F403

ENCUESTAS_QA_DATABASE = "puntoventa_qa_encuestas"
ENCUESTAS_QA_ENV_FILE = BASE_DIR / ".env.qa_encuestas"

if not ENCUESTAS_QA_ENV_FILE.is_file():
    raise ImproperlyConfigured(
        "Crea puntoventa_total/.env.qa_encuestas con QA_MYSQL_USER y QA_MYSQL_PASSWORD."
    )

qa_env = environ.Env()
qa_env.read_env(ENCUESTAS_QA_ENV_FILE, overwrite=True)

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": ENCUESTAS_QA_DATABASE,
        "USER": qa_env("QA_MYSQL_USER"),
        "PASSWORD": qa_env("QA_MYSQL_PASSWORD"),
        "HOST": "127.0.0.1",
        "PORT": "3306",
        "CONN_MAX_AGE": 0,
        "OPTIONS": {
            "charset": "utf8mb4",
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES', innodb_lock_wait_timeout=10",
        },
        "TEST": {"NAME": ENCUESTAS_QA_DATABASE},
    }
}
