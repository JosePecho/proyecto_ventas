"""Resume artefactos historicos de pruebas sin ejecutar la suite ni acceder a servicios.

Solo lee una lista explicita de XML/JSON en reports y escribe salidas nuevas en
reports/estadisticas_criterio4, mas el informe de docs/testing indicado abajo.
No usa fechas de modificacion del sistema de archivos como fecha de ejecucion.
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORTS = PROJECT_ROOT / "reports"
OUTPUT_DIR = REPORTS / "estadisticas_criterio4"
DOCUMENTATION = PROJECT_ROOT / "docs" / "testing" / "criterio4_analisis_estadistico.md"


@dataclass(frozen=True)
class RunSpec:
    run_id: str
    xml_name: str
    profile: str
    metadata_name: str = ""
    evidence_name: str = ""


RUN_SPECS = (
    RunSpec("site-audit-qa", "site-audit-qa.xml", "QA", "site-audit-qa.json"),
    RunSpec(
        "site-audit-production",
        "site-audit-production.xml",
        "Produccion",
        "site-audit-production.json",
    ),
    RunSpec(
        "site-final-qa",
        "site-final-qa.xml",
        "QA",
        evidence_name="site-final-qa-evidence.json",
    ),
    RunSpec(
        "site-final-production",
        "site-final-production.xml",
        "Produccion",
        evidence_name="site-final-production-evidence.json",
    ),
    RunSpec("firebase-google-pruebas", "firebase-google-pruebas.xml", "No indicado"),
    RunSpec("semana11-regresion-completa", "semana11-regresion-completa.xml", "No indicado"),
)


@dataclass(frozen=True)
class CoverageSpec:
    artifact: str
    profile: str
    scope: str
    metadata_name: str = ""
    evidence_name: str = ""
    run_xml_name: str = ""
    complete_profile_key: str = ""


COVERAGE_SPECS = (
    CoverageSpec(
        "site-final-qa-coverage.json",
        "QA",
        "Suite amplia indicada por el artefacto y su evidencia lateral",
        evidence_name="site-final-qa-evidence.json",
    ),
    CoverageSpec(
        "site-final-production-coverage.json",
        "Produccion",
        "Suite amplia indicada por el artefacto y su evidencia lateral",
        evidence_name="site-final-production-evidence.json",
    ),
    CoverageSpec(
        "site-audit-qa-coverage.json",
        "QA",
        "Alcance de auditoria QA; ver XML lateral y fecha de instrumento",
        metadata_name="site-audit-qa.json",
        run_xml_name="site-audit-qa.xml",
    ),
    CoverageSpec(
        "site-audit-production-coverage.json",
        "Produccion",
        "Alcance de auditoria produccion; ver XML lateral y fecha de instrumento",
        metadata_name="site-audit-production.json",
        run_xml_name="site-audit-production.xml",
    ),
    CoverageSpec(
        "rf030-050-qa-coverage.json",
        "QA",
        "Regresion RF030-050; no equiparable a la suite site-final",
        metadata_name="rf030-050-qa-provenance.json",
        evidence_name="rf030-050-final-evidence.json",
    ),
    CoverageSpec(
        "rf030-050-production-coverage.json",
        "Produccion",
        "Regresion RF030-050; no equiparable a la suite site-final",
        metadata_name="rf030-050-production-provenance.json",
        evidence_name="rf030-050-final-evidence.json",
    ),
    CoverageSpec(
        "complete-qa-coverage.json",
        "QA",
        "Ejecucion completa historica; alcance distinto de site-final",
        metadata_name="complete-qa.json",
        evidence_name="complete-evidence.json",
        run_xml_name="complete-qa.xml",
        complete_profile_key="full-quality-evidence-qa",
    ),
    CoverageSpec(
        "complete-production-coverage.json",
        "Produccion declarada",
        "Ejecucion completa historica; alcance distinto de site-final",
        metadata_name="complete-production.json",
        evidence_name="complete-evidence.json",
        run_xml_name="complete-production.xml",
        complete_profile_key="full-quality-evidence-production-declared",
    ),
    CoverageSpec(
        "inventory-unit-coverage.json",
        "No indicado",
        "Cobertura unitaria acotada a inventario",
    ),
    CoverageSpec(
        "catalog-unit-coverage.json",
        "No indicado",
        "Cobertura unitaria acotada a catalogo",
    ),
    CoverageSpec(
        "pedidos-qa-coverage.json",
        "QA",
        "Cobertura del artefacto de pedidos; alcance no comparable con site-final",
        metadata_name="pedidos-qa.json",
        evidence_name="pedidos-final-evidence.json",
        run_xml_name="pedidos-qa.xml",
    ),
    CoverageSpec(
        "pedidos-production-coverage.json",
        "Produccion",
        "Cobertura del artefacto de pedidos; alcance no comparable con site-final",
        metadata_name="pedidos-production.json",
        evidence_name="pedidos-final-evidence.json",
        run_xml_name="pedidos-production.xml",
    ),
    CoverageSpec(
        "semana11-cobertura.json",
        "No indicado",
        "Una funcion de ventas: ProcesarPago.ejecutar; incluye ramas",
    ),
    CoverageSpec(
        "parametrizadas_cobertura.json",
        "No indicado",
        "Suite parametrizada/configuracion de cobertura especifica; no global",
    ),
)


EXECUTION_FIELDS = (
    "run_id",
    "suite",
    "profile",
    "xml_timestamp",
    "sidecar_executed_at",
    "tests",
    "passed",
    "failed",
    "errors",
    "skipped",
    "source_hash",
    "git_commit",
    "python",
    "django",
    "database_engine",
    "database_version",
    "scope_suites_in_xml",
    "provenance_note",
    "xml_file",
    "metadata_file",
    "evidence_file",
)

COVERAGE_FIELDS = (
    "artifact",
    "profile",
    "measured_at",
    "timestamp_source",
    "level",
    "module",
    "source_files",
    "covered_statements",
    "total_statements",
    "coverage_percent",
    "covered_branches",
    "total_branches",
    "branch_percent",
    "test_cases",
    "source_hash",
    "git_commit",
    "scope",
    "provenance_note",
)


def read_json(name: str) -> dict[str, Any] | None:
    path = REPORTS / name
    if not name or not path.is_file():
        return None
    with path.open(encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"El artefacto JSON no contiene un objeto: {name}")
    return value


def read_xml(name: str) -> ET.Element:
    path = REPORTS / name
    if not path.is_file():
        raise FileNotFoundError(f"Falta el reporte XML requerido: {path}")
    return ET.parse(path).getroot()


def sidecar_execution_time(metadata: dict[str, Any] | None, evidence: dict[str, Any] | None) -> str:
    for candidate in (evidence, metadata):
        if not candidate:
            continue
        execution = candidate.get("execution", {})
        value = candidate.get("executed_at") or execution.get("executed_at")
        if value:
            return str(value)
    return ""


def status_for_case(case: ET.Element) -> str:
    if case.find("failure") is not None:
        return "failed"
    if case.find("error") is not None:
        return "errors"
    if case.find("skipped") is not None:
        return "skipped"
    return "passed"


def suite_for_case(case: ET.Element) -> str:
    parts = (case.get("classname") or "").replace("\\", ".").split(".")
    if len(parts) > 1 and parts[0] == "tests":
        return parts[1]
    return "suite_no_identificada"


def summarize_run(spec: RunSpec) -> tuple[list[dict[str, str]], dict[str, Any]]:
    root = read_xml(spec.xml_name)
    metadata = read_json(spec.metadata_name)
    evidence = read_json(spec.evidence_name)
    grouped: dict[str, dict[str, int]] = defaultdict(
        lambda: {"tests": 0, "passed": 0, "failed": 0, "errors": 0, "skipped": 0}
    )
    for case in root.iter("testcase"):
        suite = suite_for_case(case)
        outcome = status_for_case(case)
        grouped[suite]["tests"] += 1
        grouped[suite][outcome] += 1

    suite_tags = list(root.iter("testsuite"))
    xml_timestamp = next((tag.get("timestamp", "") for tag in suite_tags if tag.get("timestamp")), "")
    scope = ", ".join(sorted(grouped))
    source_hash = ""
    git_commit = ""
    python_version = ""
    django_version = ""
    db_engine = ""
    db_version = ""
    if evidence:
        source_hash = str(evidence.get("source_sha256", ""))
        python_version = str(evidence.get("python", ""))
        django_version = str(evidence.get("django", ""))
        execution = evidence.get("execution", {})
        db_engine = str(execution.get("engine", ""))
        db_version = str(execution.get("version", ""))
        git_commit = str(evidence.get("commit", ""))

    sidecar_time = sidecar_execution_time(metadata, evidence)
    if source_hash:
        provenance_note = "XML con evidencia lateral y hash de fuente"
    elif metadata or evidence:
        provenance_note = "XML con JSON lateral; sin hash de fuente asociado"
    else:
        provenance_note = "Solo XML; perfil/commit/hash no verificados por artefacto lateral"

    rows: list[dict[str, str]] = []
    totals = {key: 0 for key in ("tests", "passed", "failed", "errors", "skipped")}
    for suite, counts in sorted(grouped.items()):
        for key in totals:
            totals[key] += counts[key]
        rows.append(
            run_row(
                spec,
                suite,
                counts,
                xml_timestamp,
                sidecar_time,
                source_hash,
                git_commit,
                python_version,
                django_version,
                db_engine,
                db_version,
                scope,
                provenance_note,
            )
        )
    rows.append(
        run_row(
            spec,
            "TOTAL",
            totals,
            xml_timestamp,
            sidecar_time,
            source_hash,
            git_commit,
            python_version,
            django_version,
            db_engine,
            db_version,
            scope,
            provenance_note,
        )
    )
    summary = {
        "run_id": spec.run_id,
        "profile": spec.profile,
        "xml_file": spec.xml_name,
        "metadata_file": spec.metadata_name,
        "evidence_file": spec.evidence_name,
        "timestamp": xml_timestamp,
        "sidecar_executed_at": sidecar_time,
        "scope": scope,
        **totals,
        "source_hash": source_hash,
        "provenance_note": provenance_note,
        "suites": grouped,
    }
    return rows, summary


def run_row(
    spec: RunSpec,
    suite: str,
    counts: dict[str, int],
    xml_timestamp: str,
    sidecar_time: str,
    source_hash: str,
    git_commit: str,
    python_version: str,
    django_version: str,
    db_engine: str,
    db_version: str,
    scope: str,
    provenance_note: str,
) -> dict[str, str]:
    return {
        "run_id": spec.run_id,
        "suite": suite,
        "profile": spec.profile,
        "xml_timestamp": xml_timestamp,
        "sidecar_executed_at": sidecar_time,
        **{key: str(value) for key, value in counts.items()},
        "source_hash": source_hash,
        "git_commit": git_commit,
        "python": python_version,
        "django": django_version,
        "database_engine": db_engine,
        "database_version": db_version,
        "scope_suites_in_xml": scope,
        "provenance_note": provenance_note,
        "xml_file": spec.xml_name,
        "metadata_file": spec.metadata_name,
        "evidence_file": spec.evidence_name,
    }


def nested_profile_data(
    metadata: dict[str, Any] | None,
    evidence: dict[str, Any] | None,
    spec: CoverageSpec,
) -> tuple[dict[str, Any], dict[str, Any]]:
    meta: dict[str, Any] = metadata or {}
    evidence_root: dict[str, Any] = evidence or {}
    if spec.complete_profile_key:
        profile_data = evidence_root.get("profiles", {}).get(spec.complete_profile_key, {})
        return meta, profile_data
    if spec.artifact.startswith("rf030-050-"):
        profile_key = "qa" if "-qa-" in spec.artifact else "production"
        return meta, evidence_root.get(profile_key, {})
    return meta, evidence_root


def coverage_rows(spec: CoverageSpec) -> list[dict[str, str]]:
    source = read_json(spec.artifact)
    if source is None:
        return []
    metadata = read_json(spec.metadata_name)
    evidence = read_json(spec.evidence_name)
    meta, evidence_profile = nested_profile_data(metadata, evidence, spec)
    instrument_meta = source.get("meta", {})

    if instrument_meta.get("timestamp"):
        measured_at = str(instrument_meta["timestamp"])
        timestamp_source = "coverage JSON meta.timestamp"
    elif meta.get("timestamp"):
        measured_at = str(meta["timestamp"])
        timestamp_source = "JSON lateral timestamp"
    elif sidecar_execution_time(metadata, evidence):
        measured_at = sidecar_execution_time(metadata, evidence)
        timestamp_source = "JSON lateral executed_at"
    elif evidence_profile.get("executed_at"):
        measured_at = str(evidence_profile["executed_at"])
        timestamp_source = "evidence profile executed_at"
    elif evidence_profile.get("captured_at"):
        measured_at = str(evidence_profile["captured_at"])
        timestamp_source = "evidence profile captured_at"
    else:
        measured_at = ""
        timestamp_source = ""
    if not measured_at and spec.run_xml_name:
        xml_root = read_xml(spec.run_xml_name)
        measured_at = next(
            (item.get("timestamp", "") for item in xml_root.iter("testsuite") if item.get("timestamp")),
            "",
        )
        if measured_at:
            timestamp_source = "paired JUnit XML timestamp"

    profile = str(evidence_profile.get("profile") or spec.profile)
    source_hash_value = (
        evidence_profile.get("source_sha256")
        or evidence_profile.get("code_sha256")
        or meta.get("code_sha256")
    )
    source_hash = str(source_hash_value) if source_hash_value else ""
    git_commit = str(evidence_profile.get("commit") or evidence.get("commit", "") if evidence else "")
    test_cases = evidence_profile.get("tests", "")
    provenance_parts = []
    if spec.metadata_name:
        provenance_parts.append(spec.metadata_name)
    if spec.evidence_name:
        provenance_parts.append(spec.evidence_name)
    if source_hash:
        provenance_note = "Metadatos laterales contienen hash de fuente"
    elif provenance_parts:
        provenance_note = "JSON lateral disponible; hash de fuente no registrado para este punto"
    elif instrument_meta.get("timestamp") or meta.get("timestamp"):
        provenance_note = "Fecha del instrumento JSON; perfil/hash de fuente no registrados"
    else:
        provenance_note = "Sin fecha de ejecucion ni metadatos laterales verificables"

    grouped: dict[str, dict[str, Any]] = defaultdict(
        lambda: {
            "source_files": 0,
            "covered_statements": 0,
            "total_statements": 0,
            "covered_branches": 0,
            "total_branches": 0,
        }
    )
    file_summaries = source.get("files", {})
    for file_name, file_data in file_summaries.items():
        normalized = str(file_name).replace("\\", "/")
        parts = normalized.split("/")
        if len(parts) < 3 or parts[0] != "src" or parts[1] != "modules":
            continue
        summary = file_data.get("summary", {})
        statements = int(summary.get("num_statements", 0) or 0)
        if not statements:
            continue
        module = parts[2]
        row = grouped[module]
        row["source_files"] += 1
        row["covered_statements"] += int(summary.get("covered_lines", 0) or 0)
        row["total_statements"] += statements
        row["covered_branches"] += int(summary.get("covered_branches", 0) or 0)
        row["total_branches"] += int(summary.get("num_branches", 0) or 0)

    global_summary = source.get("totals", {})
    rows = [
        coverage_row(
            spec,
            profile,
            measured_at,
            "global",
            "GLOBAL",
            len(file_summaries),
            int(global_summary.get("covered_lines", 0) or 0),
            int(global_summary.get("num_statements", 0) or 0),
            int(global_summary.get("covered_branches", 0) or 0),
            int(global_summary.get("num_branches", 0) or 0),
            test_cases,
            source_hash,
            git_commit,
            timestamp_source,
            provenance_note,
        )
    ]
    for module, counts in sorted(grouped.items()):
        rows.append(
            coverage_row(
                spec,
                profile,
                measured_at,
                "module",
                module,
                counts["source_files"],
                counts["covered_statements"],
                counts["total_statements"],
                counts["covered_branches"],
                counts["total_branches"],
                test_cases,
                source_hash,
                git_commit,
                timestamp_source,
                provenance_note,
            )
        )
    return rows


def coverage_row(
    spec: CoverageSpec,
    profile: str,
    measured_at: str,
    level: str,
    module: str,
    source_files: int,
    covered_statements: int,
    total_statements: int,
    covered_branches: int,
    total_branches: int,
    test_cases: Any,
    source_hash: str,
    git_commit: str,
    timestamp_source: str,
    provenance_note: str,
) -> dict[str, str]:
    coverage = (100 * covered_statements / total_statements) if total_statements else None
    branch = (100 * covered_branches / total_branches) if total_branches else None
    return {
        "artifact": spec.artifact,
        "profile": profile,
        "measured_at": measured_at,
        "timestamp_source": timestamp_source,
        "level": level,
        "module": module,
        "source_files": str(source_files),
        "covered_statements": str(covered_statements),
        "total_statements": str(total_statements),
        "coverage_percent": "" if coverage is None else f"{coverage:.4f}",
        "covered_branches": str(covered_branches),
        "total_branches": str(total_branches),
        "branch_percent": "" if branch is None else f"{branch:.4f}",
        "test_cases": str(test_cases),
        "source_hash": source_hash,
        "git_commit": git_commit,
        "scope": spec.scope,
        "provenance_note": provenance_note,
    }


def percent_cell(value: str) -> str:
    return f"{float(value):.2f}%" if value else "—"


def make_pass_fail_svg(run: dict[str, Any]) -> str:
    suite_rows = [(name, values) for name, values in sorted(run["suites"].items())]
    width = 1040
    label_width = 150
    plot_width = 690
    right_width = width - label_width - plot_width - 30
    top = 120
    row_height = 42
    height = top + row_height * len(suite_rows) + 84
    max_tests = max((values["tests"] for _, values in suite_rows), default=1) or 1
    colors = {"passed": "#26834a", "failed": "#c43c39", "errors": "#7a3db8", "skipped": "#d58c18"}
    labels = {"passed": "Aprobadas", "failed": "Fallidas", "errors": "Errores", "skipped": "Omitidas"}
    title_date = (run["timestamp"] or "fecha no registrada").replace("T", " ")
    metadata_line = (
        f"Perfil {run['profile']} · fecha del XML: {title_date} · "
        "alcance: suites presentes en el XML · historico"
    )
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<style>text{font-family:Segoe UI,Arial,sans-serif;fill:#17212b}.title{font-size:21px;font-weight:700}.meta{font-size:12px;fill:#485563}.suite{font-size:14px}.count{font-size:12px;fill:#fff;font-weight:600}.total{font-size:12px;fill:#25313b}</style>',
        f'<text x="24" y="34" class="title">Pass/Fail por suite: {html.escape(run["run_id"])}</text>',
        f'<text x="24" y="58" class="meta">{html.escape(metadata_line)}</text>',
        f'<text x="{label_width}" y="91" class="meta">Casos por resultado (barra apilada)</text>',
    ]
    for index, (suite, values) in enumerate(suite_rows):
        y = top + index * row_height
        parts.append(f'<text x="24" y="{y + 18}" class="suite">{html.escape(suite)}</text>')
        x = label_width
        for status in ("passed", "failed", "errors", "skipped"):
            count = values[status]
            if count == 0:
                continue
            bar_width = plot_width * count / max_tests
            parts.append(
                f'<rect x="{x:.2f}" y="{y}" width="{bar_width:.2f}" height="25" '
                f'fill="{colors[status]}" rx="2"/>'
            )
            if bar_width >= 30:
                parts.append(
                    f'<text x="{x + bar_width / 2:.2f}" y="{y + 17}" text-anchor="middle" '
                    f'class="count">{count}</text>'
                )
            x += bar_width
        parts.append(
            f'<text x="{label_width + plot_width + 12}" y="{y + 17}" class="total">'
            f"n={values['tests']}</text>"
        )
    legend_y = top + row_height * len(suite_rows) + 22
    legend_x = 24
    for status in ("passed", "failed", "errors", "skipped"):
        parts.append(f'<rect x="{legend_x}" y="{legend_y - 12}" width="13" height="13" fill="{colors[status]}"/>')
        parts.append(f'<text x="{legend_x + 19}" y="{legend_y}" class="meta">{labels[status]}</text>')
        legend_x += 150
    parts.append(
        f'<text x="24" y="{height - 18}" class="meta">Total del XML: {run["tests"]} casos; '
        f"{run['passed']} aprobadas, {run['failed']} fallidas, {run['errors']} errores, "
        f"{run['skipped']} omitidas. Historico; no representa la ejecucion actual.</text>"
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def report_markdown(runs: list[dict[str, Any]], coverage: list[dict[str, str]], findings: dict[str, Any]) -> str:
    lines = [
        "# Criterio 4: análisis estadístico de pruebas",
        "",
        "## Alcance y método",
        "",
        "Este informe se genera solo desde los XML/JSON históricos enumerados por el script. No ejecuta pruebas, no consulta servicios y no modifica los reportes fuente. Las filas son snapshots separados; no se suman entre ejecuciones ni se interpretan como resultados actuales.",
        "",
        "Los contadores Pass/Fail se obtienen de cada elemento testcase: sin failure/error/skipped cuenta como aprobada. La suite se deriva del primer componente tests.<suite> del classname. El timestamp de XML y el executed_at lateral se conservan por separado cuando difieren. El script no usa fechas de modificación del sistema de archivos como fechas de ejecución.",
        "",
        "## Ejecuciones históricas por suite",
        "",
        "Cada tabla corresponde a un artefacto y alcance independiente. El archivo ejecuciones.csv conserva además perfiles, suites, datos laterales y notas de procedencia.",
        "",
    ]
    for run in runs:
        date = run["timestamp"] or "no registrada en XML"
        lines.extend(
            [
                f"### {run['run_id']}",
                "",
                f"- Fecha del XML: `{date}`.",
                f"- Perfil: `{run['profile']}`; suites encontradas: {run['scope']}.",
                f"- Fuente: `reports/{run['xml_file']}`.",
                f"- Procedencia: {run['provenance_note']}.",
            ]
        )
        if run.get("sidecar_executed_at"):
            lines.append(f"- executed_at lateral (se conserva separado): `{run['sidecar_executed_at']}`.")
        if run.get("source_hash"):
            lines.append(f"- Hash de fuente registrado: `{run['source_hash']}`.")
        if run.get("python") or run.get("django"):
            lines.append(f"- Runtime registrado: Python `{run['python'] or 'no indicado'}`, Django `{run['django'] or 'no indicado'}`.")
        lines.extend(
            [
                "",
                md_table(
                    ["Suite", "Aprobadas", "Fallidas", "Errores", "Omitidas", "Total"],
                    [
                        [
                            suite,
                            str(counts["passed"]),
                            str(counts["failed"]),
                            str(counts["errors"]),
                            str(counts["skipped"]),
                            str(counts["tests"]),
                        ]
                        for suite, counts in sorted(run["suites"].items())
                    ]
                    + [["TOTAL", str(run["passed"]), str(run["failed"]), str(run["errors"]), str(run["skipped"]), str(run["tests"])]]
                ),
                "",
            ]
        )

    lines.extend(
        [
            "## Fallos históricos de ejecución",
            "",
            "`site-audit-qa.xml` registra dos testcase fallidos en la suite system; `site-audit-production.xml` registra uno en system. Son fallos de pruebas en esos artefactos, no defectos confirmados ni necesariamente tres defectos diferentes. Los reportes site-final posteriores tienen distinto total y composición de casos; no se afirma que sean una comparación controlada ni una corrección causal.",
            "",
            "El gráfico Pass/Fail que acompaña este informe corresponde únicamente a `site-audit-qa.xml`, timestamp del propio XML y suites derivadas de sus classnames. No se mezclan perfiles QA/producción ni otros runs.",
            "",
            "## Hallazgos QA-INV (no son defectos confirmados)",
            "",
            "El artefacto `reports/inventory-findings.json` marca los tres registros como no reproducidos. No incluye un campo módulo ni severidad; QA-INV-02 tampoco incluye descripción. Por ello no se cuentan ni se grafican como defectos confirmados.",
            "",
            md_table(
                ["ID", "Descripción registrada", "Reproducido", "Módulo estructurado", "Tratamiento"],
                [
                    [
                        key,
                        str(value.get("descripcion") or "No registrada"),
                        (
                            "No" if value.get("reproducido") is False else
                            "Sí" if value.get("reproducido") is True else "No indicado"
                        ),
                        str(value.get("modulo") or "No indicado"),
                        "Hallazgo no confirmado; no contar como defecto",
                    ]
                    for key, value in sorted(findings.items())
                ],
            ),
            "",
            "No hay base suficiente en estos registros para una tabla ni un gráfico de defectos confirmados por módulo. Las pruebas fallidas deben someterse a triage por separado.",
            "",
            "## Snapshots de cobertura disponibles",
            "",
            "Los puntos siguientes son mediciones de alcances distintos. Esta tabla no es una serie temporal ni autoriza comparar perfiles como si fueran la misma ejecución.",
            "",
        ]
    )
    global_rows = [row for row in coverage if row["level"] == "global"]
    lines.append(
        md_table(
            ["Artefacto", "Fecha disponible (origen)", "Perfil", "Alcance", "Cobertura", "Casos asociados", "Hash/commit"],
            [
                [
                    f"`{row['artifact']}`",
                    (
                        f"{row['measured_at']} ({row['timestamp_source']})"
                        if row["measured_at"]
                        else "No registrado"
                    ),
                    row["profile"],
                    row["scope"],
                    percent_cell(row["coverage_percent"]),
                    row["test_cases"] or "No asociado",
                    (row["source_hash"] or row["git_commit"] or "No registrado")[:18],
                ]
                for row in global_rows
            ],
        )
    )
    lines.extend(["", "### Desglose por módulo del snapshot site-final QA", ""])
    site_qa_modules = [
        row for row in coverage if row["artifact"] == "site-final-qa-coverage.json" and row["level"] == "module"
    ]
    lines.append(
        md_table(
            ["Módulo presente en el artefacto", "Cobertura de líneas agregada", "Sentencias cubiertas/medidas"],
            [
                [row["module"], percent_cell(row["coverage_percent"]), f"{row['covered_statements']}/{row['total_statements']}"]
                for row in site_qa_modules
            ],
        )
        if site_qa_modules
        else "No hay desglose por módulo en este artefacto."
    )
    lines.extend(
        [
            "",
            "`site-final-qa-coverage.json` no contiene assistant ni surveys. `cash_register` queda por debajo del umbral de referencia del 75 % en ese snapshot. El 100 % de Semana 11 corresponde solo a `ProcesarPago.ejecutar`; no es cobertura global ni de todo sales.",
            "",
            "No se genera gráfico de evolución: los reportes tienen diferentes suites, perfiles, versiones/alcances y, en algunos casos, hashes o metadatos ausentes. Una serie basada en ellos sugeriría una tendencia que los datos no acreditan. `parametrizadas_cobertura.json` usa una configuración específica y se conserva como snapshot separado.",
            "",
            "## Interpretación y limitaciones",
            "",
            "- Un resultado cero en un XML significa cero eventos de ese tipo en ese artefacto, no ausencia de defectos del producto.",
            "- Las omisiones de integración/sistema deben conservarse como omitidas, no sumarse a aprobadas.",
            "- Los reportes son históricos. El material revisado no liga todos los XML/JSON al mismo commit/hash, y no se ejecutó una prueba nueva para este informe.",
            "- Las coberturas por módulo se calculan sumando sentencias cubiertas y medidas de los archivos src/modules/<modulo> presentes en cada JSON. No se promedian porcentajes de archivos.",
            "- Los campos sin dato se dejan vacíos o como no registrados; no se infieren de la fecha de archivo.",
            "- El gráfico pass/fail es una representación de una sola ejecución histórica identificada. No debe presentarse como estado actual.",
            "",
            "## Artefactos generados",
            "",
            "- `reports/estadisticas_criterio4/ejecuciones.csv`",
            "- `reports/estadisticas_criterio4/cobertura.csv`",
            "- `reports/estadisticas_criterio4/pass_fail_site-audit-qa.svg`",
            "",
            "El script generador solo lee los artefactos históricos explícitamente enumerados; no ejecuta pytest, migraciones ni operaciones de base de datos.",
            "",
        ]
    )
    return "\n".join(lines)


def write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, str]], force: bool) -> None:
    ensure_writable(path, force)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def ensure_writable(path: Path, force: bool) -> None:
    if path.exists() and not force:
        raise FileExistsError(f"No se sobrescribe un archivo existente sin --force: {path}")


def write_text(path: Path, content: str, force: bool) -> None:
    ensure_writable(path, force)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--force",
        action="store_true",
        help="Permite regenerar únicamente los artefactos de salida que ya creó este script.",
    )
    args = parser.parse_args()

    run_rows: list[dict[str, str]] = []
    runs: list[dict[str, Any]] = []
    for spec in RUN_SPECS:
        rows, summary = summarize_run(spec)
        run_rows.extend(rows)
        runs.append(summary)

    cov_rows: list[dict[str, str]] = []
    for spec in COVERAGE_SPECS:
        cov_rows.extend(coverage_rows(spec))

    findings = read_json("inventory-findings.json") or {}
    chart_run = next(run for run in runs if run["run_id"] == "site-audit-qa")
    chart = make_pass_fail_svg(chart_run)
    markdown = report_markdown(runs, cov_rows, findings)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUTPUT_DIR / "ejecuciones.csv", EXECUTION_FIELDS, run_rows, args.force)
    write_csv(OUTPUT_DIR / "cobertura.csv", COVERAGE_FIELDS, cov_rows, args.force)
    write_text(OUTPUT_DIR / "pass_fail_site-audit-qa.svg", chart, args.force)
    write_text(DOCUMENTATION, markdown, args.force)

    print(f"Runs leidos: {len(runs)}; filas de ejecucion (incluye totales): {len(run_rows)}")
    print(f"Filas de cobertura (global y modulo): {len(cov_rows)}")
    print(f"Salidas escritas en: {OUTPUT_DIR}")
    print(f"Informe escrito en: {DOCUMENTATION}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ET.ParseError, json.JSONDecodeError, OSError, ValueError) as exc:
        print(f"Error al generar el resumen historico: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc
