from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_login_csv, read_products_json

VALID_USER = read_login_csv("valid_login")[0]
PRODUCTS = read_products_json()


def test_catalogo_contiene_titulo_correcto(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    try:
        logger.info("Iniciando test_catalogo_contiene_titulo_correcto")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])

        assert inventory_page.obtener_titulo_header() == "Swag Labs"
        assert inventory_page.obtener_titulo_seccion() == "Products"
        logger.info("Títulos del catálogo validados correctamente")
    except Exception:
        logger.exception("Error durante test_catalogo_contiene_titulo_correcto")
        raise


def test_catalogo_contiene_productos_visibles(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    try:
        logger.info("Iniciando test_catalogo_contiene_productos_visibles")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])

        assert inventory_page.obtener_cantidad_productos() > 0
        for indice, producto in enumerate(PRODUCTS):
            assert inventory_page.obtener_nombre_producto(indice) == producto["nombre"]
            assert producto["precio"] in inventory_page.obtener_precio_producto(indice)
        logger.info("Productos visibles y precios del catálogo validados correctamente")
    except Exception:
        logger.exception("Error durante test_catalogo_contiene_productos_visibles")
        raise


def test_catalogo_contiene_elemento_menu_hamburguesa(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    try:
        logger.info("Iniciando test_catalogo_contiene_elemento_menu_hamburguesa")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])

        assert inventory_page.menu_hamburguesa_visible()
        logger.info("Menú hamburguesa validado correctamente")
    except Exception:
        logger.exception("Error durante test_catalogo_contiene_elemento_menu_hamburguesa")
        raise


def test_catalogo_contiene_elemento_filtro(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    try:
        logger.info("Iniciando test_catalogo_contiene_elemento_filtro")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])

        assert inventory_page.filtro_visible()
        logger.info("Filtro de productos validado correctamente")
    except Exception:
        logger.exception("Error durante test_catalogo_contiene_elemento_filtro")
        raise


def test_catalogo_contiene_elemento_carrito(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    try:
        logger.info("Iniciando test_catalogo_contiene_elemento_carrito")
        login_page.abrir()
        login_page.login(VALID_USER["username"], VALID_USER["password"])

        assert inventory_page.carrito_visible()
        logger.info("Ícono de carrito validado correctamente")
    except Exception:
        logger.exception("Error durante test_catalogo_contiene_elemento_carrito")
        raise
