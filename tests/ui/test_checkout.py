import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_checkout_data

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_complete_checkout_flow(driver):
    """Flujo E2E completo de compra desde el login hasta la confirmación de la orden."""
    checkout_data = load_checkout_data()
    credentials = checkout_data["credentials"]
    product = checkout_data["product"]
    buyer = checkout_data["buyer"]

    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login(credentials["username"], credentials["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()
    inventory_page.add_product_to_cart_by_id(product["add_to_cart_id"])
    assert inventory_page.get_cart_badge_count() == "1"
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    items = cart_page.get_cart_items()
    assert len(items) == 1
    assert items[0]["name"] == product["name"]
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_information(
        buyer["first_name"],
        buyer["last_name"],
        buyer["postal_code"],
    )
    checkout_page.continue_to_overview()

    assert checkout_page.is_summary_visible()
    assert checkout_page.get_summary_item_name() == product["name"]
    assert product["price"] in checkout_page.get_summary_subtotal()

    checkout_page.finish_order()
    assert checkout_page.get_confirmation_message() == checkout_data["expected_confirmation"]
