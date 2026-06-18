from behave import given, when, then
from app.application import Application
import time
from selenium.common.exceptions import TimeoutException

@given('user is on the Reelly sign-in page')
def step_open_signin_page(context):
    """Open sign-in page and log in"""
    context.app.login_page.login(
        email="Jorelripponfilms@gmail.com",
        password="Jesus1277337!"
    )


@when('user logs in with valid credentials')
def step_login(context):
    """Login is handled in the Given step above"""
    pass


@when('user clicks on the "Settings" option')
def step_click_settings(context):
    time.sleep(2)
    context.app.settings_page.click_settings()


@when('user clicks on the "Community" option')
def step_click_community(context):
    context.app.settings_page.click_community()


@then('the Community page should be displayed')
def step_verify_community_page(context):
    assert context.app.community_page.is_contact_support_visible(), \
        "Failed to open Community page - Contact Support button not found"


@then('the "Contact support" button should be visible and clickable')
def step_verify_contact_support(context):
    assert context.app.community_page.is_contact_support_visible(), \
        "Contact Support button is not visible on Community page"


    context.app.community_page.click_contact_support()
    print("✅ Contact Support button was clicked successfully")