from selenium.webdriver.common.by import By
import time


class ProductPage:

    def __init__(self, driver):
        self.driver = driver

        self.backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.bike_light = (By.ID, "add-to-cart-sauce-labs-bike-light")
        self.cart = (By.CLASS_NAME, "shopping_cart_link")
        self.product_title = (By.CLASS_NAME, "title")

    def get_page_title(self):
        return self.driver.find_element(*self.product_title).text

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.backpack).click()
        time.sleep(1)

    def add_bike_light_to_cart(self):
        self.driver.find_element(*self.bike_light).click()
        time.sleep(1)

    def open_cart(self):
        self.driver.find_element(*self.cart).click()
        time.sleep(1)