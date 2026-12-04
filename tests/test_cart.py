import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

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


def test_carrito_muestra_producto_anadido_correctamente(driver):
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

    assert cart_page.obtener_cantidad_items() == 1
    assert cart_page.obtener_cantidad_producto(0) == "1"
    assert cart_page.obtener_nombre_producto(0) == producto
    assert cart_page.obtener_precio_producto(0) == "$29.99"
