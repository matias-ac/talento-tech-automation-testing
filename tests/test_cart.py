import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.helpers import login

URL = "https://www.saucedemo.com"
TEST_CREDENTIALS = {
    "valid": {"username": "standard_user", "password": "secret_sauce"},
}


@pytest.fixture
def driver():
    # Iniciar el navegador
    driver = webdriver.Chrome()

    # Pasa el driver a cada test
    yield driver

    # Cierra el driver después de la ejecución de cada test
    driver.quit()


def test_carrito_agrega_primer_producto_al_hacer_click(driver):
    # Configura espera explícita en máximo 5 segundos
    wait = WebDriverWait(driver, 5)

    # Abrir página
    driver.get(URL)

    login(
        driver,
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    # Esperar a que el contenedor del catálogo sea visible
    products_container = wait.until(
        EC.visibility_of_element_located((By.ID, "inventory_container"))
    )

    # Capturar el primer producto visible de la lista
    first_product = products_container.find_elements(By.CLASS_NAME, "inventory_item")[0]

    # Obtener y hacer click en el botón "Add to cart" del primer producto
    add_button = first_product.find_element(
        By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']"
    )
    add_button.click()

    # Verificar que el botón cambie a "Remove" con el selector correspondiente
    remove_button = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='remove-sauce-labs-backpack']")
        )
    )
    assert remove_button.is_displayed()
    assert remove_button.text == "Remove"


def test_carrito_incrementa_contador_al_agregar_producto(driver):
    # Configura espera explícita en máximo 5 segundos
    wait = WebDriverWait(driver, 5)

    # Abrir página
    driver.get(URL)

    login(
        driver,
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    # Esperar a que el contenedor del catálogo sea visible
    wait.until(EC.visibility_of_element_located((By.ID, "inventory_container")))

    # Hacer click en el botón "Add to cart" del primer producto
    add_button = driver.find_element(
        By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']"
    )
    add_button.click()

    # Esperar a que aparezca el badge contador del carrito y verificar que sea "1"
    cart_badge = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
        )
    )
    assert cart_badge.is_displayed()
    assert cart_badge.text == "1"


def test_carrito_navega_a_pagina_de_carrito(driver):
    # Configura espera explícita en máximo 5 segundos
    wait = WebDriverWait(driver, 5)

    # Abrir página
    driver.get(URL)

    login(
        driver,
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    # Esperar a que el contenedor del catálogo sea visible y agregar un producto
    wait.until(EC.visibility_of_element_located((By.ID, "inventory_container")))
    driver.find_element(
        By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    # Obtener y hacer click en el ícono del carrito
    cart_link = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-test='shopping-cart-link']"))
    )
    cart_link.click()

    # Esperar a que el contenedor del carrito sea visible
    wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='cart-contents-container']")
        )
    )

    # Verificar redirección a /cart.html y título "Your Cart"
    assert "/cart.html" in driver.current_url
    cart_title = driver.find_element(By.CSS_SELECTOR, "[data-test='title']")
    assert cart_title.text == "Your Cart"
