import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_login_csv


@pytest.mark.parametrize("user_data", read_login_csv("valid_login"))
def test_login_exitoso_y_redirecciona_a_inventario(driver, user_data):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    try:
        logger.info("Iniciando test_login_exitoso_y_redirecciona_a_inventario")
        login_page.abrir()
        logger.info(
            "Ingresando credenciales válidas para usuario: %s", user_data["username"]
        )
        login_page.login(user_data["username"], user_data["password"])
        inventory_page.esperar_carga()

        assert "/inventory.html" in driver.current_url
        assert inventory_page.obtener_titulo_seccion() == "Products"
        logger.info("Login exitoso validado correctamente")
    except Exception:
        logger.exception("Error durante test_login_exitoso_y_redirecciona_a_inventario")
        raise


@pytest.mark.parametrize("user_data", read_login_csv("invalid_credentials"))
def test_login_fallido_muestra_error_de_credenciales(driver, user_data):
    login_page = LoginPage(driver)

    try:
        logger.info("Iniciando test_login_fallido_muestra_error_de_credenciales")
        login_page.abrir()
        logger.info(
            "Intentando login con credenciales inválidas: %s", user_data["username"]
        )
        login_page.login(user_data["username"], user_data["password"])

        assert user_data["expected_error"] in login_page.obtener_mensaje_error()
        logger.info("Mensaje de error de credenciales inválidas validado")
    except Exception:
        logger.exception(
            "Error durante test_login_fallido_muestra_error_de_credenciales"
        )
        raise


@pytest.mark.parametrize("user_data", read_login_csv("empty_password"))
def test_login_fallido_input_password_vacio(driver, user_data):
    login_page = LoginPage(driver)

    try:
        logger.info("Iniciando test_login_fallido_input_password_vacio")
        login_page.abrir()
        logger.info(
            "Intentando login con password vacío para usuario: %s",
            user_data["username"],
        )
        login_page.login(user_data["username"], user_data["password"])

        assert user_data["expected_error"] in login_page.obtener_mensaje_error()
        logger.info("Mensaje de password requerido validado")
    except Exception:
        logger.exception("Error durante test_login_fallido_input_password_vacio")
        raise
