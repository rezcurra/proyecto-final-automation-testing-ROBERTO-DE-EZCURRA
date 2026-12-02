from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page Object para el flujo completo de checkout (información, resumen y confirmación)."""

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")

    SUMMARY_INFO = (By.CLASS_NAME, "summary_info")
    SUMMARY_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    SUMMARY_SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    FINISH_BUTTON = (By.ID, "finish")

    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def fill_customer_information(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.logger.info("Completando datos del comprador para checkout")
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    def continue_to_overview(self) -> None:
        self.click(self.CONTINUE_BUTTON)
        self.wait_for_url_contains("/checkout-step-two.html")

    def is_summary_visible(self) -> bool:
        return self.is_visible(self.SUMMARY_INFO)

    def get_summary_item_name(self) -> str:
        return self.get_text(self.SUMMARY_ITEM_NAME)

    def get_summary_subtotal(self) -> str:
        return self.get_text(self.SUMMARY_SUBTOTAL)

    def finish_order(self) -> None:
        self.click(self.FINISH_BUTTON)
        self.wait_for_url_contains("/checkout-complete.html")

    def get_confirmation_message(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)
