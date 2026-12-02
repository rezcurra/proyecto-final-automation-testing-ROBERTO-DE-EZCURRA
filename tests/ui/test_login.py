import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_login_data

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def _build_login_params():
    rows = load_login_data()
    params = []
    for row in rows:
        marks = [pytest.mark.smoke] if row["expected_result"] == "success" else [pytest.mark.negative]
        case_id = f"{row['username'] or 'empty_user'}_{row['expected_result']}"
        params.append(
            pytest.param(
                row["username"],
                row["password"],
                row["expected_result"],
                row["expected_error"],
                marks=marks,
                id=case_id,
            )
        )
    return params


@pytest.mark.parametrize(
    "username,password,expected_result,expected_error",
    _build_login_params(),
)
def test_login_parametrized(driver, username, password, expected_result, expected_error):
    """Valida escenarios positivos y negativos de inicio de sesión desde CSV externo."""
    login_page = LoginPage(driver)
    login_page.open_login()
    login_page.login(username, password)

    if expected_result == "success":
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_loaded()
        assert "/inventory.html" in inventory_page.get_url()
        assert inventory_page.get_logo_text() == "Swag Labs"
        assert inventory_page.get_section_title() == "Products"
    else:
        error_text = login_page.get_error_message()
        assert expected_error in error_text
