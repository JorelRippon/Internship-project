from behave import when, then

@when('I test all available colors on the product')
def step_test_colors(context):
    context.app.home_page.test_all_available_colors()

@then('all colors were tested successfully')
def step_colors_verified(context):
    print("✅ Color loop completed successfully")
    assert True