"""ASGI entrypoint for Vercel deployments."""
import os

from django.core.asgi import get_asgi_application

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings.production"

application = get_asgi_application()
