
"""Ejecuta k6 real contra Django HTTP + BD de pruebas aislada."""
import json
import os
import secrets
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.request import urlopen
from uuid import uuid4

import pytest
from django.db import connection
from django.utils import timezone

from src.modules.catalog.models import ProductoModel
from src.modules.identity.application.dto.usuario_input import UsuarioInputDTO
from src.modules.identity.application.use_cases.crear_usuario import CrearUsuario
from src.modules.identity.infrastructure.factories import construir_hasher, construir_repositorio
from src.modules.inventory.models import ExistenciaModel, LoteModel
from src.modules.sales.models import VentaModel

pytestmark = [
    pytest.mark.system,
    pytest.mark.performance,
    pytest.mark.django_db(transaction=True),
    pytest.mark.skipif(
        not os.environ.get("QA_K6_BINARY"),
        reason="Requiere QA_K6_BINARY",
    ),
]


@pytest.fixture
def pos_http_server():
    # Servidor WSGI independiente utilizando la misma BD temporal de pytest.
    root = Path(__file__).resolve().parents[2]

    with socket.socket() as reserved:
        reserved.bind(("127.0.0.1", 0))
        port = reserved.getsockname()[1]

    base = f"http://127.0.0.1:{port}"

    db_pruebas = Path(connection.settings_dict["NAME"]).resolve()
    directorio_temporal = Path(tempfile.gettempdir()).resolve()

    if connection.vendor != "sqlite" or db_pruebas.parent != directorio_temporal:
        pytest.fail(
            "El servidor k6 requiere una base SQLite dentro "
            "del directorio temporal de pruebas"
        )

    entorno = dict(
        os.environ,
        DJANGO_ALLOWED_HOSTS="127.0.0.1,localhost",
        DJANGO_SETTINGS_MODULE="config.settings.testing",
        K6_TEST_DATABASE=str(db_pruebas),
    )

    for nombre in (
        "COV_CORE_SOURCE",
        "COV_CORE_CONFIG",
        "COV_CORE_DATAFILE",
        "COVERAGE_PROCESS_START",
    ):
        entorno.pop(nombre, None)

    if sys.platform == "win32":
        comando = [
            sys.executable,
            "-m",
            "waitress",
            f"--listen=127.0.0.1:{port}",
            "--threads=4",
            "config.wsgi:application",
        ]
        servidor = "Waitress 3.0.2 (Windows)"
    else:
        comando = [
            sys.executable,
            "-m",
            "gunicorn",
            "config.wsgi:application",
            "--config",
            "deployment/gunicorn/gunicorn.conf.py",
            "--bind",
            f"127.0.0.1:{port}",
            "--workers",
            "2",
            "--threads",
            "2",
        ]
        servidor = "Gunicorn (Linux)"

    (root / "reports").mkdir(exist_ok=True)

    (root / "reports/k6-server.json").write_text(
        json.dumps({
            "server": servidor,
            "coverage_in_server": False,
            "database": "ephemeral",
        }),
        encoding="utf-8",
    )

    with (root / "reports/k6-wsgi.log").open("w", encoding="utf-8") as log:
        process = subprocess.Popen(
            comando,
            cwd=root,
            env=entorno,
            stdout=log,
            stderr=subprocess.STDOUT,
            creationflags=(
                subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
            ),
        )

        try:
            deadline = time.monotonic() + 20

            while True:
                if process.poll() is not None:
                    pytest.fail(
                        "WSGI no inició; revisar reports/k6-wsgi.log"
                    )

                try:
                    with urlopen(base + "/login/", timeout=1) as response:
                        if response.status == 200:
                            break
                except OSError:
                    if time.monotonic() > deadline:
                        raise
                    time.sleep(0.1)

            yield base

        finally:
            process.terminate()

            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)


def test_k6_cobra_con_sesiones_aisladas_y_stock_consistente(pos_http_server):
    prefix = "k6_" + uuid4().hex[:8] + "_"
    password = secrets.token_urlsafe(24)

    for index in (1, 2):
        CrearUsuario(
            construir_repositorio(),
            construir_hasher(),
        ).ejecutar(
            UsuarioInputDTO(
                username=f"{prefix}{index}",
                password=password,
                nombre_completo="Cajero carga QA",
                rol="CAJERO",
            )
        )

    producto = ProductoModel.objects.create(
        id=uuid4(),
        nombre="Arroz QA carga",
        codigo_barras="7751234567999",
        costo="5.00",
        precio_venta="8.50",
        estado="ACTIVO",
        stock_minimo=0,
    )

    ExistenciaModel.objects.create(
        id=uuid4(),
        producto_id=producto.id,
        cantidad=20,
    )

    LoteModel.objects.create(
        id=uuid4(),
        producto_id=producto.id,
        numero_lote="QA-K6",
        cantidad_inicial=20,
        cantidad_restante=20,
        fecha_recepcion=timezone.localdate(),
    )

    root = Path(__file__).resolve().parents[2]
    summary = root / "reports/k6-pos-summary.json"
    summary.parent.mkdir(exist_ok=True)

    env = dict(
        os.environ,
        BASE_URL=pos_http_server,
        PMV_USERNAME_PREFIX=prefix,
        PMV_PASSWORD=password,
        PMV_CODIGO=producto.codigo_barras,
        VUS="2",
        ITERATIONS="3",
        K6_NO_USAGE_REPORT="true",
    )

    result = subprocess.run(
        [
            os.environ["QA_K6_BINARY"],
            "run",
            "--summary-export",
            str(summary),
            "tests/performance/k6_cobro.js",
        ],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )

    (root / "reports/k6-pos-output.txt").write_text(
        result.stdout + result.stderr,
        encoding="utf-8",
    )

    assert result.returncode == 0, result.stdout + result.stderr

    evidence = json.loads(summary.read_text())

    assert evidence["metrics"]["checks"]["value"] == 1
    assert VentaModel.objects.filter(estado="PAGADA").count() == 6
    assert ExistenciaModel.objects.get(
        producto_id=producto.id
    ).cantidad == 14
    assert LoteModel.objects.get(
        producto_id=producto.id
    ).cantidad_restante == 14
