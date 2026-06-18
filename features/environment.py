from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from app.application import Application
import allure


def browser_init(context):
    """BrowserStack Real iPhone"""
    bs_username = "jorelrippon_dWjkHf"
    bs_access_key = "XdxuunbrDKGdeK7rWP8T"

    options = Options()
    options.set_capability('browserName', 'Chrome')
    options.set_capability('os', 'ios')
    options.set_capability('osVersion', '15')
    options.set_capability('device', 'iPhone 12')
    options.set_capability('realMobile', 'true')
    options.set_capability('name', 'Scenario 6 Test - Mobile')
    options.set_capability('build', 'Internship Task 5')

    context.driver = webdriver.Remote(
        command_executor=f'https://{bs_username}:{bs_access_key}@hub-cloud.browserstack.com/wd/hub',
        options=options
    )

    context.driver.maximize_window()
    context.app = Application(context.driver)
    print("✅ Running on BrowserStack Real iPhone 12")


def before_scenario(context, scenario):
    print('\nStarted scenario: ', scenario.name)
    allure.dynamic.feature(scenario.feature.name)
    allure.dynamic.story(scenario.name)
    browser_init(context)


def after_scenario(context, scenario):
    if hasattr(context, 'driver') and context.driver is not None:
        try:
            context.driver.quit()
            print("✅ Browser closed")
        except:
            pass