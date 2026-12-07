"""Crea, si hace falta, la base local aislada para pruebas de encuestas."""

import os
import sys
from pathlib import Path

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.encuestas_mysql")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import django  # noqa: E402

django.setup()

import MySQLdb  # noqa: E402
from django.conf import settings  # noqa: E402

DATABASE = "puntoventa_qa_encuestas"
configuracion = settings.DATABASES["default"]

if (
    settings.SETTINGS_MODULE != "config.settings.encuestas_mysql"
    or configuracion["NAME"] != DATABASE
    or configuracion["HOST"] != "127.0.0.1"
    or str(configuracion["PORT"]) != "3306"
):
    raise SystemExit("Destino rechazado: la configuración no coincide con la base QA autorizada.")

conexion = MySQLdb.connect(
    host=configuracion["HOST"],
    port=int(configuracion["PORT"]),
    user=configuracion["USER"],
    passwd=configuracion["PASSWORD"],
    charset="utf8mb4",
)

try:
    with conexion.cursor() as cursor:
        cursor.execute(
            "SELECT SCHEMA_NAME FROM information_schema.SCHEMATA WHERE SCHEMA_NAME = %s",
            (DATABASE,),
        )
        existe = cursor.fetchone() is not None
        if existe:
            cursor.execute(
                "SELECT COUNT(*) FROM information_schema.TABLES WHERE TABLE_SCHEMA = %s",
                (DATABASE,),
            )
            tablas = cursor.fetchone()[0]
            if tablas:
                raise SystemExit(
                    f"La base QA ya existe y contiene {tablas} tabla(s); "
                    "se detuvo sin modificarla para inspección."
                )
        else:
            cursor.execute(
                f"CREATE DATABASE `{DATABASE}` CHARACTER SET utf8mb4 " "COLLATE utf8mb4_unicode_ci"
            )
finally:
    conexion.close()

print(f"Base QA lista: {DATABASE} en 127.0.0.1:3306 (esquema vacío, sin tablas previas).")
