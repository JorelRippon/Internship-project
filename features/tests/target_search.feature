Feature: Target Product Search and Cart - HW5 & HW6

  Scenario Outline: Search for a product using Behave variable and add to cart
    Given I am on the Target homepage
    When I search for "<product>"
    And I click the first product
    And I add the product to the cart
    Then the cart should have at least one item

    Examples:
      | product             |
      | Lego bricks         |
      | wireless headphones |

  Scenario: Test all available colors on a product page using loop (HW5)
    Given I am on the Target homepage
    When I search for "crew socks"
    And I click the first product
    And I test all available colors on the product
    Then all colors were tested successfully

  Scenario: “Your cart is empty” message is shown for empty cart
    Given I am on the Target homepage
    When I click on the cart icon
    Then I should see "Your cart is empty" message
