import base64
from datetime import datetime
from pathlib import Path

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

SCREENSHOTS_DIR = Path(__file__).resolve().parent / "reports" / "screenshots"


@pytest.fixture
def driver():
    # Configura opciones del navegador para evitar el popup de contraseñas
    options = Options()
    options.add_argument("--incognito")
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Iniciar el navegador
    driver = webdriver.Chrome(options=options)

    # Pasa el driver a cada test
    yield driver

    # Cierra el driver después de la ejecución de cada test
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_test = (
                item.name.replace("/", "_").replace(":", "_").replace(" ", "_")
            )
            archivo = SCREENSHOTS_DIR / f"{nombre_test}_{timestamp}.png"

            driver.save_screenshot(str(archivo))

            imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
            report.extras = getattr(report, "extras", []) + [
                extras.png(imagen, "Screenshot")
            ]
