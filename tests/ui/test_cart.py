import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_add_product_to_cart(driver):
    """Agrega un producto al carrito, valida el badge y verifica los datos en /cart.html."""
    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()

    inventory_page.add_product_to_cart_by_id("add-to-cart-sauce-labs-backpack")
    assert inventory_page.get_cart_badge_count() == "1"

    inventory_page.go_to_cart()
    cart_page = CartPage(driver)
    assert "/cart.html" in cart_page.get_url()

    items = cart_page.get_cart_items()
    assert len(items) == 1
    assert items[0]["name"] == "Sauce Labs Backpack"
    assert items[0]["price"] == "$29.99"


def test_remove_product_from_cart(driver):
    """Agrega un producto, navega al carrito, lo elimina y valida que quede vacío."""
    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()

    inventory_page.add_product_to_cart_by_id("add-to-cart-sauce-labs-backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    assert len(cart_page.get_cart_items()) == 1

    cart_page.remove_product_by_id("remove-sauce-labs-backpack")
    assert cart_page.is_cart_empty()
