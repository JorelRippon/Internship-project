from selenium import webdriver
from app.application import Application


def browser_init(context):
    """Firefox version for Task 3"""
    context.driver = webdriver.Firefox()      # ← Using Firefox
    context.driver.maximize_window()
    context.app = Application(context.driver)
    print("✅ Firefox started successfully")


def before_scenario(context, scenario):
    print('\nStarted scenario: ', scenario.name)
    browser_init(context)


def after_scenario(context, scenario):
    if hasattr(context, 'driver') and context.driver is not None:
        try:
            context.driver.quit()
            print("✅ Browser closed")
        except:
            pass