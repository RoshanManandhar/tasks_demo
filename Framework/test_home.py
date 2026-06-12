from selenium import webdriver
import pytest

from Pages.login import loginPage
from Pages.home import HomePage


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_login(driver):
    login = loginPage(driver)
    home = HomePage(driver)

    login.open_url("https://www.saucedemo.com/")
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    # Assertion
    assert home.get_products_text() == "Products"