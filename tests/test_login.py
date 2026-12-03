from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage

URL = "https://www.saucedemo.com"
TEST_CREDENTIALS = {
    "valid": {"username": "standard_user", "password": "secret_sauce"},
    "invalid": {"username": "usuario_incorrecto", "password": "password_incorrecta"},
}


def test_login_exitoso_y_redirecciona_a_inventario(driver):
    wait = WebDriverWait(driver, 5)
    login_page = LoginPage(driver)

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["valid"]["username"], TEST_CREDENTIALS["valid"]["password"]
    )
    wait.until(EC.visibility_of_element_located((By.ID, "inventory_container")))

    assert "/inventory.html" in driver.current_url
    assert (
        driver.find_element(By.CSS_SELECTOR, "[data-test='title']").text == "Products"
    )


def test_login_fallido_muestra_error_de_credenciales(driver):
    login_page = LoginPage(driver)
    invalid_credentials_error_message = (
        "Epic sadface: Username and password do not match any user in this service"
    )

    login_page.abrir()
    login_page.login(
        TEST_CREDENTIALS["invalid"]["username"], TEST_CREDENTIALS["invalid"]["password"]
    )

    assert invalid_credentials_error_message in login_page.obtener_mensaje_error()


def test_login_fallido_input_password_vacio(driver):
    login_page = LoginPage(driver)
    empty_password_error_message = "Epic sadface: Password is required"

    login_page.abrir()
    login_page.login(TEST_CREDENTIALS["invalid"]["username"], "")

    assert empty_password_error_message in login_page.obtener_mensaje_error()
