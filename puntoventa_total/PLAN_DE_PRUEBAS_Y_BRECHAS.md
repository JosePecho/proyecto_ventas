# PLAN DE PRUEBAS UNITARIAS Y AUDITORÍA DE BRECHAS (SEMANAS 01 - 16)

- **Institución:** IESTP “Paucar del Sarasara” – Pausa, Ayacucho
- **Programa de Estudios:** Desarrollo de Sistemas de Información (IV Semestre)
- **Unidad Didáctica:** Pruebas Unitarias y Análisis de Datos (Periodo 2026-II)
- **Docente:** Ing. Percy Acha Taipe
- **Fecha de Auditoría:** 30/11/2026 10:43
- **Directorio Analizado:** `C:\Users\mallq\OneDrive\Desktop\proyecto_ventas\puntoventa_total`

---

## 1. STACK TECNOLÓGICO DETECTADO AUTOMÁTICAMENTE

- **Lenguaje:** Python (`.`)
- **Framework de Aplicación:** Python (Django)
- **Framework xUnit Detectado:** PyTest (**Instalado y listo**)
- **Comando de Ejecución:** `pytest -v`
- **Comando de Cobertura:** `pytest --cov=. --cov-report=term-missing`
- **Comando de Instalación Sugerido:** `pip install pytest pytest-cov pytest-mock`

---

## 2. MÉTRICAS GLOBALES DEL PROYECTO ABP (SEMANA 15)

| Indicador de Calidad | Valor Actual | Meta Recomendada (Implantación) |
| :--- | :---: | :---: |
| Archivos Fuente Analizados | 595 | 100% inventariados |
| Archivos de Prueba Detectados | 123 | ≥ 1 por módulo crítico |
| Cobertura de Archivos con Test Asociado | 29.6% (176/595) | ≥ 80.0% |
| Cumplimiento de Semanas del Sílabo (01-16) | 12/16 semanas | 16/16 semanas |

---

## 3. AUDITORÍA COMPLETA POR SEMANA DEL SÍLABO (SEMANAS 01 A 16)

| Sem. | Indicador | Sesión de Aprendizaje | Estado | Diagnóstico Técnico |
| :---: | :---: | :--- | :---: | :--- |
| 01 | C7.I1 | Conceptos Generales de Testing, Proyecto ABP e IA | ✅ COMPLETADO | 595 componentes fuente identificados en el proyecto ABP. |
| 02 | C7.I1 | Proceso de Desarrollo, Modelo V y Shift-Left Testing + IA | ✅ COMPLETADO | Estructura de pruebas integrada en el ciclo de desarrollo (Shift-Left). |
| 03 | C7.I1 | Conceptos Fundamentales de Automatización y Frameworks xUnit | ✅ COMPLETADO | Pruebas automatizables configuradas. |
| 04 | C7.I1 | Pruebas Unitarias, Principios FIRST y Diseño de Casos + IA | ✅ COMPLETADO | Pruebas auto-validables con aserciones (FIRST) detectadas. |
| 05 | C7.I1 | Componentes de un Framework xUnit (Runner, Assertions, Fixtures) | ⚠️ PENDIENTE | Falta implementar fixtures de preparación (setUp / beforeEach / @pytest.fixture). |
| 06 | C7.I1 | Instalación y Configuración de Framework xUnit | ✅ COMPLETADO | Framework xUnit configurado (PyTest). |
| 07 | C7.I1 | Diseño del Plan de Pruebas Unitarias (Alcance y Riesgos) | ✅ COMPLETADO | Documento de Plan de Pruebas detectado en el repositorio. |
| 08 | C7.I1 | Consolidación y Validación del Plan de Pruebas Unitarias | ✅ COMPLETADO | Trazabilidad plan-código en progreso. |
| 09 | C7.I2 | Construcción de Suites de Testing por Componente y Riesgo | ✅ COMPLETADO | 123 suites de prueba organizadas por componente. |
| 10 | C7.I2 | Partición de Equivalencia y Valores Límite (Positivos y Negativos) | ✅ COMPLETADO | Casos de partición inválida, errores y valores límite detectados. |
| 11 | C7.I2 | Pruebas de Caja Blanca (Sentencias, Ramas y Caminos) | ⚠️ PENDIENTE | Cobertura de archivos insuficiente (29.6%): faltan rutas if/else por probar. |
| 12 | C7.I2 | Criterios de Cobertura y Pruebas de Caja Negra | ⚠️ PENDIENTE | Reporte de cobertura generado y criterios aplicados. |
| 13 | C7.I2 | Organización Avanzada de Suites xUnit (Etiquetas y Ejecución Selectiva) | ✅ COMPLETADO | Etiquetas/agrupación avanzada (@group, @pytest.mark, describe) presentes. |
| 14 | C7.I2 | Dobles de Test: Mocks, Stubs, Fakes y Spies + IA | ✅ COMPLETADO | Dobles de test (Mocks/Stubs/Spies) implementados para aislar dependencias. |
| 15 | C7.I2 | Ejecución del Plan de Pruebas y Análisis de Datos de Implantación | ✅ COMPLETADO | Métricas y resultados listos para análisis de datos. |
| 16 | C7.I2 | Integración, Documentación y Sustentación del Plan de Pruebas | ⚠️ PENDIENTE | Documentación final y bitácora de IA listas para sustentación. |

---

## 4. DETALLE DE PRUEBAS QUE FALTAN REALIZAR POR ARCHIVO DEL SOFTWARE

### 📄 `config/health.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `healthz`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'health' probando funciones: healthz.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `config/urls.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `service_worker`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `config/settings/base.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `base`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM, Servicio de Correo / Notificaciones
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM, Servicio de Correo / Notificaciones) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `config/settings/development.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `development`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Servicio de Correo / Notificaciones
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'development' probando funciones: development.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Servicio de Correo / Notificaciones) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `config/settings/preview.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `preview`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'preview' probando funciones: preview.

### 📄 `config/settings/production.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `production`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'production' probando funciones: production.

### 📄 `config/settings/testing.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `testing`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Servicio de Correo / Notificaciones
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'testing' probando funciones: testing.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Servicio de Correo / Notificaciones) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `config/settings/testing_mysql.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `testing_mysql`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'testing_mysql' probando funciones: testing_mysql.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `deployment/gunicorn/gunicorn.conf.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `gunicorn.conf`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'gunicorn.conf' probando funciones: gunicorn.conf.

### 📄 `htmlcov/coverage_html_cb_c6c441fc.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `debounce, checkVisible, on_click, getCellValue, rowComparator, sortColumn, updateHeader`
- **Puntos de decisión (Caja Blanca):** 85 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'coverage_html_cb_c6c441fc' probando funciones: debounce, checkVisible, on_click, getCellValue, rowComparator.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 85 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `reports/check_diseno.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `check_diseno`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'check_diseno' probando funciones: check_diseno.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `reports/check_inventory_theme.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `check_inventory_theme`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'check_inventory_theme' probando funciones: check_inventory_theme.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `reports/comprobar_django_xampp.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `comprobar_django_xampp`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'comprobar_django_xampp' probando funciones: comprobar_django_xampp.

### 📄 `reports/conectar_punto_venta.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `conectar_punto_venta`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'conectar_punto_venta' probando funciones: conectar_punto_venta.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `reports/configurar_phpmyadmin_mariadb.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `configurar_phpmyadmin_mariadb`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'configurar_phpmyadmin_mariadb' probando funciones: configurar_phpmyadmin_mariadb.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `reports/configurar_xampp.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `configurar_xampp`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'configurar_xampp' probando funciones: configurar_xampp.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `reports/limpiar_reportes.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `productos_mas_vendidos`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'limpiar_reportes' probando funciones: productos_mas_vendidos.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `reports/qa_integrate_fix.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main, api`
- **Puntos de decisión (Caja Blanca):** 27 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_integrate_fix' probando funciones: main, api.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 27 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `reports/resumir_pedidos.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `resumir_pedidos`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'resumir_pedidos' probando funciones: resumir_pedidos.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `reports/trasladar_punto_venta.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `trasladar_punto_venta`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'trasladar_punto_venta' probando funciones: trasladar_punto_venta.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `reports/validar_mariadb_navegador.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `validar_mariadb_navegador`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'validar_mariadb_navegador' probando funciones: validar_mariadb_navegador.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `reports/verificar_productos_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `verificar_productos_stock`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'verificar_productos_stock' probando funciones: verificar_productos_stock.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `reports/semana11-html/coverage_html_cb_c6c441fc.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `debounce, checkVisible, on_click, getCellValue, rowComparator, sortColumn, updateHeader`
- **Puntos de decisión (Caja Blanca):** 85 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'coverage_html_cb_c6c441fc' probando funciones: debounce, checkVisible, on_click, getCellValue, rowComparator.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 85 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/aplicar_migracion_google.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 17 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'aplicar_migracion_google' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 17 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/check_assets.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'check_assets' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/check_firebase_login.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'check_firebase_login' probando funciones: main.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/check_runtime.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 9 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'check_runtime' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 9 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/crear_admin.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_admin' probando funciones: main.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/generar_clave_local.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'generar_clave_local' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/generar_ilustraciones_productos.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `generar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'generar_ilustraciones_productos' probando funciones: generar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/mariadb_local.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `download, initialize, connect, start`
- **Puntos de decisión (Caja Blanca):** 15 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP, Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'mariadb_local' probando funciones: download, initialize, connect, start.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 15 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP, Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/probar_google_mysql_local.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'probar_google_mysql_local' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_build_rf030_050_report.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `texto, codigo`
- **Puntos de decisión (Caja Blanca):** 28 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM, API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_build_rf030_050_report' probando funciones: texto, codigo.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 28 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM, API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_build_rf044_050_report.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `texto, codigo`
- **Puntos de decisión (Caja Blanca):** 9 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_build_rf044_050_report' probando funciones: texto, codigo.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 9 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_download_tools.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 9 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM, Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_download_tools' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 9 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM, Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_enable_merge_gate.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 11 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM, API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_enable_merge_gate' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 11 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM, API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_evidence_summary.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_evidence_summary' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_full_report.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `source, main`
- **Puntos de decisión (Caja Blanca):** 17 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_full_report' probando funciones: source, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 17 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_github_status.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `github_context, collect`
- **Puntos de decisión (Caja Blanca):** 31 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM, API Externa / HTTP, Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_github_status' probando funciones: github_context, collect.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 31 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM, API Externa / HTTP, Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_inventory_findings.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_inventory_findings' probando funciones: main.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_inventory_load.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `handle_starttag, ejecutar_carga, autenticar, usuario, main`
- **Puntos de decisión (Caja Blanca):** 16 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_inventory_load' probando funciones: handle_starttag, ejecutar_carga, autenticar, usuario, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 16 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_inventory_mysql.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_inventory_mysql' probando funciones: main.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_inventory_mysql_native.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cargar_zonas, main`
- **Puntos de decisión (Caja Blanca):** 13 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_inventory_mysql_native' probando funciones: cargar_zonas, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 13 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_profile_pos.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pytest_configure, ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_profile_pos' probando funciones: pytest_configure, ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_redis_native.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `redis_temporal, main`
- **Puntos de decisión (Caja Blanca):** 13 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_redis_native' probando funciones: redis_temporal, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 13 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_reportes_unit_gate.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_reportes_unit_gate' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_rf030_050_evidence.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `huella_archivo, huella_codigo, artefactos, perfil, main`
- **Puntos de decisión (Caja Blanca):** 45 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_rf030_050_evidence' probando funciones: huella_archivo, huella_codigo, artefactos, perfil, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 45 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_semana11_caja_blanca.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `rank, main`
- **Puntos de decisión (Caja Blanca):** 30 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_semana11_caja_blanca' probando funciones: rank, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 30 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_semana9.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_semana9' probando funciones: main.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_semana9_auditoria.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pytest_configure, main`
- **Puntos de decisión (Caja Blanca):** 11 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_semana9_auditoria' probando funciones: pytest_configure, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 11 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/qa_semana9_informe.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main, code`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_semana9_informe' probando funciones: main, code.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_site_audit_evidence.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `fingerprint, main`
- **Puntos de decisión (Caja Blanca):** 14 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_site_audit_evidence' probando funciones: fingerprint, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 14 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/qa_unit_gate.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'qa_unit_gate' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/reporte_clases_parametrizadas.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `generar`
- **Puntos de decisión (Caja Blanca):** 30 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_clases_parametrizadas' probando funciones: generar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 30 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `scripts/seed_data.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'seed_data' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/seed_productos_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `codigo_interno, main`
- **Puntos de decisión (Caja Blanca):** 23 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM, Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'seed_productos_stock' probando funciones: codigo_interno, main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 23 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM, Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `scripts/verificar_respaldo_google.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `huella, main, escapar`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'verificar_respaldo_google' probando funciones: huella, main, escapar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/application/dto/auditoria_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'auditoria_dto' probando funciones: desde_entidad.

### 📄 `src/modules/auditing/application/use_cases/consultar_auditoria.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_auditoria' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/application/use_cases/rastrear_transaccion.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'rastrear_transaccion' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/application/use_cases/registrar_auditoria.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registrar_auditoria' probando funciones: ejecutar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/domain/entities/registro_auditoria.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `detalle_json, crear`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registro_auditoria' probando funciones: detalle_json, crear.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/auditing/domain/repositories/auditoria_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `guardar, buscar_por_id, consultar, trazas_de_entidad`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'auditoria_repository' probando funciones: guardar, buscar_por_id, consultar, trazas_de_entidad.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_auditoria_repository`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_auditoria_repository.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/infrastructure/request_audit.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `registrar, auditar_tarea, ejecutar`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'request_audit' probando funciones: registrar, auditar_tarea, ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/infrastructure/logging/audit_logger.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `logger, registrar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'audit_logger' probando funciones: logger, registrar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/auditing/infrastructure/persistence/django_models/auditoria_model.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `auditoria_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/infrastructure/persistence/mappers/auditoria_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'auditoria_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/infrastructure/persistence/repositories/django_auditoria_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `guardar, buscar_por_id, consultar, trazas_de_entidad`
- **Puntos de decisión (Caja Blanca):** 9 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_auditoria_repository' probando funciones: guardar, buscar_por_id, consultar, trazas_de_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 9 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/auditing/presentation/forms/filtro_auditoria_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'filtro_auditoria_form' probando funciones: clean.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/auditing/presentation/views/auditoria_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `auditoria_view`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'auditoria_view' probando funciones: auditoria_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/application/dto/arqueo_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `arqueo_dto`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'arqueo_dto' probando funciones: arqueo_dto.

### 📄 `src/modules/cash_register/application/dto/turno_dto.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'turno_dto' probando funciones: desde_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/cash_register/application/ports/ventas_turno_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `total_ventas, pagos_del_turno, contar_ventas`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ventas_turno_port' probando funciones: total_ventas, pagos_del_turno, contar_ventas.

### 📄 `src/modules/cash_register/application/use_cases/abrir_turno.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'abrir_turno' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/application/use_cases/calcular_diferencia.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'calcular_diferencia' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/application/use_cases/cerrar_turno.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cerrar_turno' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/application/use_cases/consultar_arqueo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_arqueo' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/application/use_cases/registrar_movimiento.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registrar_movimiento' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/domain/entities/movimiento_caja.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `es_ingreso, es_egreso, firmar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'movimiento_caja' probando funciones: es_ingreso, es_egreso, firmar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/domain/entities/turno_caja.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `esta_abierto, registrar_cierre, saldo_esperado`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'turno_caja' probando funciones: esta_abierto, registrar_cierre, saldo_esperado.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/domain/enums/estado_turno.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'estado_turno' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/cash_register/domain/exceptions/caja_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `caja_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'caja_exceptions' probando funciones: caja_exceptions.

### 📄 `src/modules/cash_register/domain/repositories/turno_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_abierto_por_cajero, guardar, registrar_movimiento, movimientos_del_turno, listar_historico`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'turno_repository' probando funciones: buscar_por_id, buscar_abierto_por_cajero, guardar, registrar_movimiento, movimientos_del_turno.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/domain/services/calculadora_arqueo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ingresos, egresos, saldo_sistema, diferencia, es_congruente, desglose_por_metodo`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'calculadora_arqueo' probando funciones: ingresos, egresos, saldo_sistema, diferencia, es_congruente.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_turno_repository, construir_ventas_turno_port`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_turno_repository, construir_ventas_turno_port.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/infrastructure/adapters/ventas_turno_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `total_ventas, pagos_del_turno, contar_ventas`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ventas_turno_adapter' probando funciones: total_ventas, pagos_del_turno, contar_ventas.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/infrastructure/persistence/django_models/movimiento_caja_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `movimiento_caja_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'movimiento_caja_model' probando funciones: movimiento_caja_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/infrastructure/persistence/django_models/turno_caja_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `turno_caja_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'turno_caja_model' probando funciones: turno_caja_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/infrastructure/persistence/mappers/turno_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `turno_a_dominio, turno_a_modelo, movimiento_a_dominio, movimiento_a_modelo`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'turno_mapper' probando funciones: turno_a_dominio, turno_a_modelo, movimiento_a_dominio, movimiento_a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/infrastructure/persistence/repositories/django_turno_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_abierto_por_cajero, guardar, registrar_movimiento, movimientos_del_turno, listar_historico`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_turno_repository' probando funciones: buscar_por_id, buscar_abierto_por_cajero, guardar, registrar_movimiento, movimientos_del_turno.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/presentation/forms/apertura_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apertura_form`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apertura_form' probando funciones: apertura_form.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).

### 📄 `src/modules/cash_register/presentation/forms/cierre_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cierre_form`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cierre_form' probando funciones: cierre_form.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).

### 📄 `src/modules/cash_register/presentation/views/apertura_caja_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apertura_caja_view`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apertura_caja_view' probando funciones: apertura_caja_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/presentation/views/arqueo_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `arqueo_view`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'arqueo_view' probando funciones: arqueo_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/cash_register/presentation/views/cierre_caja_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cierre_caja_view`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cierre_caja_view' probando funciones: cierre_caja_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/dto/categoria_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'categoria_dto' probando funciones: desde_entidad.

### 📄 `src/modules/catalog/application/dto/producto_input.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `producto_input`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_input' probando funciones: producto_input.

### 📄 `src/modules/catalog/application/dto/producto_output.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_output' probando funciones: desde_entidad.

### 📄 `src/modules/catalog/application/ports/disponibilidad_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `stock_disponible, stock_disponible_lote, tiene_stock_minimo`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'disponibilidad_port' probando funciones: stock_disponible, stock_disponible_lote, tiene_stock_minimo.

### 📄 `src/modules/catalog/application/use_cases/actualizar_categoria.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'actualizar_categoria' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/actualizar_producto.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 12 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'actualizar_producto' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 12 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/buscar_por_codigo_barras.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar, encontrar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'buscar_por_codigo_barras' probando funciones: ejecutar, encontrar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/buscar_producto.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'buscar_producto' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/consultar_disponibilidad.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_disponibilidad' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/crear_categoria.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_categoria' probando funciones: ejecutar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/crear_producto.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_producto' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/descontinuar_producto.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'descontinuar_producto' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/filtrar_por_categoria.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'filtrar_por_categoria' probando funciones: ejecutar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/application/use_cases/listar_productos.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'listar_productos' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/domain/entities/categoria.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `renombrar, mover_a_posicion`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'categoria' probando funciones: renombrar, mover_a_posicion.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/catalog/domain/entities/producto.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `precio_venta, disponible_para_vender, verificar_disponibilidad_venta, actualizar_precios, descontinuar, reactivar, renombrar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/domain/enums/estado_producto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'estado_producto' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/catalog/domain/exceptions/producto_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `producto_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_exceptions' probando funciones: producto_exceptions.

### 📄 `src/modules/catalog/domain/repositories/categoria_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_slug, listar, guardar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'categoria_repository' probando funciones: buscar_por_id, buscar_por_slug, listar, guardar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/domain/repositories/producto_repository.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_codigo_barras, listar, contar, guardar, existe_codigo_barras`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/domain/value_objects/precio.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `margen_pct, ganancia_unitaria, aplicar_descuento_pct`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'precio' probando funciones: margen_pct, ganancia_unitaria, aplicar_descuento_pct.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_producto_repository, construir_categoria_repository, construir_disponibilidad_port`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_producto_repository, construir_categoria_repository, construir_disponibilidad_port.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/adapters/disponibilidad_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `stock_disponible, stock_disponible_lote, tiene_stock_minimo`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'disponibilidad_adapter' probando funciones: stock_disponible, stock_disponible_lote, tiene_stock_minimo.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/persistence/django_models/categoria_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `categoria_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'categoria_model' probando funciones: categoria_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/persistence/django_models/producto_model.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `producto_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/persistence/mappers/categoria_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'categoria_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/persistence/mappers/producto_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/persistence/repositories/django_categoria_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_slug, listar, guardar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_categoria_repository' probando funciones: buscar_por_id, buscar_por_slug, listar, guardar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/infrastructure/persistence/repositories/django_producto_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_queryset, buscar_por_id, buscar_por_codigo_barras, listar, contar, guardar, existe_codigo_barras`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_producto_repository' probando funciones: _queryset, buscar_por_id, buscar_por_codigo_barras, listar, contar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/presentation/stock_carrito.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cantidades_en_carrito`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'stock_carrito' probando funciones: cantidades_en_carrito.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/presentation/forms/categoria_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `categoria_form`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'categoria_form' probando funciones: categoria_form.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).

### 📄 `src/modules/catalog/presentation/forms/producto_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean_categoria_id, clean`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_form' probando funciones: clean_categoria_id, clean.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/presentation/views/catalogo_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `catalogo_view`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'catalogo_view' probando funciones: catalogo_view.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/presentation/views/categoria_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `categoria_view`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'categoria_view' probando funciones: categoria_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/presentation/views/producto_admin_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `productos_admin, producto_form_view, _guardar_producto, producto_descontinuar_view`
- **Puntos de decisión (Caja Blanca):** 9 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_admin_view' probando funciones: productos_admin, producto_form_view, _guardar_producto, producto_descontinuar_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 9 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/presentation/views/producto_detalle_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `producto_detalle_view`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_detalle_view' probando funciones: producto_detalle_view.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/catalog/templatetags/producto_imagen.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `imagen_ilustrativa`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'producto_imagen' probando funciones: imagen_ilustrativa.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/customers/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/application/dto/cliente_input.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cliente_input`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cliente_input' probando funciones: cliente_input.

### 📄 `src/modules/customers/application/dto/cliente_output.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cliente_output' probando funciones: desde_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/customers/application/ports/historial_compras_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `compras_del_cliente, total_gastado`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'historial_compras_port' probando funciones: compras_del_cliente, total_gastado.

### 📄 `src/modules/customers/application/use_cases/actualizar_cliente.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'actualizar_cliente' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/application/use_cases/calcular_frecuencia_compras.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'calcular_frecuencia_compras' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/application/use_cases/consultar_cliente.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `por_id, por_dni, listar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_cliente' probando funciones: por_id, por_dni, listar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/application/use_cases/consultar_historial_compras.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_historial_compras' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/application/use_cases/eliminar_datos_cliente.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'eliminar_datos_cliente' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/application/use_cases/registrar_cliente.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registrar_cliente' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/domain/entities/cliente.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `actualizar_contacto, acumular_puntos, canjear_puntos, anonimizar`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/domain/exceptions/cliente_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cliente_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cliente_exceptions' probando funciones: cliente_exceptions.

### 📄 `src/modules/customers/domain/repositories/cliente_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_dni, buscar_por_usuario, listar, guardar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cliente_repository' probando funciones: buscar_por_id, buscar_por_dni, buscar_por_usuario, listar, guardar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/domain/services/frecuencia_compra.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `dias_entre_compras, clasificar, ultimo_intervalo`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'frecuencia_compra' probando funciones: dias_entre_compras, clasificar, ultimo_intervalo.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/customers/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_cliente_repository, construir_historial_port`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_cliente_repository, construir_historial_port.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/infrastructure/adapters/historial_compras_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `compras_del_cliente, total_gastado`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'historial_compras_adapter' probando funciones: compras_del_cliente, total_gastado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/infrastructure/persistence/django_models/cliente_model.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `cliente_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/infrastructure/persistence/mappers/cliente_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cliente_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/infrastructure/persistence/repositories/django_cliente_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_dni, buscar_por_usuario, listar, guardar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_cliente_repository' probando funciones: buscar_por_id, buscar_por_dni, buscar_por_usuario, listar, guardar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/presentation/forms/perfil_cliente_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `perfil_cliente_form`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'perfil_cliente_form' probando funciones: perfil_cliente_form.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).

### 📄 `src/modules/customers/presentation/forms/registro_cliente_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean_dni`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registro_cliente_form' probando funciones: clean_dni.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/presentation/forms/registro_web_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean_email, clean_dni, clean`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registro_web_form' probando funciones: clean_email, clean_dni, clean.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/presentation/views/historial_compras_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `historial_compras_view`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'historial_compras_view' probando funciones: historial_compras_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/presentation/views/perfil_cliente_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `perfil_cliente_view`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'perfil_cliente_view' probando funciones: perfil_cliente_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/customers/presentation/views/registro_cliente_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `registro_cliente_view, registro_web_view`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registro_cliente_view' probando funciones: registro_cliente_view, registro_web_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/application/dto/google_identity.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `google_identity`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_identity' probando funciones: google_identity.

### 📄 `src/modules/identity/application/dto/usuario_input.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `usuario_input`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_input' probando funciones: usuario_input.

### 📄 `src/modules/identity/application/dto/usuario_output.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_output' probando funciones: desde_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/application/ports/google_identity_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `verificar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_identity_port' probando funciones: verificar.

### 📄 `src/modules/identity/application/ports/google_vinculo_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_usuario`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_vinculo_port' probando funciones: buscar_usuario.

### 📄 `src/modules/identity/application/ports/password_hasher_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `hash, verificar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'password_hasher_port' probando funciones: hash, verificar.

### 📄 `src/modules/identity/application/use_cases/actualizar_usuario.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'actualizar_usuario' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/application/use_cases/asignar_rol.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'asignar_rol' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/application/use_cases/autenticar_google.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar, por_identidad`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'autenticar_google' probando funciones: ejecutar, por_identidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/application/use_cases/autenticar_usuario.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'autenticar_usuario' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/application/use_cases/crear_usuario.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_usuario' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/application/use_cases/desactivar_usuario.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'desactivar_usuario' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/application/use_cases/verificar_permisos.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar, puede`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'verificar_permisos' probando funciones: ejecutar, puede.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/domain/entities/usuario.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `puede_autenticarse, registrar_intentofallido, registrar_acceso_exitoso, cambiar_rol, desactivar, cambiar_password, es_administrador`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario' probando funciones: puede_autenticarse, registrar_intentofallido, registrar_acceso_exitoso, cambiar_rol, desactivar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/domain/enums/estado_usuario.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'estado_usuario' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/domain/enums/rol_usuario.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'rol_usuario' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/domain/exceptions/usuario_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `usuario_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_exceptions' probando funciones: usuario_exceptions.

### 📄 `src/modules/identity/domain/repositories/usuario_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_username, buscar_por_email, buscar_por_email_unico, listar, guardar, eliminar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_repository' probando funciones: buscar_por_id, buscar_por_username, buscar_por_email, buscar_por_email_unico, listar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/domain/services/politica_permisos.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `permisos_de, puede, puede_todos, puede_alguno`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'politica_permisos' probando funciones: permisos_de, puede, puede_todos, puede_alguno.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_repositorio, construir_hasher`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_repositorio, construir_hasher.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/google_registration_service.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `exigir_activo, usuario_por_email, perfil_cliente, necesita_perfil, resolver_google, autenticar_para_vincular, vincular_google, hash, completar_google`
- **Puntos de decisión (Caja Blanca):** 24 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_registration_service' probando funciones: exigir_activo, usuario_por_email, perfil_cliente, necesita_perfil, resolver_google.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 24 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/persistence/django_models/google_vinculo_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clave_google, save`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_vinculo_model' probando funciones: clave_google, save.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/persistence/django_models/usuario_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `usuario_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_model' probando funciones: usuario_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/persistence/django_models/__init__.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `__init__`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/persistence/mappers/usuario_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/persistence/repositories/django_usuario_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_username, buscar_por_email, listar, buscar_por_email_unico, guardar, eliminar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_usuario_repository' probando funciones: buscar_por_id, buscar_por_username, buscar_por_email, listar, buscar_por_email_unico.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/persistence/repositories/google_vinculo_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_usuario`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_vinculo_repository' probando funciones: buscar_usuario.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/infrastructure/security/django_auth_adapter.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `hash, verificar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_auth_adapter' probando funciones: hash, verificar.

### 📄 `src/modules/identity/infrastructure/security/firebase_google_adapter.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `obtener_firebase_app, verificar, revalidar`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/presentation/forms/google_forms.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean_dni`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_forms' probando funciones: clean_dni.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/presentation/forms/login_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `login_form`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'login_form' probando funciones: login_form.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).

### 📄 `src/modules/identity/presentation/forms/usuario_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean_password`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_form' probando funciones: clean_password.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/presentation/permissions/role_required.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `role_required, envolver, interna, permission_required, envolver, interna`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'role_required' probando funciones: role_required, envolver, interna, permission_required, envolver.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/identity/presentation/views/google_login_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `guardar_pendiente, leer_pendiente, pendiente_invalido, render_datos, google_login_view, google_vincular_view, google_completar_view, google_cancelar_view`
- **Puntos de decisión (Caja Blanca):** 20 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'google_login_view' probando funciones: guardar_pendiente, leer_pendiente, pendiente_invalido, render_datos, google_login_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 20 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/presentation/views/login_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `login_view, render_login, contexto_login`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'login_view' probando funciones: login_view, render_login, contexto_login.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/presentation/views/logout_view.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `logout_view`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'logout_view' probando funciones: logout_view.

### 📄 `src/modules/identity/presentation/views/session_login.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `establecer_sesion, destino_seguro`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'session_login' probando funciones: establecer_sesion, destino_seguro.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/identity/presentation/views/usuario_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `lista_usuarios, crear_usuario_view, desactivar_usuario_view, editar_usuario_view`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'usuario_view' probando funciones: lista_usuarios, crear_usuario_view, desactivar_usuario_view, editar_usuario_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/dto/lote_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'lote_dto' probando funciones: desde_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/application/dto/movimiento_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'movimiento_dto' probando funciones: desde_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/application/dto/stock_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `stock_dto`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'stock_dto' probando funciones: stock_dto.

### 📄 `src/modules/inventory/application/ports/notificacion_stock_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `notificar_stock_minimo, notificar_vencimiento`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'notificacion_stock_port' probando funciones: notificar_stock_minimo, notificar_vencimiento.

### 📄 `src/modules/inventory/application/use_cases/ajustar_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ajustar_stock' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/alertar_stock_minimo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'alertar_stock_minimo' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/alertar_vencimientos.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'alertar_vencimientos' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/confirmar_salida_reservada.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'confirmar_salida_reservada' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/consultar_kardex.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_kardex' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/consultar_lotes.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar, ejecutar_vencidos`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_lotes' probando funciones: ejecutar, ejecutar_vencidos.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/consultar_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_stock' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/descontar_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'descontar_stock' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/liberar_reserva.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar, liberar_expiradas`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'liberar_reserva' probando funciones: ejecutar, liberar_expiradas.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/recibir_mercaderia.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'recibir_mercaderia' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/registrar_merma.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'registrar_merma' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/application/use_cases/reservar_stock.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/domain/entities/existencia.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `disponible, aplicar_entrada, aplicar_salida, reservar, liberar, confirmar_reserva, _validar_cantidad, con_stock_minimo`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'existencia' probando funciones: disponible, aplicar_entrada, aplicar_salida, reservar, liberar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/domain/entities/lote.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `agotado, dias_para_vencer, descontar, vencido`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'lote' probando funciones: agotado, dias_para_vencer, descontar, vencido.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/domain/entities/movimiento_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_validar_coherencia, es_entrada, signo`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'movimiento_stock' probando funciones: _validar_coherencia, es_entrada, signo.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/domain/entities/reserva_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `activa, exspirada, confirmar, liberar, extender`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reserva_stock' probando funciones: activa, exspirada, confirmar, liberar, extender.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/domain/enums/motivo_merma.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'motivo_merma' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/domain/enums/tipo_movimiento.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `entradas, opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'tipo_movimiento' probando funciones: entradas, opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/domain/events/stock_actualizado.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `stock_actualizado`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'stock_actualizado' probando funciones: stock_actualizado.

### 📄 `src/modules/inventory/domain/events/stock_minimo_alcanzado.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `stock_minimo_alcanzado`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'stock_minimo_alcanzado' probando funciones: stock_minimo_alcanzado.

### 📄 `src/modules/inventory/domain/exceptions/stock_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `stock_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'stock_exceptions' probando funciones: stock_exceptions.

### 📄 `src/modules/inventory/domain/repositories/lote_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, listar_por_producto, guardar, lotes_por_vencer, lotes_vencidos`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'lote_repository' probando funciones: buscar_por_id, listar_por_producto, guardar, lotes_por_vencer, lotes_vencidos.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/domain/repositories/movimiento_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `contar_kardex, guardar, kardex, total_entradas`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'movimiento_repository' probando funciones: contar_kardex, guardar, kardex, total_entradas.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/domain/repositories/reserva_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, listar_por_referencia, listar_activas_expiradas, guardar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reserva_repository' probando funciones: buscar_por_id, listar_por_referencia, listar_activas_expiradas, guardar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/domain/repositories/stock_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `disponibles, listar_existencias, umbral_minimo, obtener, disponible, guardar, productos_bajo_minimo`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'stock_repository' probando funciones: disponibles, listar_existencias, umbral_minimo, obtener, disponible.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/domain/services/politica_stock.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `umbral_minimo, dias_alerta_vencimiento, planificar_salida_peps, requiere_alerta_vencimiento, puede_registrar_merma, tipos_que_descuentan`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'politica_stock' probando funciones: umbral_minimo, dias_alerta_vencimiento, planificar_salida_peps, requiere_alerta_vencimiento, puede_registrar_merma.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_stock_repository, construir_lote_repository, construir_reserva_repository, construir_movimiento_repository, construir_notificador`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_stock_repository, construir_lote_repository, construir_reserva_repository, construir_movimiento_repository, construir_notificador.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/notifications/stock_email_notifier.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `enviar_alerta, notificar_stock_minimo, notificar_vencimiento`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Servicio de Correo / Notificaciones
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'stock_email_notifier' probando funciones: enviar_alerta, notificar_stock_minimo, notificar_vencimiento.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Servicio de Correo / Notificaciones) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/django_models/existencia_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `existencia_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'existencia_model' probando funciones: existencia_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/django_models/lote_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `lote_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'lote_model' probando funciones: lote_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/django_models/movimiento_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `movimiento_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'movimiento_model' probando funciones: movimiento_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/django_models/reserva_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `reserva_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reserva_model' probando funciones: reserva_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/mappers/lote_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'lote_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/mappers/movimiento_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'movimiento_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/repositories/django_lote_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cache_scope, _cache_scope_is_active, buscar_por_id, listar_por_producto, guardar, lotes_por_vencer, lotes_vencidos`
- **Puntos de decisión (Caja Blanca):** 15 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_lote_repository' probando funciones: cache_scope, _cache_scope_is_active, buscar_por_id, listar_por_producto, guardar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 15 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/repositories/django_movimiento_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `guardar, _kardex_queryset, contar_kardex, kardex, total_entradas`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_movimiento_repository' probando funciones: guardar, _kardex_queryset, contar_kardex, kardex, total_entradas.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/repositories/django_reserva_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_a_dominio, buscar_por_id, listar_por_referencia, listar_activas_expiradas, guardar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_reserva_repository' probando funciones: _a_dominio, buscar_por_id, listar_por_referencia, listar_activas_expiradas, guardar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/persistence/repositories/django_stock_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cache_scope, _cache_scope_is_active, disponibles, obtener, disponible, guardar, notificar, umbral_minimo, listar_existencias, productos_bajo_minimo`
- **Puntos de decisión (Caja Blanca):** 25 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_stock_repository' probando funciones: cache_scope, _cache_scope_is_active, disponibles, obtener, disponible.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 25 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/tasks/verificar_stock_minimo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `run`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'verificar_stock_minimo' probando funciones: run.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/infrastructure/tasks/verificar_vencimientos.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `run`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'verificar_vencimientos' probando funciones: run.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/forms/ajuste_stock_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_diferencia`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ajuste_stock_form' probando funciones: a_diferencia.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/inventory/presentation/forms/kardex_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'kardex_form' probando funciones: clean.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/forms/merma_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'merma_form' probando funciones: clean.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/forms/recepcion_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean_producto_id`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'recepcion_form' probando funciones: clean_producto_id.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/views/alertas_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `alertas_view`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'alertas_view' probando funciones: alertas_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/views/inventario_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `inventario_view`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'inventario_view' probando funciones: inventario_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/views/kardex_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `kardex_view`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'kardex_view' probando funciones: kardex_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/views/merma_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `merma_view`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'merma_view' probando funciones: merma_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/inventory/presentation/views/recepcion_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `recepcion_view`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'recepcion_view' probando funciones: recepcion_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/dto/pedido_input.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pedido_input`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_input' probando funciones: pedido_input.

### 📄 `src/modules/orders/application/dto/pedido_output.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `estado_label, desde_agregado`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_output' probando funciones: estado_label, desde_agregado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/orders/application/ports/inventario_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `reservar, confirmar_reserva, liberar, stock_disponible, devolver`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'inventario_port' probando funciones: reservar, confirmar_reserva, liberar, stock_disponible, devolver.

### 📄 `src/modules/orders/application/ports/notificacion_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `notificar_pedido_confirmado, notificar_pedido_listo, notificar_pedido_cancelado`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'notificacion_port' probando funciones: notificar_pedido_confirmado, notificar_pedido_listo, notificar_pedido_cancelado.

### 📄 `src/modules/orders/application/use_cases/agregar_producto_pedido.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'agregar_producto_pedido' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/cancelar_pedido.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cancelar_pedido' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/confirmar_pedido.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/consultar_estado.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `por_numero, del_cliente, en_cocina`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_estado' probando funciones: por_numero, del_cliente, en_cocina.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/crear_pedido.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_pedido' probando funciones: ejecutar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/entregar_pedido.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'entregar_pedido' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/marcar_pedido_listo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'marcar_pedido_listo' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/notificar_pedido_listo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'notificar_pedido_listo' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/preparar_pedido.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'preparar_pedido' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/application/use_cases/seleccionar_hora_recojo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'seleccionar_hora_recojo' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/domain/aggregates/pedido_aggregate.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `agregar_producto, quitar_producto, _verificar_modificable, recalcular_total, confirmar, iniciar_preparacion, marcar_listo, entregar, cancelar, reservar_referencia, resumen`
- **Puntos de decisión (Caja Blanca):** 11 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_aggregate' probando funciones: agregar_producto, quitar_producto, _verificar_modificable, recalcular_total, confirmar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 11 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/domain/entities/detalle_pedido.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cambiar_cantidad`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'detalle_pedido' probando funciones: cambiar_cantidad.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/domain/entities/pedido.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `es_cancelable, transicionar_a, asignar_hora_recojo, cancelar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/domain/enums/estado_pedido.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones, puede_transicion_a`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'estado_pedido' probando funciones: opciones, puede_transicion_a.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/orders/domain/events/pedido_cancelado.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pedido_cancelado`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_cancelado' probando funciones: pedido_cancelado.

### 📄 `src/modules/orders/domain/events/pedido_confirmado.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pedido_confirmado`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_confirmado' probando funciones: pedido_confirmado.

### 📄 `src/modules/orders/domain/events/pedido_listo.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pedido_listo`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_listo' probando funciones: pedido_listo.

### 📄 `src/modules/orders/domain/exceptions/pedido_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pedido_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_exceptions' probando funciones: pedido_exceptions.

### 📄 `src/modules/orders/domain/repositories/pedido_repository.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_numero, guardar, listar_por_cliente, listar_por_estado, siguiente_numero`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_pedido_repository, construir_inventario_port, construir_notificador, construir_reserva_repository`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_pedido_repository, construir_inventario_port, construir_notificador, construir_reserva_repository.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/infrastructure/adapters/inventario_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `reservar, confirmar_reserva, liberar, stock_disponible, devolver`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'inventario_adapter' probando funciones: reservar, confirmar_reserva, liberar, stock_disponible, devolver.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/infrastructure/notifications/email_notifier.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_enviar, notificar_pedido_confirmado, notificar_pedido_listo, notificar_pedido_cancelado`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'email_notifier' probando funciones: _enviar, notificar_pedido_confirmado, notificar_pedido_listo, notificar_pedido_cancelado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/orders/infrastructure/notifications/sms_notifier.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_enviar, notificar_pedido_confirmado, notificar_pedido_listo, notificar_pedido_cancelado`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'sms_notifier' probando funciones: _enviar, notificar_pedido_confirmado, notificar_pedido_listo, notificar_pedido_cancelado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/orders/infrastructure/persistence/django_models/detalle_pedido_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `detalle_pedido_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'detalle_pedido_model' probando funciones: detalle_pedido_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/infrastructure/persistence/django_models/pedido_model.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `pedido_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/infrastructure/persistence/mappers/pedido_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `agregado_a_dominio, guardar_agregado`
- **Puntos de decisión (Caja Blanca):** 9 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_mapper' probando funciones: agregado_a_dominio, guardar_agregado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 9 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/infrastructure/persistence/repositories/django_pedido_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_numero, guardar, listar_por_cliente, listar_por_estado, siguiente_numero`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_pedido_repository' probando funciones: buscar_por_id, buscar_por_numero, guardar, listar_por_cliente, listar_por_estado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/infrastructure/tasks/enviar_notificacion_pedido.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `run, reintentar_pendientes`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'enviar_notificacion_pedido' probando funciones: run, reintentar_pendientes.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/presentation/ownership.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pedido_propio`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ownership' probando funciones: pedido_propio.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/presentation/forms/pedido_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `proximo_horario_recojo, clean_cliente_dni, clean_hora_recojo`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_form' probando funciones: proximo_horario_recojo, clean_cliente_dni, clean_hora_recojo.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/presentation/forms/recojo_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `recojo_form`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'recojo_form' probando funciones: recojo_form.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).

### 📄 `src/modules/orders/presentation/views/carrito_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `carrito_view, quitar_del_carrito, agregar_al_carrito`
- **Puntos de decisión (Caja Blanca):** 11 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'carrito_view' probando funciones: carrito_view, quitar_del_carrito, agregar_al_carrito.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 11 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/presentation/views/checkout_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `checkout_view`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'checkout_view' probando funciones: checkout_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/presentation/views/pedido_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `mis_pedidos_view, detalle_pedido_view, cancelar_pedido_view, cambiar_estado_view, pedidos_cocina_view`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pedido_view' probando funciones: mis_pedidos_view, detalle_pedido_view, cancelar_pedido_view, cambiar_estado_view, pedidos_cocina_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/orders/presentation/views/seguimiento_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `seguimiento_view`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'seguimiento_view' probando funciones: seguimiento_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/dto/promocion_input.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `promocion_input`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promocion_input' probando funciones: promocion_input.

### 📄 `src/modules/promotions/application/dto/promocion_output.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_entidad`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promocion_output' probando funciones: desde_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/promotions/application/ports/frecuencia_cliente_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clasificacion, compras_previas`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'frecuencia_cliente_port' probando funciones: clasificacion, compras_previas.

### 📄 `src/modules/promotions/application/use_cases/activar_promocion.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'activar_promocion' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/use_cases/actualizar_promocion.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'actualizar_promocion' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/use_cases/aplicar_descuento_frecuencia.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'aplicar_descuento_frecuencia' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/use_cases/calcular_descuento.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `por_producto, ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'calcular_descuento' probando funciones: por_producto, ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/use_cases/cancelar_promocion.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cancelar_promocion' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/use_cases/crear_promocion.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar, crear_entidad`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_promocion' probando funciones: ejecutar, crear_entidad.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/use_cases/programar_vigencia.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'programar_vigencia' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/application/use_cases/validar_promocion.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'validar_promocion' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/domain/entities/promocion.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `esta_vigente, programar, activar, cancelar, finalizar, cubre_producto, estado_label, descuento_combo, calcular_descuento`
- **Puntos de decisión (Caja Blanca):** 33 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 33 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/domain/enums/estado_promocion.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'estado_promocion' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/promotions/domain/enums/tipo_promocion.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'tipo_promocion' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/promotions/domain/exceptions/promocion_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `promocion_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promocion_exceptions' probando funciones: promocion_exceptions.

### 📄 `src/modules/promotions/domain/repositories/promocion_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, listar, listar_activas, activa_para_producto, guardar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promocion_repository' probando funciones: buscar_por_id, listar, listar_activas, activa_para_producto, guardar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/domain/services/motor_promociones.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `vigentes, mejor_para_producto, promocion_activa_para`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'motor_promociones' probando funciones: vigentes, mejor_para_producto, promocion_activa_para.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/domain/services/politica_promociones.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `validar_tope_venta, combinar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'politica_promociones' probando funciones: validar_tope_venta, combinar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/domain/value_objects/descuento.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `porcentaje, monto_fijo, aplicar_a`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_promocion_repository, construir_frecuencia_port`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_promocion_repository, construir_frecuencia_port.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/infrastructure/adapters/frecuencia_cliente_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clasificacion, compras_previas`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'frecuencia_cliente_adapter' probando funciones: clasificacion, compras_previas.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/infrastructure/persistence/django_models/promocion_model.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `promocion_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/infrastructure/persistence/mappers/promocion_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `a_dominio, a_modelo`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promocion_mapper' probando funciones: a_dominio, a_modelo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/infrastructure/persistence/repositories/django_promocion_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, listar, listar_activas, activa_para_producto, guardar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_promocion_repository' probando funciones: buscar_por_id, listar, listar_activas, activa_para_producto, guardar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/infrastructure/tasks/actualizar_estado_promociones.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `run`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'actualizar_estado_promociones' probando funciones: run.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/presentation/forms/promocion_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean`
- **Puntos de decisión (Caja Blanca):** 16 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promocion_form' probando funciones: clean.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 16 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/presentation/views/promociones_activas_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `promociones_activas_view`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promociones_activas_view' probando funciones: promociones_activas_view.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/promotions/presentation/views/promocion_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `datos_form, promocion_view, promocion_editar_view`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promocion_view' probando funciones: datos_form, promocion_view, promocion_editar_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/application/dto/inventario_reporte_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `inventario_reporte_dto`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'inventario_reporte_dto' probando funciones: inventario_reporte_dto.

### 📄 `src/modules/reporting/application/dto/utilidad_reporte_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `utilidad_reporte_dto`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'utilidad_reporte_dto' probando funciones: utilidad_reporte_dto.

### 📄 `src/modules/reporting/application/dto/ventas_reporte_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ventas_reporte_dto`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ventas_reporte_dto' probando funciones: ventas_reporte_dto.

### 📄 `src/modules/reporting/application/ports/exportador_reporte_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `exportar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'exportador_reporte_port' probando funciones: exportar.

### 📄 `src/modules/reporting/application/use_cases/reporte_baja_rotacion.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_baja_rotacion' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/application/use_cases/reporte_mayor_ganancia.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `por_margen, ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_mayor_ganancia' probando funciones: por_margen, ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/application/use_cases/reporte_productos_mas_vendidos.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_productos_mas_vendidos' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/application/use_cases/reporte_stock_minimo.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_stock_minimo' probando funciones: ejecutar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/application/use_cases/reporte_utilidad.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_utilidad' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/application/use_cases/reporte_ventas_diarias.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_ventas_diarias' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/application/use_cases/reporte_ventas_por_fecha.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_ventas_por_fecha' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/domain/repositories/reporte_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `productos_mayor_ganancia, ventas_por_dia, productos_mas_vendidos, utilidad_por_producto, rotacion_inventario, resumen_stock, totales_por_metodo_pago`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'reporte_repository' probando funciones: productos_mayor_ganancia, ventas_por_dia, productos_mas_vendidos, utilidad_por_producto, rotacion_inventario.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/domain/value_objects/rango_fechas.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `hoy, ultimos_dias, del_mes, en_dias`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'rango_fechas' probando funciones: hoy, ultimos_dias, del_mes, en_dias.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/reporting/domain/value_objects/utilidad_historica.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `agrupar_utilidad`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'utilidad_historica' probando funciones: agrupar_utilidad.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/reporting/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_reporte_repository, construir_exportador`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_reporte_repository, construir_exportador.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/infrastructure/exporters/csv_exporter.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `exportar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'csv_exporter' probando funciones: exportar.

### 📄 `src/modules/reporting/infrastructure/exporters/pdf_exporter.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `exportar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pdf_exporter' probando funciones: exportar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/reporting/infrastructure/persistence/repositories/django_reporte_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_rango, ventas_por_dia, productos_mas_vendidos, utilidad_por_producto, _utilidad_historica, rotacion_inventario, resumen_stock, productos_mayor_ganancia, totales_por_metodo_pago`
- **Puntos de decisión (Caja Blanca):** 11 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_reporte_repository' probando funciones: _rango, ventas_por_dia, productos_mas_vendidos, utilidad_por_producto, _utilidad_historica.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 11 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/presentation/forms/filtro_reporte_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `limpiar_a_rango`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'filtro_reporte_form' probando funciones: limpiar_a_rango.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/presentation/forms/rango_reporte_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean, de_request`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'rango_reporte_form' probando funciones: clean, de_request.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/presentation/views/dashboard_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `dashboard_view`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'dashboard_view' probando funciones: dashboard_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/presentation/views/inventario_reporte_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `inventario_reporte_view`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'inventario_reporte_view' probando funciones: inventario_reporte_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/presentation/views/productos_reporte_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `productos_reporte_view`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'productos_reporte_view' probando funciones: productos_reporte_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/presentation/views/utilidad_reporte_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `utilidad_reporte_view`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'utilidad_reporte_view' probando funciones: utilidad_reporte_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/reporting/presentation/views/ventas_reporte_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ventas_reporte_view`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ventas_reporte_view' probando funciones: ventas_reporte_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/apps.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `apps`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'apps' probando funciones: apps.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/models.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `models`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'models' probando funciones: models.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/commands/crear_venta_command.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `crear_venta_command`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_venta_command' probando funciones: crear_venta_command.

### 📄 `src/modules/sales/application/commands/procesar_pago_command.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `procesar_pago_command`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'procesar_pago_command' probando funciones: procesar_pago_command.

### 📄 `src/modules/sales/application/dto/pago_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pago_dto`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pago_dto' probando funciones: pago_dto.

### 📄 `src/modules/sales/application/dto/venta_input.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `venta_input`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_input' probando funciones: venta_input.

### 📄 `src/modules/sales/application/dto/venta_output.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `desde_agregado`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_output' probando funciones: desde_agregado.

### 📄 `src/modules/sales/application/ports/auditoria_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `registrar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'auditoria_port' probando funciones: registrar.

### 📄 `src/modules/sales/application/ports/inventario_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `descontar, reservar, confirmar_reserva, devolver, stock_disponible, verificar_disponibilidad_lote`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'inventario_port' probando funciones: descontar, reservar, confirmar_reserva, devolver, stock_disponible.

### 📄 `src/modules/sales/application/ports/promociones_port.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `descuento_producto, descuento_venta, promocion_aplicable`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promociones_port' probando funciones: descuento_producto, descuento_venta, promocion_aplicable.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/ports/ticket_port.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `emitir, nombre_archivo`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ticket_port' probando funciones: emitir, nombre_archivo.

### 📄 `src/modules/sales/application/queries/obtener_venta_query.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `por_id, por_ticket`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'obtener_venta_query' probando funciones: por_id, por_ticket.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/agregar_producto.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `ejecutar, agregar_linea, aplicar_beneficio_linea`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/anular_venta.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/aplicar_promocion.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/calcular_total.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar, desglose`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'calcular_total' probando funciones: ejecutar, desglose.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/cerrar_venta.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cerrar_venta' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/consultar_venta.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `por_ticket, del_dia, del_turno`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'consultar_venta' probando funciones: por_ticket, del_dia, del_turno.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/crear_venta.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'crear_venta' probando funciones: ejecutar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/eliminar_producto.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'eliminar_producto' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/emitir_ticket.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'emitir_ticket' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/modificar_cantidad.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'modificar_cantidad' probando funciones: ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/preparar_beneficios.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `aplicar, ejecutar`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'preparar_beneficios' probando funciones: aplicar, ejecutar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/application/use_cases/procesar_pago.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `ejecutar`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/domain/aggregates/venta_aggregate.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `agregar_producto, modificar_cantidad, eliminar_producto, aplicar_descuento_linea, aplicar_descuento_venta, _verificar_carrito_modificable, _linea, calcular_totales, registrar_pago, total_pagado, saldo_pendiente, cerrar`
- **Puntos de decisión (Caja Blanca):** 15 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_aggregate' probando funciones: agregar_producto, modificar_cantidad, eliminar_producto, aplicar_descuento_linea, aplicar_descuento_venta.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 15 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/domain/entities/detalle_venta.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `subtotal, total, aplicar_descuento_pct, cambiar_cantidad`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'detalle_venta' probando funciones: subtotal, total, aplicar_descuento_pct, cambiar_cantidad.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/domain/entities/pago.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `efectivo, monto`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/domain/entities/venta.py` — Prioridad: **MEDIA** (Con test parcial)
- **Funciones/Métodos detectados:** `es_borrador, es_pagada, verificar_modificable, marcar_pagada, anular, puede_anularse`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/sales/domain/enums/estado_venta.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `opciones`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'estado_venta' probando funciones: opciones.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/sales/domain/events/venta_anulada.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `venta_anulada`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_anulada' probando funciones: venta_anulada.

### 📄 `src/modules/sales/domain/events/venta_pagada.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `venta_pagada`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_pagada' probando funciones: venta_pagada.

### 📄 `src/modules/sales/domain/exceptions/venta_exceptions.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `venta_exceptions`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_exceptions' probando funciones: venta_exceptions.

### 📄 `src/modules/sales/domain/repositories/venta_repository.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_numero_ticket, guardar, listar_por_turno, listar_por_fecha, siguiente_numero_ticket`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/domain/services/calculadora_venta.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `subtotal, descuentos, total, desglose_igv, vuelto, calcular_linea`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/domain/value_objects/metodo_pago.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `es_efectivo`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'metodo_pago' probando funciones: es_efectivo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/factories.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `construir_venta_repository, construir_inventario_port, construir_promociones_port, construir_ticket_port, construir_auditoria_port`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'factories' probando funciones: construir_venta_repository, construir_inventario_port, construir_promociones_port, construir_ticket_port, construir_auditoria_port.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/adapters/inventario_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `descontar, reservar, confirmar_reserva, devolver, stock_disponible, verificar_disponibilidad_lote`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'inventario_adapter' probando funciones: descontar, reservar, confirmar_reserva, devolver, stock_disponible.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/adapters/promociones_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `descuento_producto, descuento_venta, promocion_aplicable`
- **Puntos de decisión (Caja Blanca):** 8 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'promociones_adapter' probando funciones: descuento_producto, descuento_venta, promocion_aplicable.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 8 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/auditing/auditoria_adapter.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `registrar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'auditoria_adapter' probando funciones: registrar.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/external_services/ticket_printer.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `emitir, nombre_archivo`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ticket_printer' probando funciones: emitir, nombre_archivo.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/modules/sales/infrastructure/persistence/django_models/detalle_venta_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `detalle_venta_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'detalle_venta_model' probando funciones: detalle_venta_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/persistence/django_models/pago_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pago_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pago_model' probando funciones: pago_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/persistence/django_models/ticket_sequence_model.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ticket_sequence_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ticket_sequence_model' probando funciones: ticket_sequence_model.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/persistence/django_models/venta_model.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `venta_model`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/persistence/mappers/venta_mapper.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `venta_a_dominio, agregado_a_dominio, guardar_agregado`
- **Puntos de decisión (Caja Blanca):** 25 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_mapper' probando funciones: venta_a_dominio, agregado_a_dominio, guardar_agregado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 25 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/infrastructure/persistence/repositories/django_venta_repository.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `buscar_por_id, buscar_por_numero_ticket, guardar, listar_por_turno, listar_por_fecha, siguiente_numero_ticket`
- **Puntos de decisión (Caja Blanca):** 10 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'django_venta_repository' probando funciones: buscar_por_id, buscar_por_numero_ticket, guardar, listar_por_turno, listar_por_fecha.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 10 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/forms/pago_form.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clean`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pago_form' probando funciones: clean.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/forms/venta_form.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `venta_form`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_form' probando funciones: venta_form.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).

### 📄 `src/modules/sales/presentation/permissions/venta_permissions.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `venta_propia, interna, requiere_caja_abierta, interna`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_permissions' probando funciones: venta_propia, interna, requiere_caja_abierta, interna.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/views/anulacion_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `anulacion_view`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'anulacion_view' probando funciones: anulacion_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/views/cliente_venta_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `asignar_cliente_view`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'cliente_venta_view' probando funciones: asignar_cliente_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/views/pago_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pago_view`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pago_view' probando funciones: pago_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/views/pos_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `pos_view, buscar_producto_pos, agregar_producto_pos, modificar_cantidad_pos, eliminar_producto_pos`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pos_view' probando funciones: pos_view, buscar_producto_pos, agregar_producto_pos, modificar_cantidad_pos, eliminar_producto_pos.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/views/ticket_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ticket_view`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'ticket_view' probando funciones: ticket_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/modules/sales/presentation/views/venta_view.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `ventas_dia_view`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'venta_view' probando funciones: ventas_dia_view.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `src/shared/application/dto/pagination_dto.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `total_paginas, tiene_anterior, tiene_siguiente, a_contexto`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pagination_dto' probando funciones: total_paginas, tiene_anterior, tiene_siguiente, a_contexto.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/application/exceptions/application_exception.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `application_exception`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'application_exception' probando funciones: application_exception.

### 📄 `src/shared/application/interfaces/event_publisher.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `publicar`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'event_publisher' probando funciones: publicar.

### 📄 `src/shared/application/interfaces/unit_of_work.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `commit, rollback, repositorio, commit, rollback, commit, rollback`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'unit_of_work' probando funciones: commit, rollback, repositorio, commit, rollback.

### 📄 `src/shared/domain/clock.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `utc_now`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'clock' probando funciones: utc_now.

### 📄 `src/shared/domain/entities/base_entity.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_validar, _requerir, marcar_actualizado, desactivar, activar, _publicar, eventos_pendientes, limpiar_eventos`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'base_entity' probando funciones: _validar, _requerir, marcar_actualizado, desactivar, activar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/domain/events/domain_event.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `nombre, a_dict`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'domain_event' probando funciones: nombre, a_dict.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/domain/exceptions/domain_exception.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `domain_exception`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'domain_exception' probando funciones: domain_exception.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/domain/exceptions/validation_exception.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `validation_exception`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'validation_exception' probando funciones: validation_exception.

### 📄 `src/shared/domain/value_objects/codigo_barras.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `checksum_ean13_valido`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/domain/value_objects/dni.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `enmascarado`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'dni' probando funciones: enmascarado.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/domain/value_objects/monto.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `_mismo_tipo, es_cero, porcentaje, a_float`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'monto' probando funciones: _mismo_tipo, es_cero, porcentaje, a_float.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/form_validation.py` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `form_validation`
- **Puntos de decisión (Caja Blanca):** 7 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 7 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/cache/redis_cache.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `clave, obtener, establecer, eliminar, eliminar_patron, cache_resultado, envolver, interno`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'redis_cache' probando funciones: clave, obtener, establecer, eliminar, eliminar_patron.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/database/date_bounds.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `date_bound`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'date_bounds' probando funciones: date_bound.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/database/mysql_unit_of_work.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `registrar, repositorio, commit, rollback, guardar_punto, restaurar_punto`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'mysql_unit_of_work' probando funciones: registrar, repositorio, commit, rollback, guardar_punto.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/database/transaction_manager.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `atomico, en_transaccion, ejecutar_atomico`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'transaction_manager' probando funciones: atomico, en_transaccion, ejecutar_atomico.

### 📄 `src/shared/infrastructure/logging/json_logger.py` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `format, get_logger`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'json_logger' probando funciones: format, get_logger.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/messaging/celery_event_publisher.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `publicar_evento_dominio, publicar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'celery_event_publisher' probando funciones: publicar_evento_dominio, publicar.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/security/encryption_service.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `cifrar, descifrar`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'encryption_service' probando funciones: cifrar, descifrar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `src/shared/infrastructure/security/password_hasher.py` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `hash, verificar, necesita_rehash`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'password_hasher' probando funciones: hash, verificar, necesita_rehash.

### 📄 `static/js/bootstrap.bundle.min.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `O, x, k, L, S, n, i, D, I, P, j, M`
- **Puntos de decisión (Caja Blanca):** 368 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Base de Datos / ORM
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'bootstrap.bundle.min' probando funciones: O, x, k, L, S.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 368 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Base de Datos / ORM) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `static/js/main.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `main`
- **Puntos de decisión (Caja Blanca):** 4 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'main' probando funciones: main.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 4 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `static/js/phone_validation.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `errorTelefono, validar, advertir, comprobarInsercion`
- **Puntos de decisión (Caja Blanca):** 16 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'phone_validation' probando funciones: errorTelefono, validar, advertir, comprobarInsercion.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 16 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `static/js/catalog/filtros.js` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `filtros`
- **Puntos de decisión (Caja Blanca):** 0 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'filtros' probando funciones: filtros.

### 📄 `static/js/identity/google_login.js` — Prioridad: **ALTA (Crítico)** (Con test parcial)
- **Funciones/Métodos detectados:** `google_login`
- **Puntos de decisión (Caja Blanca):** 6 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 6 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `static/js/offline/conflict_resolver.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `conflict_resolver`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'conflict_resolver' probando funciones: conflict_resolver.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `static/js/offline/indexed_db.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `indexed_db`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'indexed_db' probando funciones: indexed_db.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `static/js/offline/offline_queue.js` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `offline_queue`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'offline_queue' probando funciones: offline_queue.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `static/js/offline/service_worker.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `service_worker`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP, Sistema de Archivos / Storage
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'service_worker' probando funciones: service_worker.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP, Sistema de Archivos / Storage) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `static/js/offline/sync_manager.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `sync_manager`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'sync_manager' probando funciones: sync_manager.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `static/js/orders/carrito_web.js` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `carrito_web`
- **Puntos de decisión (Caja Blanca):** 1 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'carrito_web' probando funciones: carrito_web.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 1 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `static/js/pos/carrito.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `carrito`
- **Puntos de decisión (Caja Blanca):** 11 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** API Externa / HTTP
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'carrito' probando funciones: carrito.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 11 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.
  - [ ] [Sem 14 | Dobles de Test] Aislar dependencias (API Externa / HTTP) usando Mocks o Stubs para no tocar recursos reales.

### 📄 `static/js/pos/pagos.js` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `recalcularVuelto`
- **Puntos de decisión (Caja Blanca):** 2 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'pagos' probando funciones: recalcularVuelto.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 2 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `static/js/pos/scanner.js` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `scanner`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'scanner' probando funciones: scanner.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `static/js/pos/shortcuts.js` — Prioridad: **ALTA (Crítico)** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `shortcuts`
- **Puntos de decisión (Caja Blanca):** 5 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'shortcuts' probando funciones: shortcuts.
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 5 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

### 📄 `static/js/promotions/combo.js` — Prioridad: **MEDIA** (SIN ARCHIVO DE PRUEBA)
- **Funciones/Métodos detectados:** `agregar, actualizar`
- **Puntos de decisión (Caja Blanca):** 3 bifurcaciones
- **Dependencias externas a aislar (Dobles de Test):** Ninguna crítica
- **Pruebas pendientes por implementar:**
  - [ ] [Sem 04-06 | xUnit] Crear archivo de prueba unitaria para 'combo' probando funciones: agregar, actualizar.
  - [ ] [Sem 10 | Caja Negra - Equivalencia y Límites] Probar entradas válidas, datos vacíos/nulos y valores frontera (mínimo - 1, mínimo, máximo, máximo + 1).
  - [ ] [Sem 11 | Caja Blanca] Cubrir las 3 bifurcaciones (if/else/try-catch) asegurando ramas Verdadero y Falso.

---

## 5. PLANTILLA BASE DE PRUEBA UNITARIA PARA TU STACK (SEMANAS 04 - 14)

```python
# tests/test_ejemplo_componente.py (PyTest - Semanas 04 a 14)
import pytest
from unittest.mock import MagicMock

@pytest.mark.smoke
@pytest.mark.critico
def test_procesar_operacion_valida_y_mock():
    # Sem 14: Doble de Test (Stub/Mock) para aislar BD o API externa
    servicio_db_mock = MagicMock()
    servicio_db_mock.guardar.return_value = True

    # Sem 10: Particion de equivalencia valida y valor limite
    resultado = procesar_registro(monto=500, repo=servicio_db_mock)

    # Sem 04-05: Asercion clara (FIRST)
    assert resultado["estado"] == "OK"
    servicio_db_mock.guardar.assert_called_once()

@pytest.mark.regresion
def test_procesar_operacion_valor_limite_invalido():
    # Sem 10-11: Rama de excepcion / caja blanca
    with pytest.raises(ValueError):
        procesar_registro(monto=0, repo=MagicMock())
```
