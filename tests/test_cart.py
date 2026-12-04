from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.helpers import login

URL = "https://www.saucedemo.com"
TEST_CREDENTIALS = {
    "valid": {"username": "standard_user", "password": "secret_sauce"},
}


def test_carrito_agrega_primer_producto_al_hacer_click(driver):
    # Configura espera explícita en máximo 5 segundos
    # wait = WebDriverWait(driver, 5)

    # Abrir página
    # driver.get(URL)

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    producto = "Sauce Labs Backpack"

    # login(
    #     driver,
    #     TEST_CREDENTIALS["valid"]["username"],
    #     TEST_CREDENTIALS["valid"]["password"],
    # )

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    # Esperar a que el contenedor del catálogo sea visible
    # products_container = wait.until(
    #    EC.visibility_of_element_located((By.ID, "inventory_container"))
    # )

    # Capturar el primer producto visible de la lista
    # first_product = products_container.find_elements(By.CLASS_NAME, "inventory_item")[0]

    # Obtener y hacer click en el botón "Add to cart" del primer producto
    # add_button = first_product.find_element(
    #    By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']"
    # )
    # add_button.click()

    inventory_page.agregar_producto_por_nombre(producto)

    # Verificar que el botón cambie a "Remove" con el selector correspondiente
    # remove_button = wait.until(
    #    EC.visibility_of_element_located(
    #        (By.CSS_SELECTOR, "[data-test='remove-sauce-labs-backpack']")
    #    )
    # )
    # assert remove_button.is_displayed()
    # assert remove_button.text == "Remove"
    assert inventory_page.boton_producto_visible(producto)
    assert inventory_page.obtener_texto_boton_producto(producto) == "Remove"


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
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
        )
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


def test_carrito_muestra_producto_anadido_correctamente(driver):
    # Configura espera explícita en máximo 5 segundos
    wait = WebDriverWait(driver, 5)

    # Abrir página
    driver.get(URL)

    login(
        driver,
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    # Esperar el catálogo, agregar el primer producto y navegar al carrito
    wait.until(EC.visibility_of_element_located((By.ID, "inventory_container")))
    driver.find_element(
        By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()
    driver.find_element(By.CSS_SELECTOR, "[data-test='shopping-cart-link']").click()

    # Esperar a que la lista del carrito sea visible
    cart_list = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='cart-list']"))
    )

    # Obtener ítems en el carrito y verificar que haya exactamente 1
    cart_items = cart_list.find_elements(By.CLASS_NAME, "cart_item")
    assert len(cart_items) == 1

    # Capturar el primer ítem y validar cantidad, nombre y precio
    first_cart_item = cart_items[0]
    item_quantity = first_cart_item.find_element(
        By.CSS_SELECTOR, "[data-test='item-quantity']"
    )
    item_name = first_cart_item.find_element(
        By.CSS_SELECTOR, "[data-test='inventory-item-name']"
    )
    item_price = first_cart_item.find_element(
        By.CSS_SELECTOR, "[data-test='inventory-item-price']"
    )

    assert item_quantity.text == "1"
    assert item_name.text == "Sauce Labs Backpack"
    assert item_price.text == "$29.99"
