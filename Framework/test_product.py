from selenium import webdriver
import pytest

from Pages.login import loginPage
from Pages.product import ProductPage


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_add_product(driver):
    login = loginPage(driver)
    product = ProductPage(driver)

    login.open_url("https://www.saucedemo.com/")
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    assert product.get_page_title() == "Products"

    product.add_backpack_to_cart()
    product.open_cart()

    assert "cart.html" in driver.current_url