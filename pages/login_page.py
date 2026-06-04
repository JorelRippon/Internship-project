from selenium.webdriver.common.by import By
from .base_page import BasePage
import time

class LoginPage(BasePage):
    EMAIL_FIELD = (By.ID, "email-2")
    PASSWORD_FIELD = (By.CSS_SELECTOR, "[data-name='Password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "a.login-button.w-button, a[wized='loginButton']")

    def login(self, email, password):
        print("🔄 Opening sign-in page...")
        self.open_url("https://soft.reelly.io/sign-in")
        time.sleep(6)

        try:
            print("🔍 Filling email...")
            email_field = self.wait.until(lambda d: d.find_element(*self.EMAIL_FIELD))
            email_field.clear()
            email_field.send_keys(email)

            print("🔍 Filling password...")
            password_field = self.wait.until(lambda d: d.find_element(*self.PASSWORD_FIELD))
            password_field.clear()
            password_field.send_keys(password)

            print("🔍 Clicking Continue button...")
            self.click(self.LOGIN_BUTTON)
            print("✅ Login attempt completed")
            time.sleep(7)

        except Exception as e:
            print(f"❌ ERROR during login: {e}")
            self.driver.save_screenshot("login_error.png")
            print("📸 Screenshot saved: login_error.png")
            raise