Feature: User Login
  As a user of the application
  I want to log into the application
  So that I can access my dashboard

  Scenario: Successful login with valid credentials
    Given I am on the login page
    When I enter valid username and password
    Then I should see the dashboard heading

  Scenario: Failed login with invalid credentials
    Given I am on the login page
    When I enter invalid username and password
    Then I should see an error message

  Scenario Outline: Login with multiple credential combinations
    Given I am on the login page
    When I enter "<username>" and "<password>"
    Then the result should be "<outcome>"

    Examples:
      | username                | password      | outcome  |
      | dharanipathy.r@winvinaya.com        | Esg@1234     | success  |
