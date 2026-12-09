import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_login_csv, read_products_json

VALID_USER = read_login_csv("valid_login")[0]
PRODUCTS = read_products_json()
FIRST_PRODUCT = PRODUCTS[0]


def test_carrito_agrega_primer_producto_al_hacer_click(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    nombre_producto = FIRST_PRODUCT["nombre"]

    try:
        logger.info("Iniciando test_carrito_agrega_primer_producto_al_hacer_click")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        logger.info("Agregando producto al carrito: %s", nombre_producto)
        inventory_page.agregar_producto_por_nombre(nombre_producto)

        assert inventory_page.boton_producto_visible(nombre_producto)
        assert inventory_page.obtener_texto_boton_producto(nombre_producto) == "Remove"
        logger.info("Cambio de botón a Remove validado correctamente")
    except Exception:
        logger.exception("Error durante test_carrito_agrega_primer_producto_al_hacer_click")
        raise


def test_carrito_incrementa_contador_al_agregar_producto(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    try:
        logger.info("Iniciando test_carrito_incrementa_contador_al_agregar_producto")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        inventory_page.agregar_producto_por_nombre(FIRST_PRODUCT["nombre"])

        assert inventory_page.obtener_cantidad_carrito() == "1"
        logger.info("Contador del carrito incrementado a 1 validado correctamente")
    except Exception:
        logger.exception("Error durante test_carrito_incrementa_contador_al_agregar_producto")
        raise


def test_carrito_navega_a_pagina_de_carrito(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    try:
        logger.info("Iniciando test_carrito_navega_a_pagina_de_carrito")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        inventory_page.ir_al_carrito()
        cart_page.esperar_carga()

        assert "/cart.html" in driver.current_url
        assert cart_page.obtener_titulo_seccion() == "Your Cart"
        logger.info("Navegación al carrito validada correctamente")
    except Exception:
        logger.exception("Error durante test_carrito_navega_a_pagina_de_carrito")
        raise


@pytest.mark.parametrize("producto", PRODUCTS)
def test_carrito_muestra_producto_anadido_correctamente(driver, producto):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    try:
        logger.info(
            "Iniciando test_carrito_muestra_producto_anadido_correctamente para: %s",
            producto["nombre"],
        )
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])
        inventory_page.agregar_producto_por_nombre(producto["nombre"])
        inventory_page.ir_al_carrito()

        assert cart_page.obtener_cantidad_items() == 1
        assert cart_page.obtener_cantidad_producto(0) == "1"
        assert cart_page.obtener_nombre_producto(0) == producto["nombre"]
        assert cart_page.obtener_precio_producto(0) == producto["precio"]
        logger.info("Producto en el carrito validado correctamente: %s", producto["nombre"])
    except Exception:
        logger.exception("Error durante test_carrito_muestra_producto_anadido_correctamente")
        raise
