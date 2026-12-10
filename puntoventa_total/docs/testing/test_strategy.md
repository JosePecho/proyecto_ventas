# Estrategia de pruebas

## Herramientas y alcance de la configuración

El repositorio usa **pytest** como runner y **pytest-django** para integrar Django con la colección y el acceso controlado a la base de datos. La configuración está en `[tool.pytest.ini_options]` de `pyproject.toml`: descubre `test_*.py` bajo `tests/`, carga `config.settings.testing`, exige marcadores registrados (`--strict-markers`) y configura la salida resumida. `requirements/testing.txt` declara pytest, pytest-django y herramientas complementarias. No hay evidencia de que el proyecto configure un runner xUnit específico.

Las pruebas unitarias se encuentran principalmente en `tests/unit/domain/`, `tests/unit/application/` y en carpetas por módulo como `tests/unit/inventory/`, `tests/unit/catalog/` y `tests/unit/assistant/`. `tests/unit/conftest.py` documenta que las unitarias no deben acceder a la BD; `tests/conftest.py` provee fixtures compartidas. La presencia de una ruta o configuración no demuestra que todas las pruebas hayan sido ejecutadas recientemente.

## Piramide

| Nivel | Directoria | Marker | Base de datos | Objetivo |
|---|---|---|---|---|
| Unit | `tests/unit/domain` | `unit` | no | Invariantes de negocio |
| Unit | `tests/unit/application` | `unit` | no | Casos de uso con fakes |
| Integration | `tests/integration` | `integration` | si | Repositorios y transacciones |
| Functional | `tests/functional` | `functional` | si | Vistas y flujos HTTP |
| E2E | `tests/e2e` | `e2e` | si | Flujos completos de negocio |
| Performance | `tests/performance` | `performance` | opcional | Presupuestos de tiempo |

## Ejecucion

    pytest -m unit                  # rapidas, sin BD
    pytest -m integration           # con BD de prueba (sqlite en testing)
    pytest -m "functional or e2e"
    pytest --cov=src --cov-report=html

## Convenciones

1. Las pruebas de dominio construyen entidades directamente (sin mocks de ORM).
2. Los casos de uso se prueban con repositorios `MagicMock` y verificando interacciones
   (ej. "el cobro descuenta stock solo si se paga completo").
3. Las integraciones usan los repositorios reales sobre `config.settings.testing`.
4. Los e2e validan el contrato HTTP que usan templates y la cola offline.
5. Presupuestos de rendimiento: busqueda < 200ms, cobro < 100ms en aislamiento.

## Datos de prueba

- `tests/factories/*` (factory-boy) para entidades de dominio.
- `tests/conftest.py` para fixtures compartidas (`producto_faker`, `monto_base`, ...).

## Cobertura minima esperada

- `domain` + `application`: >= 85%
- `infrastructure` + `presentation`: >= 50% (se cubren via e2e)

Estas cifras por capa son objetivos escritos en esta estrategia; la configuración de cobertura en `pyproject.toml` establece un umbral global de 80 %, no gates independientes para cada capa.

## Principios FIRST y evidencia observable

La evaluación detallada, con ejemplos y limitaciones comprobables, está en `docs/testing/plan_unitarias_first_trazabilidad.md`. Resumen del estado documentado:

- **Fast:** evidencia parcial: las pruebas de dominio se marcan `fast` y evitan infraestructura; no se declara un límite de duración por prueba ni se demuestra que toda la suite unitaria cumpla uno.
- **Independent:** intención documentada mediante instancias locales, puertos inyectados y mocks en casos de aplicación. Falta una comprobación sistemática de independencia y orden para todo `tests/unit/`.
- **Repeatable:** hay ejemplos con valores fijos y escenarios de tiempo relativo. No existe una política que cubra todos los aleatorios, relojes, servicios y estados externos del conjunto.
- **Self-validating:** los ejemplos contienen aserciones explícitas y comprobaciones de excepciones. La configuración `-ra` informa resultados; no sustituye una revisión de que cada test tenga un oráculo adecuado.
- **Timely:** hay separación por niveles y marcadores `fast`/`slow`; falta un presupuesto o métrica de duración por caso y evidencia de feedback oportuno como criterio formal.

FIRST describe prácticas observables, no un atributo que pytest certifique automáticamente. El estado parcial no debe presentarse como cumplimiento total.

## Trazabilidad

La matriz de `docs/testing/plan_unitarias_first_trazabilidad.md` enlaza reglas ya nombradas, riesgos, IDs S9 existentes, funciones de test existentes y sus resultados esperados según las aserciones. El alcance es una selección representativa y rastreable, no un mapa exhaustivo de todos los requisitos y pruebas del sistema.
