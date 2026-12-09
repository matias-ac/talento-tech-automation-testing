import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.reader import read_login_csv

# TEST_CREDENTIALS = {
#     "valid": {"username": "standard_user", "password": "secret_sauce"},
#     "invalid": {"username": "usuario_incorrecto", "password": "password_incorrecta"},
# }


@pytest.mark.parametrize("user_data", read_login_csv("valid_login"))
def test_login_exitoso_y_redirecciona_a_inventario(driver, user_data):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir()
    login_page.login(user_data["username"], user_data["password"])
    inventory_page.esperar_carga()

    assert "/inventory.html" in driver.current_url
    assert inventory_page.obtener_titulo_seccion() == "Products"


@pytest.mark.parametrize("user_data", read_login_csv("invalid_credentials"))
def test_login_fallido_muestra_error_de_credenciales(driver, user_data):
    login_page = LoginPage(driver)
    invalid_credentials_error_message = (
        "Epic sadface: Username and password do not match any user in this service"
    )

    login_page.abrir()
    login_page.login(user_data["username"], user_data["password"])

    assert invalid_credentials_error_message in login_page.obtener_mensaje_error()


# def test_login_fallido_input_password_vacio(driver):
#     login_page = LoginPage(driver)
#     empty_password_error_message = "Epic sadface: Password is required"
#
#     login_page.abrir()
#     login_page.login(TEST_CREDENTIALS["invalid"]["username"], "")
#
#     assert empty_password_error_message in login_page.obtener_mensaje_error()
