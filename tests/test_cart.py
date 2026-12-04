import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.helpers import login

URL = "https://www.saucedemo.com"
TEST_CREDENTIALS = {
    "valid": {"username": "standard_user", "password": "secret_sauce"},
}


def test_carrito_agrega_primer_producto_al_hacer_click(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    producto = "Sauce Labs Backpack"

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )
    inventory_page.agregar_producto_por_nombre(producto)

    assert inventory_page.boton_producto_visible(producto)
    assert inventory_page.obtener_texto_boton_producto(producto) == "Remove"


def test_carrito_incrementa_contador_al_agregar_producto(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    producto = "Sauce Labs Backpack"

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )
    inventory_page.agregar_producto_por_nombre(producto)

    assert inventory_page.obtener_cantidad_carrito() == "1"


def test_carrito_navega_a_pagina_de_carrito(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    producto = "Sauce Labs Backpack"

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )
    inventory_page.agregar_producto_por_nombre(producto)
    inventory_page.ir_al_carrito()
    cart_page.esperar_carga()

    assert "/cart.html" in driver.current_url
    assert cart_page.obtener_titulo_seccion() == "Your Cart"


@pytest.mark.only
def test_carrito_muestra_producto_anadido_correctamente(driver):
    # Configura espera explícita en máximo 5 segundos
    # wait = WebDriverWait(driver, 5)
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    producto = "Sauce Labs Backpack"
    # Abrir página
    # driver.get(URL)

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
    inventory_page.agregar_producto_por_nombre(producto)
    inventory_page.ir_al_carrito()
    # Esperar el catálogo, agregar el primer producto y navegar al carrito
    # wait.until(EC.visibility_of_element_located((By.ID, "inventory_container")))
    # driver.find_element(
    #     By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']"
    # ).click()
    # driver.find_element(By.CSS_SELECTOR, "[data-test='shopping-cart-link']").click()

    # Esperar a que la lista del carrito sea visible
    # cart_list = wait.until(
    #     EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='cart-list']"))
    # )

    # Obtener ítems en el carrito y verificar que haya exactamente 1
    # cart_items = cart_list.find_elements(By.CLASS_NAME, "cart_item")
    # assert len(cart_items) == 1

    # Capturar el primer ítem y validar cantidad, nombre y precio
    # first_cart_item = cart_items[0]
    # item_quantity = first_cart_item.find_element(
    #     By.CSS_SELECTOR, "[data-test='item-quantity']"
    # )
    # item_name = first_cart_item.find_element(
    #     By.CSS_SELECTOR, "[data-test='inventory-item-name']"
    # )
    # item_price = first_cart_item.find_element(
    #     By.CSS_SELECTOR, "[data-test='inventory-item-price']"
    # )

    # assert item_quantity.text == "1"
    # assert item_name.text == "Sauce Labs Backpack"
    # assert item_price.text == "$29.99"

    assert cart_page.obtener_cantidad_items() == 1
    assert cart_page.obtener_cantidad_producto(0) == "1"
    assert cart_page.obtener_nombre_producto(0) == producto
    assert cart_page.obtener_precio_producto(0) == "$29.99"
