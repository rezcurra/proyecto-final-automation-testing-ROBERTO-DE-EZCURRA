from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object para la página de catálogo/inventario de SauceDemo."""

    APP_LOGO = (By.CLASS_NAME, "app_logo")
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    BURGER_MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def is_loaded(self) -> bool:
        self.wait_for_url_contains("/inventory.html")
        return self.is_visible(self.PAGE_TITLE)

    def get_logo_text(self) -> str:
        return self.get_text(self.APP_LOGO)

    def get_section_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def get_products_count(self) -> int:
        products = self.find_all(self.INVENTORY_ITEMS)
        count = len(products)
        self.logger.info("Cantidad de productos visibles en catálogo: %d", count)
        return count

    def get_first_product_info(self) -> tuple[str, str]:
        products = self.find_all(self.INVENTORY_ITEMS)
        first_product = products[0]
        name = first_product.find_element(*self.ITEM_NAME).text
        price = first_product.find_element(*self.ITEM_PRICE).text
        self.logger.info("Primer producto encontrado -> Nombre: %r, Precio: %r", name, price)
        return name, price

    def is_menu_visible(self) -> bool:
        return self.is_visible(self.BURGER_MENU_BUTTON)

    def is_sort_filter_visible(self) -> bool:
        return self.is_visible(self.SORT_DROPDOWN)

    def sort_products_by(self, option_value: str) -> None:
        self.select_by_value(self.SORT_DROPDOWN, option_value)

    def get_all_product_prices(self) -> list[float]:
        price_elements = self.find_all(self.ITEM_PRICE)
        prices = [float(el.text.replace("$", "").strip()) for el in price_elements]
        self.logger.info("Precios listados en catálogo: %s", prices)
        return prices

    def add_product_to_cart_by_id(self, button_id: str) -> None:
        self.click((By.ID, button_id))

    def get_cart_badge_count(self) -> str:
        return self.get_text(self.CART_BADGE)

    def go_to_cart(self) -> None:
        self.click(self.CART_LINK)
        self.wait_for_url_contains("/cart.html")
