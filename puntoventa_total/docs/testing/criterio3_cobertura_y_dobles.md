# Criterio 3: cobertura de código y dobles de prueba

## Alcance y estado de la evidencia

Este documento resume reportes históricos y dobles de prueba que existen en el repositorio. No representa una ejecución nueva. Los artefactos se mantienen separados por fecha, perfil y alcance; sus porcentajes no son intercambiables.

La rúbrica solicita al menos 75 % en módulos críticos y al menos dos dobles funcionales. No se encontró una lista oficial de módulos críticos ni un gate configurado al 75 % por módulo. El proyecto sí tiene un umbral global del 80 % en `pyproject.toml` y un gate de 80 % para dominio/aplicación en `scripts/qa_unit_gate.py`.

## Snapshots históricos

| Artefacto | Fecha del artefacto | Alcance | Resultado | Limitación |
|---|---|---|---|---|
| `reports/audit_coverage.json` | 2026-10-16 17:43:24 | Auditoría inicial, 437 archivos | Global: 79,76 % | Snapshot histórico; no equiparar con el resultado posterior. |
| `reports/audit_final_coverage.json` | 2026-10-16 17:45:04 | Auditoría final de esa serie, 437 archivos | Global: 80,39 % | Alcance distinto de otros reportes de suite amplia. |
| `reports/fixes_coverage.json` | 2026-10-16 17:55:14 | Suite de correcciones, 439 archivos | Global: 81,58 % | Corresponde a su propia ejecución histórica. |
| `reports/complete-qa-coverage.json` | 2026-10-16 18:23:32 | Suite completa QA, 440 archivos | Global: 82,11 % | Perfil y alcance propios. |
| `reports/complete-production-coverage.json` | 2026-10-16 18:24:22 | Suite completa production-declared, 440 archivos | Global: 82,50 % | No combinar con QA como una sola medición. |
| `reports/remote/38982584654/full-quality-evidence-qa/audit_unit_coverage.json` | 2026-10-16 18:40:27 | Unitarias QA, 364 archivos | Global de todo `src`: 45,47 % | Artefacto remoto histórico; no incluye módulos assistant/surveys. |
| `reports/remote/38982584654/full-quality-evidence-production-declared/audit_unit_coverage.json` | 2026-10-16 18:40:29 | Unitarias production-declared, 364 archivos | Global de todo `src`: 46,19 % | Perfil distinto del QA. |
| `reports/remote/38983808486/full-quality-evidence-qa/audit_unit_coverage.json` | 2026-10-16 18:55:05 | Unitarias QA, 364 archivos | Global de todo `src`: 45,47 % | Segundo artefacto remoto histórico; mismo alcance nominal, otra ejecución. |
| `reports/remote/38983808486/full-quality-evidence-production-declared/audit_unit_coverage.json` | 2026-10-16 18:54:53 | Unitarias production-declared, 364 archivos | Global de todo `src`: 46,19 % | Segundo artefacto remoto histórico; perfil distinto. |
| `reports/rf030-050-qa-coverage.json` | 2026-10-17 10:02:12 | Suite RF030–050 QA, 456 archivos y 610 casos asociados | Global: 89,30 % | No equiparable a `site-final-qa`. |
| `reports/rf030-050-production-coverage.json` | 2026-10-17 10:07:40 | Suite RF030–050 production-declared, 456 archivos y 610 casos asociados | Global: 89,52 % | Perfil distinto de QA y alcance específico RF030–050. |
| `reports/rf030-050-qa-unit-coverage.json` | 2026-10-17 09:58:31 | Unitarias RF030–050 QA, 391 archivos | Global de todo `src`: 44,74 % | Snapshot unitario separado de la suite RF030–050 completa. |
| `reports/rf030-050-production-unit-coverage.json` | 2026-10-17 10:03:02 | Unitarias RF030–050 production-declared, 391 archivos | Global de todo `src`: 45,56 % | Perfil distinto y alcance unitario específico. |
| `reports/site-audit-qa-coverage.json` | 2026-10-17 10:54:37 | Auditoría QA, 456 archivos | Global: 89,71 % | No asociado a conteo de casos en el artefacto. |
| `reports/site-audit-production-coverage.json` | 2026-10-17 11:03:47 | Auditoría production-declared, 456 archivos | Global: 89,86 % | Perfil distinto de QA; no asociado a conteo de casos. |
| `reports/site-final-qa-coverage.json` | 2026-10-17 11:17:42 | Suite QA amplia; 456 archivos de fuente y 650 casos asociados | Global: 6.349/7.070 sentencias = 89,80 % | Histórica; sin cobertura de ramas; no contiene archivos de assistant ni surveys. |
| `reports/site-final-production-coverage.json` | 2026-10-17 11:36:13 | Perfil production-declared, suite amplia; 456 archivos y 650 casos asociados | Global: 6.493/7.214 = 90,01 % | Perfil y snapshot distintos al QA; no promediar ni tratar como la misma ejecución. |
| `reports/audit_unit_coverage.json` | 2026-10-17 11:13:45 | Comando documentado para `tests/unit`, fuente `src`; 392 archivos | Global de todo `src`: 2.709/6.000 = 45,15 % | Incluye capas distintas de dominio/aplicación; no mide ramas; histórica y sin archivos de assistant ni surveys. |
| `reports/pedidos-qa-coverage.json` | 2026-10-16 19:31:16 | Artefacto de pedidos QA, 449 archivos | Global: 84,15 % | Alcance no comparable con `site-final-qa`. |
| `reports/pedidos-production-coverage.json` | 2026-10-16 19:29:11 | Artefacto de pedidos production-declared, 449 archivos | Global: 84,48 % | Perfil distinto y alcance no comparable con `site-final-qa`. |
| `reports/parametrizadas_cobertura.json` | 2026-10-30 10:59:14 | Suite parametrizada con `tests/parametrizadas.coveragerc`; selección parcial de pruebas | Global: 4.686/6.748 = 69,44 % | Configuración y selección específicas; `--cov-fail-under=0`; no equivale al snapshot QA amplio. |
| `reports/inventory-unit-coverage.json` | 2026-10-16 15:44:02 | Cobertura unitaria acotada a 30 archivos de inventario | 639/666 = 95,95 % | No es cobertura de todos los archivos del módulo inventory. |
| `reports/catalog-unit-coverage.json` | 2026-10-16 16:10:28 | Cobertura unitaria acotada a 4 archivos de catálogo | 50/50 = 100 % | No es cobertura de todo el módulo catalog. |
| `reports/semana11-cobertura.json` | 2026-11-02 10:35:24 | Una función de ventas, `ProcesarPago.ejecutar` | 40/40 sentencias y 10/10 ramas = 100 % | No representa cobertura del módulo sales ni del proyecto completo. |
| `reports/rf044-050-unit-gate.json` | Sin timestamp registrado en el artefacto | 12 archivos de núcleo para reportes, auditoría, usuario y categoría | 215/245 líneas = 87,76 %; mínimo configurado 80 % | Gate histórico de archivos seleccionados; no cobertura de módulos completos. |

Las fechas y horas son los timestamps registrados en los JSON y no incluyen zona horaria. El reporte `rf044-050-unit-gate.json` no registra timestamp. Los resultados se presentan como históricos y no como estado actual.

### Cobertura por módulo: snapshot QA amplio

La siguiente tabla usa exclusivamente `site-final-qa-coverage.json`, timestamp 2026-10-17 11:17:42. La cobertura es de líneas/sentencias agregadas por módulo a través del alcance de esa suite QA. No mide ramas.

| Módulo incluido en el artefacto | Sentencias cubiertas/medidas | Cobertura histórica | Comparación con 75 % |
|---|---:|---:|---|
| auditing | 258/291 | 88,66 % | Alcanza |
| cash_register | 344/472 | 72,88 % | No alcanza |
| catalog | 655/716 | 91,48 % | Alcanza |
| customers | 410/460 | 89,13 % | Alcanza |
| identity | 501/548 | 91,42 % | Alcanza |
| inventory | 1.125/1.177 | 95,58 % | Alcanza |
| orders | 782/887 | 88,16 % | Alcanza |
| promotions | 512/587 | 87,22 % | Alcanza |
| reporting | 338/390 | 86,67 % | Alcanza |
| sales | 1.161/1.253 | 92,66 % | Alcanza |

El umbral de 75 % es el criterio de evaluación usado para esta lectura; no es un gate por módulo configurado en el proyecto.

### Cobertura unitaria de dominio/aplicación: cálculo del snapshot unitario

`audit_unit_coverage.json` cubre todos los archivos de `src` medidos por el snapshot unitario. El gate `scripts/qa_unit_gate.py` restringe su cálculo a rutas `domain` y `application`; en el mismo JSON, ese agregado es 2.343/2.607 = 89,87 %, incluyendo `shared`.

La tabla siguiente desglosa solo las rutas bajo `src/modules/<módulo>/domain` y `application` de ese mismo JSON. Es un cálculo derivado del artefacto histórico, no un reporte generado ni un gate individual por módulo.

| Módulo | Sentencias cubiertas/medidas en dominio/aplicación | Cobertura histórica derivada | Comparación con 75 % |
|---|---:|---:|---|
| auditing | 90/96 | 93,75 % | Alcanza |
| cash_register | 59/68 | 86,76 % | Alcanza |
| catalog | 188/226 | 83,19 % | Alcanza |
| customers | 62/79 | 78,48 % | Alcanza |
| identity | 60/80 | 75,00 % | Alcanza |
| inventory | 645/671 | 96,13 % | Alcanza |
| orders | 226/255 | 88,63 % | Alcanza |
| promotions | 206/247 | 83,40 % | Alcanza |
| reporting | 117/126 | 92,86 % | Alcanza |
| sales | 511/547 | 93,42 % | Alcanza |

Este desglose no incluye el paquete `shared` en las filas por módulo. No se debe comparar como si fuera el mismo denominador de la tabla QA de alcance amplio.

## Módulos sin porcentaje verificable

Los reportes JSON de cobertura revisados no contienen archivos de `src/modules/assistant` ni `src/modules/surveys`. Por ello, **no hay porcentaje verificable en esos artefactos** para esos módulos. Esto no significa que no existan pruebas: hay pruebas unitarias de assistant bajo `tests/unit/assistant/` y de encuestas en `tests/unit/domain/test_encuesta.py`. La presencia de esas pruebas no permite inferir su cobertura.

## Dobles de prueba funcionales encontrados

Los siguientes objetos tienen comportamiento ejecutable dentro de las pruebas: almacenan o devuelven resultados, sustituyen dependencias externas y permiten verificar interacciones. Son ejemplos de código de tests, no ejemplos documentales.

| Doble | Archivo y función de prueba | Dependencia reemplazada | Comportamiento simulado |
|---|---|---|---|
| `ClientFake`, `ModelsFake`, `ResponseFake` | `tests/unit/assistant/test_gemini_provider.py::test_gemini_provider_sends_system_prompt_history_and_limits_output` | `genai.Client`, sustituido mediante `monkeypatch`; `ModelsFake` representa el cliente `models` del SDK | `generate_content` guarda los parámetros y devuelve una respuesta con texto fijo. `ClientFake` permite verificar el cierre del cliente. El test inspecciona modelo, instrucciones, historial, timeout y límite de salida sin llamar a Gemini. |
| `ClientFake`, `ResponseFake` | `tests/unit/assistant/test_openai_provider.py::test_openai_provider_calls_responses_api_with_bounded_timeout` | Constructor `OpenAI`, sustituido mediante `monkeypatch` | El fake registra opciones y parámetros de `responses.create` y devuelve texto fijo. El test comprueba modelo, timeout, tokens y entrada sin llamar a OpenAI. |
| `Mock(spec=...)` | `tests/unit/inventory/test_inventario_unitario.py::test_descontar_distribuye_salidas_y_usa_uow`, con la fixture `puertos` | Repositorios de stock, lotes y movimientos; el caso configura además un `Mock` para el UoW | La fixture proporciona existencias y lotes controlados. El test comprueba la cantidad restante, el movimiento guardado y la entrada/salida del UoW. |

Hay además `MagicMock` y `monkeypatch` en pruebas como `tests/unit/test_usuario_auth_link_service.py::test_crea_usuario_django_sin_privilegios_ni_password_reutilizable`, que reemplaza managers de Django y `transaction.atomic`. No se requiere contar ejemplos de documentación para demostrar los dobles: los anteriores están implementados en pruebas reales.

## Limitaciones y evidencias pendientes

- Todos los porcentajes anteriores son históricos. Hace falta un reporte nuevo asociado a una revisión concreta para afirmar el estado actual.
- No existe una lista oficial de módulos críticos. `docs/testing/full_master_audit.md` enumera módulos y dependencias, pero no los prioriza como conjunto crítico para aplicar el 75 %.
- Los gates configurados son globales o de alcance acotado: 80 % global en `pyproject.toml`, 80 % agregado de dominio/aplicación en `scripts/qa_unit_gate.py` y 80 % en los 12 archivos seleccionados de `scripts/qa_reportes_unit_gate.py`. No hay un gate del 75 % por módulo.
- `assistant` y `surveys` carecen de porcentaje verificable en los snapshots revisados; se necesita medirlos con una cobertura unitaria identificada y conservar el JSON resultante.
- Los reportes de inventory y catalog cubren subconjuntos de archivos. No acreditan cobertura de todo el módulo.
- Los snapshots globales no demuestran calidad de aserciones ni cobertura de ramas; salvo Semana 11, la cobertura de ramas no está medida en los reportes citados.
- Para sustentar el criterio hacen falta la lista acordada de módulos críticos, la ejecución trazable y reciente, y resultados por módulo con el alcance y denominador declarados.
