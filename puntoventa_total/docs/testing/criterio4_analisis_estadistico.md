# Criterio 4: análisis estadístico de pruebas

## Alcance y método

Este informe se genera solo desde los XML/JSON históricos enumerados por el script. No ejecuta pruebas, no consulta servicios y no modifica los reportes fuente. Las filas son snapshots separados; no se suman entre ejecuciones ni se interpretan como resultados actuales.

Los contadores Pass/Fail se obtienen de cada elemento testcase: sin failure/error/skipped cuenta como aprobada. La suite se deriva del primer componente tests.<suite> del classname. El timestamp de XML y el executed_at lateral se conservan por separado cuando difieren. El script no usa fechas de modificación del sistema de archivos como fechas de ejecución.

## Ejecuciones históricas por suite

Cada tabla corresponde a un artefacto y alcance independiente. El archivo ejecuciones.csv conserva además perfiles, suites, datos laterales y notas de procedencia.

### site-audit-qa

- Fecha del XML: `2026-10-17T10:51:23.610570-05:00`.
- Perfil: `QA`; suites encontradas: e2e, functional, integration, performance, system, uat, unit.
- Fuente: `reports/site-audit-qa.xml`.
- Procedencia: XML con JSON lateral; sin hash de fuente asociado.
- executed_at lateral (se conserva separado): `2026-10-17T15:54:44.850595+00:00`.

| Suite | Aprobadas | Fallidas | Errores | Omitidas | Total |
| --- | --- | --- | --- | --- | --- |
| e2e | 4 | 0 | 0 | 0 | 4 |
| functional | 8 | 0 | 0 | 0 | 8 |
| integration | 227 | 0 | 0 | 0 | 227 |
| performance | 3 | 0 | 0 | 0 | 3 |
| system | 25 | 2 | 0 | 0 | 27 |
| uat | 34 | 0 | 0 | 0 | 34 |
| unit | 338 | 0 | 0 | 0 | 338 |
| TOTAL | 639 | 2 | 0 | 0 | 641 |

### site-audit-production

- Fecha del XML: `2026-10-17T11:01:10.102396`.
- Perfil: `Produccion`; suites encontradas: e2e, functional, integration, performance, system, uat, unit.
- Fuente: `reports/site-audit-production.xml`.
- Procedencia: XML con JSON lateral; sin hash de fuente asociado.
- executed_at lateral (se conserva separado): `2026-10-17T16:03:55.217424+00:00`.

| Suite | Aprobadas | Fallidas | Errores | Omitidas | Total |
| --- | --- | --- | --- | --- | --- |
| e2e | 4 | 0 | 0 | 0 | 4 |
| functional | 8 | 0 | 0 | 0 | 8 |
| integration | 228 | 0 | 0 | 0 | 228 |
| performance | 3 | 0 | 0 | 0 | 3 |
| system | 26 | 1 | 0 | 0 | 27 |
| uat | 34 | 0 | 0 | 0 | 34 |
| unit | 338 | 0 | 0 | 0 | 338 |
| TOTAL | 641 | 1 | 0 | 0 | 642 |

### site-final-qa

- Fecha del XML: `2026-10-17T11:15:41.214444-05:00`.
- Perfil: `QA`; suites encontradas: e2e, functional, integration, performance, system, uat, unit.
- Fuente: `reports/site-final-qa.xml`.
- Procedencia: XML con evidencia lateral y hash de fuente.
- executed_at lateral (se conserva separado): `2026-10-17T16:17:49.485872+00:00`.
- Hash de fuente registrado: `cd9d48f0114102f639a15bb811a97f081366de01f02311467004e6794e2a0618`.

| Suite | Aprobadas | Fallidas | Errores | Omitidas | Total |
| --- | --- | --- | --- | --- | --- |
| e2e | 4 | 0 | 0 | 0 | 4 |
| functional | 8 | 0 | 0 | 0 | 8 |
| integration | 234 | 0 | 0 | 0 | 234 |
| performance | 3 | 0 | 0 | 0 | 3 |
| system | 27 | 0 | 0 | 0 | 27 |
| uat | 34 | 0 | 0 | 0 | 34 |
| unit | 340 | 0 | 0 | 0 | 340 |
| TOTAL | 650 | 0 | 0 | 0 | 650 |

### site-final-production

- Fecha del XML: `2026-10-17T11:33:50.091986`.
- Perfil: `Produccion`; suites encontradas: e2e, functional, integration, performance, system, uat, unit.
- Fuente: `reports/site-final-production.xml`.
- Procedencia: XML con evidencia lateral y hash de fuente.
- executed_at lateral (se conserva separado): `2026-10-17T16:36:19.472869+00:00`.
- Hash de fuente registrado: `5127989841f948418609f1f0282e10666eb5a35cbe60deae1772b70029aabb99`.

| Suite | Aprobadas | Fallidas | Errores | Omitidas | Total |
| --- | --- | --- | --- | --- | --- |
| e2e | 4 | 0 | 0 | 0 | 4 |
| functional | 8 | 0 | 0 | 0 | 8 |
| integration | 234 | 0 | 0 | 0 | 234 |
| performance | 3 | 0 | 0 | 0 | 3 |
| system | 27 | 0 | 0 | 0 | 27 |
| uat | 34 | 0 | 0 | 0 | 34 |
| unit | 340 | 0 | 0 | 0 | 340 |
| TOTAL | 650 | 0 | 0 | 0 | 650 |

### firebase-google-pruebas

- Fecha del XML: `2026-11-05T10:19:45.359699-05:00`.
- Perfil: `No indicado`; suites encontradas: e2e, functional, integration, performance, system, uat, unit.
- Fuente: `reports/firebase-google-pruebas.xml`.
- Procedencia: Solo XML; perfil/commit/hash no verificados por artefacto lateral.

| Suite | Aprobadas | Fallidas | Errores | Omitidas | Total |
| --- | --- | --- | --- | --- | --- |
| e2e | 4 | 0 | 0 | 0 | 4 |
| functional | 8 | 0 | 0 | 0 | 8 |
| integration | 331 | 0 | 0 | 9 | 340 |
| performance | 3 | 0 | 0 | 0 | 3 |
| system | 60 | 0 | 0 | 3 | 63 |
| uat | 34 | 0 | 0 | 0 | 34 |
| unit | 1343 | 0 | 0 | 0 | 1343 |
| TOTAL | 1783 | 0 | 0 | 12 | 1795 |

### semana11-regresion-completa

- Fecha del XML: `2026-11-02T10:35:51.642778-05:00`.
- Perfil: `No indicado`; suites encontradas: e2e, functional, integration, performance, system, uat, unit.
- Fuente: `reports/semana11-regresion-completa.xml`.
- Procedencia: Solo XML; perfil/commit/hash no verificados por artefacto lateral.

| Suite | Aprobadas | Fallidas | Errores | Omitidas | Total |
| --- | --- | --- | --- | --- | --- |
| e2e | 4 | 0 | 0 | 0 | 4 |
| functional | 8 | 0 | 0 | 0 | 8 |
| integration | 305 | 0 | 0 | 9 | 314 |
| performance | 3 | 0 | 0 | 0 | 3 |
| system | 56 | 0 | 0 | 3 | 59 |
| uat | 34 | 0 | 0 | 0 | 34 |
| unit | 1333 | 0 | 0 | 0 | 1333 |
| TOTAL | 1743 | 0 | 0 | 12 | 1755 |

## Fallos históricos de ejecución

`site-audit-qa.xml` registra dos testcase fallidos en la suite system; `site-audit-production.xml` registra uno en system. Son fallos de pruebas en esos artefactos, no defectos confirmados ni necesariamente tres defectos diferentes. Los reportes site-final posteriores tienen distinto total y composición de casos; no se afirma que sean una comparación controlada ni una corrección causal.

El gráfico Pass/Fail que acompaña este informe corresponde únicamente a `site-audit-qa.xml`, timestamp del propio XML y suites derivadas de sus classnames. No se mezclan perfiles QA/producción ni otros runs.

## Hallazgos QA-INV (no son defectos confirmados)

El artefacto `reports/inventory-findings.json` marca los tres registros como no reproducidos. No incluye un campo módulo ni severidad; QA-INV-02 tampoco incluye descripción. Por ello no se cuentan ni se grafican como defectos confirmados.

| ID | Descripción registrada | Reproducido | Módulo estructurado | Tratamiento |
| --- | --- | --- | --- | --- |
| QA-INV-01 | Liberar dos veces puede consumir la reserva de otro pedido | No | No indicado | Hallazgo no confirmado; no contar como defecto |
| QA-INV-02 | No registrada | No | No indicado | Hallazgo no confirmado; no contar como defecto |
| QA-INV-03 | El dominio admite cantidad fraccionaria pese al contrato entero | No | No indicado | Hallazgo no confirmado; no contar como defecto |

No hay base suficiente en estos registros para una tabla ni un gráfico de defectos confirmados por módulo. Las pruebas fallidas deben someterse a triage por separado.

## Snapshots de cobertura disponibles

Los puntos siguientes son mediciones de alcances distintos. Esta tabla no es una serie temporal ni autoriza comparar perfiles como si fueran la misma ejecución.

| Artefacto | Fecha disponible (origen) | Perfil | Alcance | Cobertura | Casos asociados | Hash/commit |
| --- | --- | --- | --- | --- | --- | --- |
| `site-final-qa-coverage.json` | 2026-10-17T11:17:42.986770 (coverage JSON meta.timestamp) | qa | Suite amplia indicada por el artefacto y su evidencia lateral | 89.80% | 650 | cd9d48f0114102f639 |
| `site-final-production-coverage.json` | 2026-10-17T11:36:13.230347 (coverage JSON meta.timestamp) | production | Suite amplia indicada por el artefacto y su evidencia lateral | 90.01% | 650 | 5127989841f9484186 |
| `site-audit-qa-coverage.json` | 2026-10-17T10:54:37.650736 (coverage JSON meta.timestamp) | QA | Alcance de auditoria QA; ver XML lateral y fecha de instrumento | 89.71% | No asociado | No registrado |
| `site-audit-production-coverage.json` | 2026-10-17T11:03:47.666644 (coverage JSON meta.timestamp) | Produccion | Alcance de auditoria produccion; ver XML lateral y fecha de instrumento | 89.86% | No asociado | No registrado |
| `rf030-050-qa-coverage.json` | 2026-10-17T10:02:12.939351 (coverage JSON meta.timestamp) | QA | Regresion RF030-050; no equiparable a la suite site-final | 89.30% | 610 | 8777f5f7d55bcb301c |
| `rf030-050-production-coverage.json` | 2026-10-17T10:07:40.663217 (coverage JSON meta.timestamp) | Produccion | Regresion RF030-050; no equiparable a la suite site-final | 89.52% | 610 | 8777f5f7d55bcb301c |
| `complete-qa-coverage.json` | 2026-10-16T18:23:32.583909 (coverage JSON meta.timestamp) | QA | Ejecucion completa historica; alcance distinto de site-final | 82.11% | 385 | ac4562006108245c10 |
| `complete-production-coverage.json` | 2026-10-16T18:24:22.566365 (coverage JSON meta.timestamp) | Produccion declarada | Ejecucion completa historica; alcance distinto de site-final | 82.50% | 385 | ac4562006108245c10 |
| `inventory-unit-coverage.json` | 2026-10-16T15:44:02.693638 (coverage JSON meta.timestamp) | No indicado | Cobertura unitaria acotada a inventario | 95.95% | No asociado | No registrado |
| `catalog-unit-coverage.json` | 2026-10-16T16:10:28.070466 (coverage JSON meta.timestamp) | No indicado | Cobertura unitaria acotada a catalogo | 100.00% | No asociado | No registrado |
| `pedidos-qa-coverage.json` | 2026-10-16T19:31:16.470459 (coverage JSON meta.timestamp) | QA | Cobertura del artefacto de pedidos; alcance no comparable con site-final | 84.15% | No asociado | No registrado |
| `pedidos-production-coverage.json` | 2026-10-16T19:29:11.514537 (coverage JSON meta.timestamp) | Produccion | Cobertura del artefacto de pedidos; alcance no comparable con site-final | 84.48% | No asociado | No registrado |
| `semana11-cobertura.json` | 2026-11-02T10:35:24.351468 (coverage JSON meta.timestamp) | No indicado | Una funcion de ventas: ProcesarPago.ejecutar; incluye ramas | 100.00% | No asociado | No registrado |
| `parametrizadas_cobertura.json` | 2026-10-30T10:59:14.706544 (coverage JSON meta.timestamp) | No indicado | Suite parametrizada/configuracion de cobertura especifica; no global | 69.44% | No asociado | No registrado |

### Desglose por módulo del snapshot site-final QA

| Módulo presente en el artefacto | Cobertura de líneas agregada | Sentencias cubiertas/medidas |
| --- | --- | --- |
| auditing | 88.66% | 258/291 |
| cash_register | 72.88% | 344/472 |
| catalog | 91.48% | 655/716 |
| customers | 89.13% | 410/460 |
| identity | 91.42% | 501/548 |
| inventory | 95.58% | 1125/1177 |
| orders | 88.16% | 782/887 |
| promotions | 87.22% | 512/587 |
| reporting | 86.67% | 338/390 |
| sales | 92.66% | 1161/1253 |

`site-final-qa-coverage.json` no contiene assistant ni surveys. `cash_register` queda por debajo del umbral de referencia del 75 % en ese snapshot. El 100 % de Semana 11 corresponde solo a `ProcesarPago.ejecutar`; no es cobertura global ni de todo sales.

No se genera gráfico de evolución: los reportes tienen diferentes suites, perfiles, versiones/alcances y, en algunos casos, hashes o metadatos ausentes. Una serie basada en ellos sugeriría una tendencia que los datos no acreditan. `parametrizadas_cobertura.json` usa una configuración específica y se conserva como snapshot separado.

## Interpretación y limitaciones

- Un resultado cero en un XML significa cero eventos de ese tipo en ese artefacto, no ausencia de defectos del producto.
- Las omisiones de integración/sistema deben conservarse como omitidas, no sumarse a aprobadas.
- Los reportes son históricos. El material revisado no liga todos los XML/JSON al mismo commit/hash, y no se ejecutó una prueba nueva para este informe.
- Las coberturas por módulo se calculan sumando sentencias cubiertas y medidas de los archivos src/modules/<modulo> presentes en cada JSON. No se promedian porcentajes de archivos.
- Los campos sin dato se dejan vacíos o como no registrados; no se infieren de la fecha de archivo.
- El gráfico pass/fail es una representación de una sola ejecución histórica identificada. No debe presentarse como estado actual.

## Artefactos generados

- `reports/estadisticas_criterio4/ejecuciones.csv`
- `reports/estadisticas_criterio4/cobertura.csv`
- `reports/estadisticas_criterio4/pass_fail_site-audit-qa.svg`

El script generador solo lee los artefactos históricos explícitamente enumerados; no ejecuta pytest, migraciones ni operaciones de base de datos.

## Rendimiento de pedidos: snapshots históricos y ejecución reciente

El script `tests/performance/k6_pedidos.js` registra ahora dos métricas personalizadas, `pedido_propio_duration` y
`pedido_ajeno_duration`, a partir de la duración de cada respuesta. La ejecución QA documentada más adelante proporciona
una medición reciente de ambas métricas, separada de los snapshots históricos que siguen a continuación.

El artefacto histórico `reports/k6-pedidos-output.txt` muestra un perfil k6 de 2 VU, 5 iteraciones por VU, 10 iteraciones
y 20 solicitudes HTTP. Informa p95 agregado de `http_req_duration` de 42.65 ms, 20/20 checks aprobados y 0/20 fallos HTTP.
El p95 agregado reúne las solicitudes del pedido propio y del pedido ajeno; no permite atribuir la latencia a una de las
dos clases por separado. El texto de consola indica que `p(95)<500` pasó.

El JSON asociado `reports/k6-pedidos-summary.json` contiene el mismo p95 numérico. En el formato `--summary-export` de k6,
`false` en `thresholds` indica que el umbral no fue sobrepasado; por tanto, coincide con los valores bajo 500 ms y con la
salida de consola. Estos archivos históricos no incluyen una fecha de ejecución interna ni un identificador que los
vincule a un commit. Sus fechas de modificación no se usan como fecha probatoria.

`reports/pedidos-final-evidence.json` registra p95 de 20.489755 ms y checks de 1. Es un resumen separado, sin fecha ni
identificador común con el artefacto anterior; no se combina con él ni se interpreta como tendencia.

No se encontró en los reportes o documentos disponibles el valor p95 de 740.32 ms mencionado anteriormente. Tampoco
hay datos de perfilado que permitan confirmar una causa de ese valor. El reporte de pedidos de 42.65 ms no lo reproduce;
por ello, no se atribuye el resultado a una vista, consulta o componente de negocio.

### Ejecución QA reciente: MySQL nativo temporal

La ejecución informada como 10 de diciembre de 2026 se realizó mediante `scripts/qa_inventory_mysql_native.py`, con
MySQL 8.4.13/InnoDB en una instancia nativa temporal aislada. No se usaron Docker ni Testcontainers. Solo se ejecutó el
caso `tests/system/test_pedidos_online_k6.py`; este resultado no representa una ejecución de toda la suite.

El XML registra el timestamp local `2026-12-09T21:50:33.963727-05:00`, equivalente a `2026-12-10T02:50:33.963727Z`.
El resultado pytest informado fue 1 passed, 1 warning y 15.94 s; el XML registra un testcase, cero fallos, cero errores,
cero omitidos y un tiempo de suite de 15.598 s. Se conservan ambas duraciones según su fuente.

| Métrica | Consola k6 | Valor numérico en JSON | Umbral |
| --- | ---: | ---: | --- |
| `pedido_propio_duration` p95 | 66.33 ms | 66.33791 ms | — |
| `pedido_ajeno_duration` p95 | 14.37 ms | 14.374955 ms | — |
| `http_req_duration` agregado p95 | 66.08 ms | 66.08581 ms | `p(95)<500 ms`: no sobrepasado |

k6 registró 20/20 checks aprobados y 0/20 fallos HTTP. El escenario usó 2 VU, 5 iteraciones por VU, 10 iteraciones y
20 solicitudes. Es un smoke de rendimiento y aislamiento entre dos clientes; no mide capacidad máxima. En el JSON, el
valor `false` para `thresholds["p(95)<500"]` significa que el límite no se sobrepasó, de acuerdo con el formato
`--summary-export` de k6.

Evidencias originales, conservadas sin modificación:

- `reports/evidencia_criterio4_mysql8413_20261210/criterio4_pedidos_mysql8413_20261209.xml`
- `reports/evidencia_criterio4_mysql8413_20261210/k6-pedidos-output.txt`
- `reports/evidencia_criterio4_mysql8413_20261210/k6-pedidos-summary.json`

### Estado de validación de las métricas separadas

Se descargó k6 v2.3.0 portable desde su release oficial y se verificó el SHA-256 del ZIP contra el digest publicado:
`112276d495e5741c968e2bc09ea6196099c1275bd6db9ee0875d173c7148ce43`. El ejecutable informa `k6.exe v2.3.0`.

Se intentó ejecutar solo `tests/system/test_pedidos_online_k6.py` mediante `scripts/qa_inventory_mysql_native.py`, con
`PYTEST_ADDOPTS=--no-migrations`. Ambos intentos usaron MySQL temporal en datadir desechable, `--no-defaults`, loopback
y puerto aleatorio; los logs registran los puertos 50771 y 55501. El runner detuvo la instancia y eliminó el datadir
temporal al terminar cada intento. No se conectó a las bases principales, al servicio MySQL80 activo ni a XAMPP.

| Artefacto JUnit | Fecha/hora local del XML | Resultado de preparación |
| --- | --- | --- |
| `reports/criterio4_pedidos_20261209_qa.xml` | 2026-12-09 20:57:11 -05:00 | 1 testcase, 1 error de setup: `KeyError: 'MIRROR'` en el ajuste temporal de pytest; el cuerpo no comenzó. |
| `reports/criterio4_pedidos_20261209_qa_retry1.xml` | 2026-12-09 20:59:05 -05:00 | 1 testcase, 1 error de setup: el backend exige MySQL 8.4 o posterior y el binario disponible inició MySQL 8.0.30; el cuerpo no comenzó. |

En esos dos intentos, k6 no llegó a ejecutar el escenario y no se generaron métricas; el segundo confirmó que faltaba un
binario QA MySQL 8.4 compatible. La ejecución QA reciente se documenta por separado arriba. No se ejecutaron migraciones
ni se modificaron archivos de migración.

Los artefactos de cada intento están en `reports/criterio4_pedidos_20261209_qa/` y
`reports/criterio4_pedidos_20261209_qa_retry1/`. Los archivos `k6-summary.json`, `k6-output.txt`, `server.json` y
`wsgi.log` dentro de esas carpetas son copias byte por byte de los reportes históricos preexistentes, no salidas de
estos intentos fallidos. Los reportes históricos con nombres fijos se restauraron con sus SHA-256 originales.
