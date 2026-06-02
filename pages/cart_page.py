from selenium.webdriver.common.by import By
from .base_page import BasePage

class CartPage(BasePage):
    EMPTY_CART_MESSAGE = (By.XPATH, "//*[contains(text(), 'Your cart is empty')]")

    def get_empty_cart_message(self):
        return self.get_text(self.EMPTY_CART_MESSAGE)