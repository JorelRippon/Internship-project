Feature: HW5 - Product Color Loop Test

  Scenario: Test all available colors on a product page using loop
    Given I am on the Target homepage
    When I search for "crew socks"
    And I click the first product
    And I test all available colors on the product
    Then all colors were tested successfully