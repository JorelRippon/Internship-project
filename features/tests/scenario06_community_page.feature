Feature: Community Page Access

  Scenario: User can open the community page
    Given user is on the Reelly sign-in page
    When user logs in with valid credentials
    And user clicks on the "Settings" option
    And user clicks on the "Community" option
    Then the Community page should be displayed
    And the "Contact support" button should be visible and clickable