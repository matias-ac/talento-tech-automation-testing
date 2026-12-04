from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    URL = "https://www.saucedemo.com"

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def abrir(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))

    def ingresar_usuario(self, username):
        campo_usuario = self.driver.find_element(*self.USERNAME_INPUT)
        campo_usuario.clear()
        campo_usuario.send_keys(username)

    def ingresar_password(self, password):
        campo_password = self.driver.find_element(*self.PASSWORD_INPUT)
        campo_password.clear()
        campo_password.send_keys(password)

    def hacer_click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login(self, username, password):
        self.ingresar_usuario(username)
        self.ingresar_password(password)
        self.hacer_click_login()

    def obtener_mensaje_error(self):
        error_container = self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return error_container.text
