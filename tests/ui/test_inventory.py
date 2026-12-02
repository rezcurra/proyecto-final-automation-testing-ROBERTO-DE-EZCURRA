import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_inventory_catalog_elements(driver):
    """Valida título, productos visibles, primer ítem y controles del catálogo."""
    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()
    assert inventory_page.get_title() == "Swag Labs"
    assert inventory_page.get_products_count() > 0

    first_name, first_price = inventory_page.get_first_product_info()
    assert first_name == "Sauce Labs Backpack"
    assert first_price == "$29.99"

    assert inventory_page.is_menu_visible()
    assert inventory_page.is_sort_filter_visible()


def test_inventory_sort_by_price(driver):
    """Ordena el catálogo por precio ascendente (lohi) y verifica el orden numérico."""
    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()

    inventory_page.sort_products_by("lohi")
    prices = inventory_page.get_all_product_prices()
    assert len(prices) > 1
    assert prices == sorted(prices)
