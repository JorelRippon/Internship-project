from selenium.webdriver.common.by import By
from .base_page import BasePage
import time


class SettingsPage(BasePage):
    SETTINGS_OPTION = (By.XPATH,
                       "//a[contains(text(), 'Settings') or contains(@href, 'settings')] | //div[contains(text(), 'Settings')]")


    COMMUNITY_OPTION = (By.XPATH,
                        "//div[@class='setting-text' and text()='Community'] | //div[contains(@class, 'setting-text') and contains(text(), 'Community')]")

    def click_settings(self):
        print("🔍 Clicking Settings option...")
        self.click(self.SETTINGS_OPTION)
        time.sleep(5)

    def click_community(self):
        print("🔍 Clicking Community option...")
        self.click(self.COMMUNITY_OPTION)
        time.sleep(5)