from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

from Pages.login import loginPage


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

#parameterize decorator
@pytest.mark.parametrize("username, password", [
    ("standard_user", "secret_sauce"),
    ("problem_user", "secret"),
    ("standard", "password"),
    ("user1", "pass"),
    ("locked_out_user", "secret_sauce")
])


def test_login(driver, username, password):
    pass

   
    



# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import pytest

# from Pages.login import loginPage


# @pytest.fixture()
# def driver():
#     driver = webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()

    


# def test_login(driver):
#     login = loginPage(driver)

#     login.open_url("https://www.saucedemo.com/")
#     login.enter_username("standard_user")
#     login.enter_password("secret_sauce")
#     login.click_login()
#     assert "inventory" in driver.current_url, "Login failed!"