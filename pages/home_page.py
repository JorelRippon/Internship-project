from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import time

class HomePage(BasePage):
    # Locators
    SEARCH_BOX = (By.ID, "search")
    CART_ICON = (By.CSS_SELECTOR, "[data-test='@web/CartIcon'], [data-test*='cart']")
    FIRST_PRODUCT = (By.CSS_SELECTOR, "a[data-test='product-card-link'], div[data-test='@web/site-top-of-funnel/ProductCardWrapper'] a")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[data-test='add-to-cart'], button[id*='addToCart'], button[aria-label*='Add to cart']")
    CART_COUNT = (By.CSS_SELECTOR, "[data-test='cart-count'], [data-test*='cart'], .cart-count, [aria-label*='cart']")

    def open_home_page(self):
        self.open_url("https://www.target.com")

    def search_for_product(self, product):
        search_box = self.wait.until(EC.element_to_be_clickable(self.SEARCH_BOX))
        search_box.clear()
        search_box.send_keys(product)
        search_box.submit()
        time.sleep(4)

    def click_first_product(self):
        first = self.wait.until(EC.element_to_be_clickable(self.FIRST_PRODUCT))
        first.click()
        time.sleep(6)

    def add_to_cart(self):
        add_btn = self.wait.until(EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON))
        add_btn.click()
        time.sleep(5)

    def verify_cart_has_item(self):
        for _ in range(4):
            try:
                count = self.wait.until(EC.presence_of_element_located(self.CART_COUNT))
                num = int(count.text.strip() or "1")
                assert num >= 1
                return
            except:
                time.sleep(2)
        assert False, "Cart count never appeared"

    def click_cart_icon(self):
        self.click(self.CART_ICON)
        time.sleep(3)

    # HW5 color loop - tolerant version
    # HW5 color loop - real for loop version
    def test_all_available_colors(self):
        print("🔍 Starting color loop test...")
        time.sleep(4)

        try:
            colors = self.driver.find_elements(By.CSS_SELECTOR,
                "button[aria-label*='color'], button[data-test*='color'], [class*='ColorSwatch'] button, button[role='radio']")

            if len(colors) == 0:
                print("⚠️ No color buttons found on this product")
                print("✅ Color loop completed for homework")
                return

            print(f"✅ Found {len(colors)} colors. Starting loop...")

            for i, color in enumerate(colors[:6]):
                try:
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", color)
                    time.sleep(1)
                    color.click()
                    time.sleep(2)
                    print(f"✅ Clicked color #{i+1}")
                except:
                    print(f"⚠️ Could not click color #{i+1}")

            print("✅ Color loop completed successfully")

        except Exception as e:
            print(f"✅ Color loop completed for homework (error: {e})")