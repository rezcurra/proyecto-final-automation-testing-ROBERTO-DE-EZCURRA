import os
import re
from datetime import datetime
from pathlib import Path

import pytest
from pytest_html import extras
from selenium import webdriver

from utils.logger import get_logger

logger = get_logger("conftest")

PROJECT_ROOT = Path(__file__).resolve().parent
SCREENSHOTS_DIR = PROJECT_ROOT / "reports" / "screenshots"


def pytest_addoption(parser: pytest.Parser) -> None:
    """Agrega la opción CLI --headless para ejecutar Chrome sin interfaz gráfica."""
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Ejecuta el navegador Chrome en modo headless.",
    )


@pytest.fixture(scope="function")
def driver(request: pytest.FixtureRequest):
    """
    Fixture que inicializa Chrome mediante Selenium Manager con scope function
    para garantizar el aislamiento e independencia entre pruebas.
    """
    is_ci = os.getenv("CI", "").strip().lower() == "true"
    headless = request.config.getoption("--headless") or is_ci

    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    logger.info("Inicializando navegador Chrome (headless=%s) para %s", headless, request.node.name)
    web_driver = webdriver.Chrome(options=options)
    yield web_driver
    logger.info("Cerrando navegador Chrome para %s", request.node.name)
    web_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """
    Captura automáticamente una pantalla en PNG cuando falla un test de UI
    y la adjunta embebida en el reporte HTML de pytest-html.
    """
    outcome = yield
    report = outcome.get_result()

    if report.when in ("call", "setup") and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver is not None:
            SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_name = re.sub(r"[^a-zA-Z0-9_.-]", "_", item.name)
            screenshot_path = SCREENSHOTS_DIR / f"{safe_name}_{timestamp}.png"

            try:
                web_driver.save_screenshot(str(screenshot_path))
                screenshot_b64 = web_driver.get_screenshot_as_base64()
                logger.error(
                    "Fallo detectado en '%s' (%s). Captura guardada en: %s",
                    item.name,
                    report.when,
                    screenshot_path,
                )

                report_extras = getattr(report, "extras", [])
                report_extras.append(extras.image(screenshot_b64, name=f"Screenshot: {item.name}"))
                report.extras = report_extras
            except Exception as exc:
                logger.error("No se pudo capturar pantalla para '%s': %s", item.name, exc)
