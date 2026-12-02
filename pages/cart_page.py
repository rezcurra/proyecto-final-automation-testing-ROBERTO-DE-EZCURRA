from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    """Page Object para la página del carrito de compras de SauceDemo."""

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_cart_items(self) -> list[dict[str, str]]:
        if not self.is_visible(self.CART_ITEMS, timeout=2):
            self.logger.info("No hay ítems en el carrito")
            return []

        items = self.find_all(self.CART_ITEMS)
        parsed = []
        for item in items:
            parsed.append(
                {
                    "name": item.find_element(*self.ITEM_NAME).text,
                    "price": item.find_element(*self.ITEM_PRICE).text,
                }
            )
        self.logger.info("Ítems actuales en carrito: %s", parsed)
        return parsed

    def remove_product_by_id(self, remove_button_id: str) -> None:
        self.click((By.ID, remove_button_id))

    def is_cart_empty(self) -> bool:
        items_present = self.is_visible(self.CART_ITEMS, timeout=2)
        badge_present = self.is_visible(self.CART_BADGE, timeout=1)
        empty = not items_present and not badge_present
        self.logger.info("Estado carrito vacío: %s", empty)
        return empty

    def proceed_to_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)
        self.wait_for_url_contains("/checkout-step-one.html")
