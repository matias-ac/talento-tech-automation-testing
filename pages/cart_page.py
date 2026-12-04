from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    CART_CONTENTS = (By.CSS_SELECTOR, "[data-test='cart-contents-container']")
    CART_LIST = (By.CSS_SELECTOR, "[data-test='cart-list']")
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_QUANTITY = (By.CSS_SELECTOR, "[data-test='item-quantity']")
    ITEM_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def esperar_carga(self):
        self.wait.until(EC.visibility_of_element_located(self.CART_CONTENTS))

    def obtener_titulo_seccion(self):
        self.esperar_carga()
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE)).text

    def _obtener_items(self):
        self.wait.until(EC.visibility_of_element_located(self.CART_LIST))
        return self.driver.find_elements(*self.CART_ITEMS)

    def _obtener_item_por_indice(self, indice=0):
        return self._obtener_items()[indice]

    def obtener_cantidad_items(self):
        return len(self._obtener_items())

    def obtener_cantidad_producto(self, indice=0):
        item = self._obtener_item_por_indice(indice)
        return item.find_element(*self.ITEM_QUANTITY).text

    def obtener_nombre_producto(self, indice=0):
        item = self._obtener_item_por_indice(indice)
        return item.find_element(*self.ITEM_NAME).text

    def obtener_precio_producto(self, indice=0):
        item = self._obtener_item_por_indice(indice)
        return item.find_element(*self.ITEM_PRICE).text
