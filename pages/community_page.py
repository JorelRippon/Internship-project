from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import time


class CommunityPage(BasePage):
    CONTACT_SUPPORT_BUTTON = (By.XPATH,
                              "//a[contains(@class, 'support-fixed-button')] | "
                              "//a[contains(@href, 'api.whatsapp.com')]"
                              )

    def is_contact_support_visible(self):
        try:
            print("🔍 Checking for Contact Support button...")
            element = self.wait.until(EC.presence_of_element_located(self.CONTACT_SUPPORT_BUTTON))
            print("✅ Contact Support button found in DOM")
            return True
        except Exception as e:
            print(f"❌ Could not find Contact Support button: {e}")
            return False

    def click_contact_support(self):
        print("🔍 Attempting to click Contact Support button...")
        try:

            element = self.wait.until(EC.element_to_be_clickable(self.CONTACT_SUPPORT_BUTTON))


            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(1)


            element.click()
            print("✅ Successfully clicked Contact Support button")
            time.sleep(2)

        except Exception as e:
            print(f"⚠️ Normal click failed, trying JavaScript click: {e}")
            try:
                element = self.driver.find_element(*self.CONTACT_SUPPORT_BUTTON)
                self.driver.execute_script("arguments[0].click();", element)
                print("✅ Successfully clicked using JavaScript")
                time.sleep(2)
            except Exception as js_e:
                print(f"❌ JavaScript click also failed: {js_e}")
                raise