# Proyecto Final - Framework de Automatización de Pruebas

Framework profesional y escalable de automatización de pruebas **UI (End-to-End)** y **API REST** desarrollado en **Python** aplicando el patrón **Page Object Model (POM)**, ejecución parametrizada con datos externos, logging estructurado, evidencias automáticas ante fallos e integración continua con **GitHub Actions**.

---

## 1. Propósito del proyecto

El objetivo de este proyecto es implementar una arquitectura completa de QA Automation que permita validar de manera automatizada, independiente y reproducible:
- Flujos críticos de negocio en la aplicación web de e-commerce **[SauceDemo](https://www.saucedemo.com/)** (autenticación positiva y negativa, catálogo, ordenamiento, carrito de compras y checkout completo).
- Contratos, códigos de estado y encadenamiento de respuestas sobre la API REST pública **[JSONPlaceholder](https://jsonplaceholder.typicode.com/)**.
- Generación automática de reportes HTML autocontenidos, captura de pantalla embebida ante fallos de UI y registro detallado de logs de ejecución.

---

## 2. Tecnologías utilizadas

| Tecnología | Uso principal |
| :--- | :--- |
| **Python 3.10+** | Lenguaje base del framework |
| **Pytest** | Runner de pruebas, fixtures, parametrización y markers |
| **Selenium WebDriver (Selenium Manager)** | Automatización de navegador Chrome con esperas explícitas (`WebDriverWait`) |
| **Requests** | Cliente HTTP para automatización de pruebas de API REST |
| **pytest-html** | Generación de reportes HTML autocontenidos con capturas embebidas |
| **Git & GitHub** | Control de versiones con estrategia de ramas (`feature/*` -> `main`) |
| **GitHub Actions** | Integración continua (CI) en cada `push` y `pull_request` a `main` |

---

## 3. Estructura del proyecto

```text
proyecto-final-automation-testing-ROBERTO-DE-EZCURRA/
├── .github/
│   └── workflows/
│       └── tests.yml                   # Pipeline de CI en GitHub Actions
├── data/
│   ├── login_data.csv                  # Datos parametrizados de login (positivos y negativos)
│   └── checkout_data.json              # Datos de producto y comprador para flujo E2E
├── logs/                               # Carpeta de logs de ejecución
│   ├── .gitkeep
│   └── execution.log                   # Archivo generado durante la ejecución (ignorado por Git)
├── pages/                              # Patrón Page Object Model (POM)
│   ├── __init__.py
│   ├── base_page.py                    # Clase base con esperas explícitas y logging
│   ├── login_page.py                   # Page Object de inicio de sesión
│   ├── inventory_page.py               # Page Object de catálogo y ordenamiento
│   ├── cart_page.py                    # Page Object del carrito de compras
│   └── checkout_page.py                # Page Object del proceso de checkout
├── reports/                            # Evidencias y reportes generados
│   ├── .gitkeep
│   ├── reporte.html                    # Reporte HTML autocontenido de Pytest
│   └── screenshots/                    # Capturas automáticas ante fallos de UI
│       └── .gitkeep
├── tests/                              # Suites de pruebas organizadas por capa
│   ├── __init__.py
│   ├── ui/                             # Pruebas End-to-End de interfaz web
│   │   ├── __init__.py
│   │   ├── test_login.py               # Login parametrizado desde CSV
│   │   ├── test_inventory.py           # Validación de catálogo y ordenamiento
│   │   ├── test_cart.py                # Agregar y eliminar productos del carrito
│   │   └── test_checkout.py            # Flujo completo de compra desde JSON
│   └── api/                            # Pruebas automatizadas de API REST
│       ├── __init__.py
│       └── test_jsonplaceholder_api.py # GET, POST, DELETE, 404 negativo y encadenamiento
├── utils/                              # Utilidades transversales
│   ├── __init__.py
│   ├── data_loader.py                  # Lectura de archivos CSV y JSON
│   └── logger.py                       # Logger estándar (consola + archivo)
├── .gitignore                          # Exclusión de entornos, caché y logs locales
├── conftest.py                         # Fixtures de Pytest, opción --headless y hook de screenshots
├── pytest.ini                          # Configuración de Pytest, markers y reporte HTML
├── requirements.txt                    # Dependencias del proyecto
└── README.md                           # Documentación técnica del framework
```

---

## 4. Instalación paso a paso

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/rezcurra/proyecto-final-automation-testing-ROBERTO-DE-EZCURRA.git
   cd proyecto-final-automation-testing-ROBERTO-DE-EZCURRA
   ```

2. **Crear el entorno virtual:**
   ```bash
   python3 -m venv .venv
   ```

3. **Activar el entorno virtual:**
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```
   - **Windows (PowerShell):**
     ```powershell
     .venv\Scripts\Activate.ps1
     ```

4. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

> **Nota sobre ChromeDriver:** El proyecto utiliza **Selenium Manager** (integrado en Selenium 4+), por lo que no requiere descargar manualmente ejecutables de `chromedriver`. Solo es necesario tener Google Chrome instalado.

---

## 5. Cómo ejecutar las pruebas

Gracias a `pytest.ini`, cualquier comando genera automáticamente el reporte en `reports/reporte.html`.

- **Ejecutar toda la suite (UI + API) en modo visual (local):**
  ```bash
  pytest
  ```

- **Ejecutar toda la suite en modo headless (sin ventana gráfica, ideal para CI):**
  ```bash
  pytest --headless
  ```

- **Ejecutar únicamente las pruebas de UI:**
  ```bash
  pytest -m ui --headless
  ```
  *(También por ruta: `pytest tests/ui --headless`)*

- **Ejecutar únicamente las pruebas de API:**
  ```bash
  pytest -m api
  ```
  *(También por ruta: `pytest tests/api`)*

- **Ejecutar pruebas por categoría (`smoke`, `regression`, `negative`):**
  ```bash
  pytest -m smoke --headless
  pytest -m negative --headless
  ```

---

## 6. Reportes, capturas de pantalla y logs

### Reporte HTML (`reports/reporte.html`)
Al finalizar cada ejecución se genera un reporte HTML autocontenido (`--self-contained-html`), lo que permite abrirlo directamente en cualquier navegador sin archivos externos. Muestra:
- Resumen total de pruebas ejecutadas (`Passed`, `Failed`, `Skipped`) y duración.
- Metadatos del entorno (versión de Python, sistema operativo y plugins).
- Detalle de salida y capturas embebidas en caso de error.

### Capturas de pantalla automáticas (`reports/screenshots/`)
El hook `pytest_runtest_makereport` definido en `conftest.py` detecta automáticamente cualquier fallo en tests de UI (`setup` o `call`):
1. Guarda una imagen PNG con marca de tiempo bajo el formato `{nombre_test}_{YYYYMMDD_HHMMSS}.png`.
2. Embebe la captura directamente dentro de la fila del test fallido en `reports/reporte.html`.
3. Registra la ruta exacta de la captura en el log de ejecución.

### Logs de ejecución (`logs/execution.log`)
Configurado mediante `utils/logger.py` con el módulo estándar `logging` de Python. Registra simultáneamente en consola y en archivo cada paso de navegación POM, interacción con elementos y peticiones/respuestas de API con el formato:
```text
[YYYY-MM-DD HH:MM:SS] [LEVEL] [module] message
```
