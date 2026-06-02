from pages.home_page import HomePage
from pages.cart_page import CartPage

class Application:
    def __init__(self, driver):
        # Page Objects
        self.home_page = HomePage(driver)
        self.cart_page = CartPage(driver)
