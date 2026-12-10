from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.logger import logger

SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "reports" / "screenshots"


def before_scenario(context, scenario):
    logger.info("Iniciando escenario BDD: %s", scenario.name)
    options = Options()
    options.add_argument("--incognito")
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    context.driver = webdriver.Chrome(options=options)


def after_step(context, step):
    if step.status == "failed" and hasattr(context, "driver"):
        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_step = (
            step.name.replace("/", "_")
            .replace(":", "_")
            .replace(" ", "_")
            .replace('"', "")
        )
        archivo = SCREENSHOTS_DIR / f"behave_{nombre_step}_{timestamp}.png"
        context.driver.save_screenshot(str(archivo))
        logger.error("Paso fallido '%s'. Captura guardada en: %s", step.name, archivo)


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()
    logger.info("Escenario finalizado: %s (estado=%s)", scenario.name, scenario.status)
