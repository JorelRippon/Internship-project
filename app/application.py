from pages.base_page import BasePage

from pages.login_page import LoginPage
from pages.settings_page import SettingsPage
from pages.community_page import CommunityPage

class Application:
    def __init__(self, driver):
        self.base_page = BasePage(driver)
        self.login_page = LoginPage(driver)
        self.settings_page = SettingsPage(driver)
        self.community_page = CommunityPage(driver)