
import os
from pathlib import Path
from tempfile import gettempdir
from uuid import uuid4

import django

from .base import *  # noqa: F401,F403

DEBUG = False

# pytest y los servidores de carga usan una SQLite aislada en el directorio
# temporal. K6_TEST_DATABASE permite que el servidor HTTP comparta la misma BD.
_TEST_DATABASE = os.environ.get(
    "K6_TEST_DATABASE",
    str(Path(gettempdir()) / f"puntoventa-tests-{uuid4().hex}.sqlite3"),
)

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": _TEST_DATABASE,
        # live_server usa varios hilos. Un archivo permite conexiones distintas.
        "TEST": {"NAME": _TEST_DATABASE},
    }
}

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "puntoventa-tests",
    }
}

CELERY_TASK_ALWAYS_EAGER = True
CELERY_TASK_EAGER_PROPAGATES = True

PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

if django.VERSION >= (6, 1):
    MAILERS = {
        "default": {
            "BACKEND": "django.core.mail.backends.locmem.EmailBackend"
        }
    }
else:
    EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage"
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"
    },
}
