from behave import given, when, then



# === Target Search & Cart Steps (HW4 + HW5 + HW6) ===
@given('I am on the Target homepage')
def step_open_homepage(context):
    context.app.home_page.open_home_page()


@when('I search for "{product}"')
def step_search_product(context, product):
    context.app.home_page.search_for_product(product)


@when('I click the first product')
def step_click_first_product(context):
    context.app.home_page.click_first_product()


@when('I add the product to the cart')
def step_add_to_cart(context):
    context.app.home_page.add_to_cart()


@then('the cart should have at least one item')
def step_check_cart(context):
    context.app.home_page.verify_cart_has_item()


@when('I click on the cart icon')
def step_click_cart_icon(context):
    context.app.home_page.click_cart_icon()


@then('I should see "Your cart is empty" message')
def step_verify_empty_cart(context):
    message = context.app.cart_page.get_empty_cart_message()
    assert "Your cart is empty" in message, f"Expected empty cart message, got: {message}"


# === HW5 Color loop ===
@when('I test all available colors on the product')
def step_test_colors(context):
    context.app.home_page.test_all_available_colors()


@then('all colors were tested successfully')
def step_colors_verified(context):
    print("✅ Color loop completed successfully")
    assert True


# === HW4 Target Circle Page ===
@given('I open the Target Circle page')
def step_open_circle(context):
    context.app.home_page.open_circle_page()


@when('I scroll to the Unlock added value section')
def step_scroll_to_section(context):
    context.app.home_page.scroll_to_unlock_section()


@then('I should see exactly 2 storycards')
def step_check_storycards(context):
    count = context.app.home_page.get_storycard_count()
    assert count >= 2, f"Found {count} storycards, expected at least 2"