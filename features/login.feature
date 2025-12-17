Feature: Login Functionality
  As a user
  I want to login to the application
  So that I can access secure areas

  Background:
    Given I am on the login page

  @smoke @critical
  Scenario: Successful login with valid credentials
    When I enter username "tomsmith"
    And I enter password "SuperSecretPassword!"
    And I click on login button
    Then I should be logged in successfully
    And I should see success message "You logged into a secure area!"

  @smoke @critical
  Scenario: Login fails with invalid username
    When I enter username "invaliduser"
    And I enter password "SuperSecretPassword!"
    And I click on login button
    Then I should remain on login page
    And I should see error message "Your username is invalid!"

  @smoke @critical
  Scenario: Login fails with invalid password
    When I enter username "tomsmith"
    And I enter password "wrongpassword"
    And I click on login button
    Then I should remain on login page
    And I should see error message "Your password is invalid!"

  @regression @negative
  Scenario: Login fails with empty credentials
    When I enter username ""
    And I enter password ""
    And I click on login button
    Then I should remain on login page

  @regression
  Scenario Outline: Login with multiple invalid credentials
    When I enter username "<username>"
    And I enter password "<password>"
    And I click on login button
    Then I should remain on login page
    And I should see error message "<error_message>"

    Examples:
      | username    | password              | error_message              |
      | wronguser   | SuperSecretPassword!  | Your username is invalid!  |
      | tomsmith    | wrongpass             | Your password is invalid!  |
      | invaliduser | invalidpass           | Your username is invalid!  |