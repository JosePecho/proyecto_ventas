from django.core.exceptions import ImproperlyConfigured

from .base import *  # noqa: F401,F403
from .base import env

SECRET_KEY = env("DJANGO_SECRET_KEY", default="").strip()
if (
    not SECRET_KEY
    or SECRET_KEY == "clave-insegura-solo-desarrollo"
    or SECRET_KEY.startswith("django-insecure-")
):
    raise ImproperlyConfigured("Producción requiere una DJANGO_SECRET_KEY segura.")

DEBUG = False

ALLOWED_HOSTS = [host.strip() for host in env.list("DJANGO_ALLOWED_HOSTS", default=[]) if host.strip()]
hosts_locales = {"localhost", "127.0.0.1", "[::1]"}
if (
    not ALLOWED_HOSTS
    or any("*" in host for host in ALLOWED_HOSTS)
    or all(host.lower().rstrip(".") in hosts_locales for host in ALLOWED_HOSTS)
):
    raise ImproperlyConfigured(
        "Producción requiere DJANGO_ALLOWED_HOSTS con hosts válidos y sin comodines."
    )

CSRF_TRUSTED_ORIGINS = env.list("CSRF_TRUSTED_ORIGINS", default=[])

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = env.bool("SECURE_SSL_REDIRECT", default=True)
SECURE_REDIRECT_EXEMPT = [r"^healthz$"]
SESSION_COOKIE_SECURE = env.bool("SESSION_COOKIE_SECURE", default=True)
CSRF_COOKIE_SECURE = env.bool("CSRF_COOKIE_SECURE", default=True)
SECURE_HSTS_SECONDS = env.int("SECURE_HSTS_SECONDS", default=60 * 60 * 24 * 30)
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
X_FRAME_OPTIONS = "DENY"

SESSION_ENGINE = "django.contrib.sessions.backends.cached_db"
SESSION_CACHE_ALIAS = "default"

# stdout/stderr son recolectados por Docker; no requieren carpetas escribibles.
LOGGING["root"]["handlers"] = ["console"]  # noqa: F405

try:
    import sentry_sdk
    from sentry_sdk.integrations.django import DjangoIntegration

    sentry_sdk.init(
        dsn=env("SENTRY_DSN", default=""),
        integrations=[DjangoIntegration()],
        traces_sample_rate=0.1,
        send_default_pii=False,
    )
except ImportError:  # pragma: no cover - sentry opcional
    pass

