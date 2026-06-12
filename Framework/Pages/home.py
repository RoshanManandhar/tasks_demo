from selenium.webdriver.common.by import By
import time

class HomePage:

    def __init__(self, driver):
        self.driver = driver

        self.products_title = (By.CLASS_NAME, "title")
        self.menu_button = (By.ID, "react-burger-menu-btn")
        self.cart_button = (By.CLASS_NAME, "shopping_cart_link")

    def get_products_text(self):
        return self.driver.find_element(*self.products_title).text

    def click_menu(self):
        self.driver.find_element(*self.menu_button).click()
        time.sleep(1)

    def click_cart(self):
        self.driver.find_element(*self.cart_button).click()
        time.sleep(1)