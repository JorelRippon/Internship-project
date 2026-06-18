from selenium.webdriver.common.by import By
from .base_page import BasePage
import time


class SettingsPage(BasePage):
    SETTINGS_OPTION = (By.XPATH, "//div[contains(@class, 'menu-text') or contains(@class, 'setting-text')]")
    COMMUNITY_OPTION = (By.XPATH, "//div[contains(@class, 'setting-text') and contains(text(), 'Community')]")

    def click_settings(self):
        self.click(self.SETTINGS_OPTION)

    def click_community(self):
        self.click(self.COMMUNITY_OPTION)