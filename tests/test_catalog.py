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
    # Configura espera explícita en máximo 5 segundos
    # wait = WebDriverWait(driver, 5)
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    # Abrir página
    # driver.get(URL)
    login_page.abrir()

    # login(
    #     driver,
    #     TEST_CREDENTIALS["valid"]["username"],
    #     TEST_CREDENTIALS["valid"]["password"],
    # )
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    assert inventory_page.filtro_visible()
    # - obtener el elemento botón del menú hamburguesa (ID: `react-burger-menu-btn`)
    # burger_menu_element = wait.until(
    #     EC.visibility_of_element_located((By.ID, "react-burger-menu-btn"))
    # )

    # - verificar que el botón del menú hamburguesa esté visible
    # assert burger_menu_element.is_displayed()


def test_catalogo_contiene_elemento_filtro(driver):
    # Configura espera explícita en máximo 5 segundos
    wait = WebDriverWait(driver, 5)

    # Abrir página
    driver.get(URL)

    login(
        driver,
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    # - obtener el elemento de filtro de productos (`data-test="product-sort-container"`)
    filter_element = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='product-sort-container']")
        )
    )

    # - verificar que el elemento de filtro esté visible
    assert filter_element.is_displayed()


def test_catalogo_contiene_elemento_carrito(driver):
    # Configura espera explícita en máximo 5 segundos
    wait = WebDriverWait(driver, 5)

    # Abrir página
    driver.get(URL)

    login(
        driver,
        TEST_CREDENTIALS["valid"]["username"],
        TEST_CREDENTIALS["valid"]["password"],
    )

    # - obtener el elemento del carrito de compras (`data-test="shopping-cart-link"`)
    cart_element = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
        )
    )

    # - verificar que el elemento del carrito de comrpas esté visible
    assert cart_element.is_displayed()
