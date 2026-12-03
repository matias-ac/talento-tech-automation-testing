import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    # Configura opciones del navegador para evitar el popup de contraseñas
    options = Options()
    options.add_argument("--incognito")

    # Iniciar el navegador
    driver = webdriver.Chrome(options=options)

    # Pasa el driver a cada test
    yield driver

    # Cierra el driver después de la ejecución de cada test
    driver.quit()
