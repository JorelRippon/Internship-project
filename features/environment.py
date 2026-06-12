from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from app.application import Application


def browser_init(context):
    """Try headless Chrome, fallback to normal if needed"""
    try:
        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

        context.driver = webdriver.Chrome(options=options)
        print("✅ Headless Chrome started successfully")

    except Exception as e:
        print(f"⚠️ Headless failed, using normal Chrome: {e}")
        context.driver = webdriver.Chrome()  # Fallback
        print("✅ Normal Chrome started")

    context.driver.maximize_window()
    context.app = Application(context.driver)


def before_scenario(context, scenario):
    print('\nStarted scenario: ', scenario.name)
    browser_init(context)


def after_scenario(context, scenario):
    """Safe cleanup - only quit if driver exists"""
    if hasattr(context, 'driver') and context.driver is not None:
        try:
            context.driver.quit()
            print("✅ Browser closed")
        except:
            pass