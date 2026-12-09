from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    APP_LOGO = (By.CLASS_NAME, "app_logo")
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ITEM_BUTTON = (By.TAG_NAME, "button")
    BURGER_MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    FILTER_SELECT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def esperar_carga(self):
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))

    def obtener_titulo_header(self):
        return self.wait.until(EC.visibility_of_element_located(self.APP_LOGO)).text

    def obtener_titulo_seccion(self):
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE)).text

    def _obtener_productos(self):
        self.esperar_carga()
        return self.driver.find_elements(*self.INVENTORY_ITEMS)

    def _obtener_producto_por_indice(self, indice=0):
        return self._obtener_productos()[indice]

    def _obtener_producto_por_nombre(self, nombre_producto):
        for producto in self._obtener_productos():
            if producto.find_element(*self.ITEM_NAME).text == nombre_producto:
                return producto
        raise ValueError(f"Producto no encontrado: {nombre_producto}")

    def obtener_cantidad_productos(self):
        return len(self._obtener_productos())

    def obtener_nombre_producto(self, indice=0):
        producto = self._obtener_producto_por_indice(indice)
        return producto.find_element(*self.ITEM_NAME).text

    def obtener_precio_producto(self, indice=0):
        producto = self._obtener_producto_por_indice(indice)
        return producto.find_element(*self.ITEM_PRICE).text

    def agregar_producto_por_nombre(self, nombre_producto):
        producto = self._obtener_producto_por_nombre(nombre_producto)
        producto.find_element(*self.ITEM_BUTTON).click()

    def boton_producto_visible(self, nombre_producto):
        producto = self._obtener_producto_por_nombre(nombre_producto)
        return producto.find_element(*self.ITEM_BUTTON).is_displayed()

    def obtener_texto_boton_producto(self, nombre_producto):
        producto = self._obtener_producto_por_nombre(nombre_producto)
        return producto.find_element(*self.ITEM_BUTTON).text

    def menu_hamburguesa_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.BURGER_MENU_BUTTON)
        ).is_displayed()

    def filtro_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.FILTER_SELECT)
        ).is_displayed()

    def carrito_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_LINK)
        ).is_displayed()

    def obtener_cantidad_carrito(self):
        return self.wait.until(EC.visibility_of_element_located(self.CART_BADGE)).text

    def ir_al_carrito(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
