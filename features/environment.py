from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from app.application import Application
import allure


def browser_init(context, mobile=False):
    if mobile:
        mobile_emulation = {
            "deviceName": "iPhone X"
        }
        options = Options()
        options.add_experimental_option("mobileEmulation", mobile_emulation)
        context.driver = webdriver.Chrome(options=options)
        print("✅ Mobile Emulation (iPhone X)")
    else:
        # Your existing BrowserStack code
        bs_username = "jorelrippon_dWjkHf"
        bs_access_key = "XdxuunbrDKGdeK7rWP8T"

        options = Options()
        options.set_capability('browserName', 'Chrome')
        options.set_capability('browserVersion', 'latest')
        options.set_capability('os', 'Windows')
        options.set_capability('osVersion', '11')
        options.set_capability('name', 'Scenario 6 Test')
        options.set_capability('build', 'Mobile Task')
        options.set_capability('os', 'ios')
        options.set_capability('osVersion', '15')
        options.set_capability('device', 'iPhone 12')
        options.set_capability('realMobile', 'true')

        context.driver = webdriver.Remote(
            command_executor=f'https://{bs_username}:{bs_access_key}@hub-cloud.browserstack.com/wd/hub',
            options=options
        )
        print("✅ BrowserStack")

    context.driver.maximize_window()
    context.app = Application(context.driver)

def before_scenario(context, scenario):
    print('\nStarted scenario: ', scenario.name)
    browser_init(context, mobile=True)



def after_scenario(context, scenario):
    if hasattr(context, 'driver') and context.driver is not None:
        try:
            context.driver.quit()
            print("✅ Browser closed on BrowserStack")
        except:
            pass