from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from app.application import Application
import allure


def browser_init(context):
    """BrowserStack - Windows Chrome"""
    bs_username = "jorelrippon_dWjkHf"
    bs_access_key = "XdxuunbrDKGdeK7rWP8T"

    options = Options()
    options.set_capability('browserName', 'Chrome')
    options.set_capability('browserVersion', 'latest')
    options.set_capability('os', 'Windows')
    options.set_capability('osVersion', '11')
    options.set_capability('name', 'Scenario 6 Test')
    options.set_capability('build', 'Internship Task 4')

    context.driver = webdriver.Remote(
        command_executor=f'https://{bs_username}:{bs_access_key}@hub-cloud.browserstack.com/wd/hub',
        options=options
    )

    context.driver.maximize_window()
    context.app = Application(context.driver)
    print("✅ Test running on BrowserStack (Windows Chrome)")


def before_scenario(context, scenario):
    print('\nStarted scenario: ', scenario.name)
    allure.dynamic.feature(scenario.feature.name)
    allure.dynamic.story(scenario.name)
    browser_init(context)


def after_scenario(context, scenario):
    if hasattr(context, 'driver') and context.driver is not None:
        try:
            context.driver.quit()
            print("✅ Browser closed on BrowserStack")
        except:
            pass