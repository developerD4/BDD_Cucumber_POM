Feature: Dashboard
  As a logged-in user
  I want to see the dashboard
  So that I can manage my data

  Scenario: Dashboard loads after login
    Given I am logged into the application
    Then I should see the dashboard heading

