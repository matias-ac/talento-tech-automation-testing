import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    # Iniciar el navegador
    driver = webdriver.Chrome()

    # Pasa el driver a cada test
    yield driver

    # Cierra el driver después de la ejecución de cada test
    driver.quit()
