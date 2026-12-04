from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.helpers import login

URL = "https://www.saucedemo.com"
TEST_CREDENTIALS = {
    "valid": {"username": "standard_user", "password": "secret_sauce"},
    "invalid": {"username": "usuario_incorrecto", "password": "password_incorrecta"},
}


def test_catalogo_contiene_titulo_correcto(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    assert inventory_page.obtener_titulo_header() == "Swag Labs"
    assert inventory_page.obtener_titulo_seccion() == "Products"


def test_catalogo_contiene_productos_visibles(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    assert inventory_page.obtener_cantidad_productos() > 0
    assert inventory_page.obtener_nombre_producto(0) == "Sauce Labs Backpack"
    assert "$29.99" in inventory_page.obtener_precio_producto(0)


def test_catalogo_contiene_elemento_menu_hamburguesa(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    assert inventory_page.filtro_visible()


def test_catalogo_contiene_elemento_filtro(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    assert inventory_page.filtro_visible()


def test_catalogo_contiene_elemento_carrito(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    assert inventory_page.carrito_visible()
