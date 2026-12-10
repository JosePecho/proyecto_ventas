# Plan de pruebas unitarias: FIRST y trazabilidad

## Alcance y herramientas actuales

Este documento consolida evidencia existente; no afirma una ejecución nueva. El runner declarado es **pytest**, integrado con Django mediante **pytest-django**. `pyproject.toml` configura `testpaths = ["tests"]`, `python_files = ["test_*.py"]`, `DJANGO_SETTINGS_MODULE = "config.settings.testing"`, `--strict-markers` y marcadores para separar niveles, riesgo, componente y costo. `requirements/testing.txt` declara pytest y pytest-django, además de herramientas auxiliares.

La mayor parte de las pruebas unitarias está en `tests/unit/domain/` y `tests/unit/application/`; también existen pruebas organizadas por módulo en `tests/unit/inventory/`, `tests/unit/catalog/` y `tests/unit/assistant/`, junto con pruebas transversales directamente bajo `tests/unit/`. La convención de `tests/unit/conftest.py` es no acceder a la BD. Las fixtures comunes están en `tests/conftest.py`; hay fábricas bajo `tests/factories/`.

La rúbrica menciona xUnit. En el repositorio no se encontró configuración ni dependencia de un runner xUnit específico: los archivos son pruebas Python recogidas por pytest, usan funciones `test_*`, fixtures y marcadores pytest. `unittest.mock` (cuando se usa) es una biblioteca de dobles, no evidencia de un runner xUnit. Queda pendiente confirmar con la docente si “xUnit” significa la familia de prácticas/conceptos o si exige un framework concreto. No se afirma equivalencia nominal entre pytest y un runner xUnit.

## Evaluación de FIRST con evidencia y límites

| Principio | Evidencia real en el repositorio | Evaluación y limitación |
|---|---|---|
| **Fast** | `tests/unit/domain/test_calculadora_venta.py` y `tests/unit/domain/test_stock.py` tienen marcadores `unit`, `core`, `fast` y no necesitan BD. `docs/testing/test_strategy.md` separa niveles. | Parcial. La clasificación existe para casos seleccionados; no hay umbral de duración por test ni medición actual de toda la suite unitaria. La inicialización de Django también consume tiempo. |
| **Independent** | Las pruebas de dominio crean objetos locales. `tests/unit/application/test_procesar_pago.py` usa colaboradores simulados; la estrategia prescribe inyectar repositorios/puertos en los casos de uso. | Parcial. Son patrones que favorecen independencia, pero no hay evidencia de una verificación de orden aleatorio ni de independencia de todos los casos en `tests/unit/`. |
| **Repeatable** | Los casos S9 emplean importes y entradas explícitos. `tests/unit/inventory/test_inventario_unitario.py` incluye escenarios con reloj inyectado/fixture según su implementación. En `test_stock.py`, los vencimientos se construyen relativos a la fecha actual y la expiración se fija en el pasado. | Parcial. Los ejemplos especifican resultados estables; falta una política y auditoría sistemática de reloj, aleatoriedad, dependencias externas y estado compartido para todas las unitarias. No se detecta aquí una ejecución repetida actual. |
| **Self-validating** | `test_vuelto_negativo_lanza_pago_insuficiente` verifica excepción y faltante; `test_reserva_no_permite_doble_compromiso` verifica cantidad y excepción; `test_codigo_barras_duplicado_se_rechaza` verifica rechazo explícito. `pyproject.toml` usa `-ra`. | Evidencia directa en esos casos. No se infiere que toda la suite tenga oráculos suficientes solo por la configuración o por estos ejemplos. `-ra` resume resultados; las aserciones hacen la validación. |
| **Timely** | Separación por `unit`, `integration`, `functional`, `e2e`; los casos seleccionados también usan `fast`/`slow`. `docs/testing/semana9_informe.md` distingue pruebas de dominio de la integración con BD. | Parcial. La selección permite feedback por nivel, pero no hay SLO de duración por test ni reporte vigente que demuestre que cada prueba entrega feedback oportuno. Los presupuestos de búsqueda/cobro de producto no son tiempos límite del runner. |

FIRST se valora por caso y por evidencia de ejecución. Los ejemplos no certifican por sí solos toda la colección. Los reportes históricos citados en otros documentos no se consideran ejecuciones actuales.

## Matriz de trazabilidad de casos existentes

Los IDs S9-01 a S9-09 son los identificadores ya usados en `docs/testing/semana9_informe.md` y `docs/testing/semana9_plantilla.md`. Los resultados esperados de la última columna reflejan el contrato/assert de la prueba fuente; no significan que la prueba se haya ejecutado durante esta actualización documental. S9-09 es una prueba de integración incluida en la selección para contrastar el caso que requiere BD, no una prueba unitaria.

| Requisito o regla existente | Riesgo documentado | ID existente | Prueba real | Resultado esperado según la prueba |
|---|---|---|---|---|
| RN-08: pago insuficiente debe rechazarse y reportar faltante | `Core`: aceptar pago incompleto o calcular vuelto incorrecto | S9-01 | `tests/unit/domain/test_calculadora_venta.py::test_vuelto_negativo_lanza_pago_insuficiente` | Con total 10 y pago 5, lanza `PagoInsuficiente` y `faltante == 5.0`. |
| Cálculo de total de líneas con descuento | `Core`: total de venta monetario incorrecto | S9-02 | `tests/unit/domain/test_calculadora_venta.py::test_subtotal_descuentos_y_total_de_varias_lineas` | Subtotal 21.00, descuentos 0.40 y total 20.60. |
| Desglose IGV del total incluido | `Core`: base imponible o impuesto calculado incorrectamente | S9-03 | `tests/unit/domain/test_calculadora_venta.py::test_desglose_igv_de_118_sep_diez_y_ocho` | Para 118, base 100, IGV 18 y total 118. |
| RN-17: redondeo decimal `ROUND_HALF_UP` a dos posiciones | `Core`: diferencias de centavos en montos | S9-04 | `tests/unit/domain/test_calculadora_venta.py::test_monto_redondea_hacia_arriba_en_empate` | 2.345 se convierte en 2.35. |
| Descuento de línea dentro de 0–100 % | `Core`: descuento fuera del rango permitido | S9-05 | `tests/unit/domain/test_calculadora_venta.py::test_descuento_de_linea_fuera_de_rango_es_rechazado` | Los parámetros -1 y 101 provocan `ValidationException`. |
| Reserva no puede comprometer más stock disponible | `Core`: sobreventa o doble reserva | S9-06 | `tests/unit/domain/test_stock.py::test_reserva_no_permite_doble_compromiso` | Tras reservar 4 de 5 queda 1 disponible; reservar otras 2 provoca `StockInsuficiente`. |
| Producto requiere nombre no vacío | `Minor` en la clasificación relativa del informe | S9-07 | `tests/unit/domain/test_producto.py::test_producto_rechaza_nombre_vacio` | Nombre compuesto por espacios provoca `ValidationException`. |
| Precio de venta no puede quedar bajo costo | `Core`: venta bajo costo | S9-08 | `tests/unit/domain/test_producto.py::test_producto_rechaza_precio_debajo_del_costo` | Costo 10 y venta 5 provocan `ValidationException`. |
| Código de barras duplicado se rechaza en persistencia | `Core`: duplicidad de catálogo; el informe clasifica el caso como lento y de integración | S9-09 | `tests/integration/test_producto_repository.py::test_codigo_barras_duplicado_se_rechaza` | Guardar un segundo producto con el mismo código provoca `CodigoBarrasDuplicado`. |

La matriz crea trazabilidad verificable para esta selección, pero no inventa IDs de requisitos para casos que no los tienen en sus fuentes. Para una cobertura completa del plan se necesita enlazar cada requisito funcional vigente y riesgo aprobado con su conjunto de casos, incluidos los módulos que no aparecen en la selección S9.

## Organización y uso del plan

1. Mantener el alcance unitario en dominio y aplicación; reservar `tests/integration/` para persistencia y adaptadores reales.
2. Usar los IDs S9 existentes al comunicar resultados de esa selección; no reutilizarlos para pruebas distintas.
3. Para cada nuevo caso, registrar el requisito/regla fuente, riesgo, identificador estable, ruta/nombre de test y resultado esperado antes de implementarlo.
4. Al reportar una ejecución, anotar comando, entorno/perfil, fecha y alcance desde evidencia generada por el runner. Este documento no registra una ejecución nueva.
5. Revisar independencia, repetibilidad y duración de la suite completa antes de declarar FIRST como cumplimiento general.

## Pendientes para la evaluación

- Aclarar con la docente qué significa exactamente el requisito xUnit y documentar la respuesta; no cambiar de runner sin esa aclaración.
- Ampliar la trazabilidad al inventario vigente de requisitos y riesgos del proyecto, no solo a los nueve casos seleccionados en Semana 9.
- Aportar evidencia reciente de ejecución y revisión de FIRST para el alcance que se presente en la evaluación.
- Precisar criterios verificables de rapidez y repetibilidad si la rúbrica requiere cobertura sistemática, y medirlos en ejecuciones identificadas.
