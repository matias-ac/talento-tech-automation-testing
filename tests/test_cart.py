import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.reader import read_login_csv, read_products_json

VALID_USER = read_login_csv("valid_login")[0]
PRODUCTS = read_products_json()
FIRST_PRODUCT = PRODUCTS[0]


def test_carrito_agrega_primer_producto_al_hacer_click(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    nombre_producto = FIRST_PRODUCT["nombre"]

    login_page.abrir()
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    inventory_page.agregar_producto_por_nombre(nombre_producto)

    assert inventory_page.boton_producto_visible(nombre_producto)
    assert inventory_page.obtener_texto_boton_producto(nombre_producto) == "Remove"


def test_carrito_incrementa_contador_al_agregar_producto(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir()
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    inventory_page.agregar_producto_por_nombre(FIRST_PRODUCT["nombre"])

    assert inventory_page.obtener_cantidad_carrito() == "1"


def test_carrito_navega_a_pagina_de_carrito(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    login_page.abrir()
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    inventory_page.ir_al_carrito()
    cart_page.esperar_carga()

    assert "/cart.html" in driver.current_url
    assert cart_page.obtener_titulo_seccion() == "Your Cart"


@pytest.mark.parametrize("producto", PRODUCTS)
def test_carrito_muestra_producto_anadido_correctamente(driver, producto):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    login_page.abrir()
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    inventory_page.agregar_producto_por_nombre(producto["nombre"])
    inventory_page.ir_al_carrito()

    assert cart_page.obtener_cantidad_items() == 1
    assert cart_page.obtener_cantidad_producto(0) == "1"
    assert cart_page.obtener_nombre_producto(0) == producto["nombre"]
    assert cart_page.obtener_precio_producto(0) == producto["precio"]
