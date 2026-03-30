import allure
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from config.config import LOGIN_USERNAME, LOGIN_PASSWORD
from config.config import LOGIN_USERNAME_INVALID, LOGIN_PASSWORD_INVALID

# ── Link to the .feature file ─────────────────────────────────────────────────
scenarios("../features/login.feature")


# ── GIVEN steps ───────────────────────────────────────────────────────────────

@allure.step("Open the login page")
@given("I am on the login page")
def open_login_page(login_page):
    # login_page fixture in conftest.py already navigates — nothing extra needed
    pass


# ── WHEN steps ────────────────────────────────────────────────────────────────

@allure.step("Enter valid credentials")
@when("I enter valid username and password")
def enter_valid_credentials(login_page):
    login_page.enter_username(LOGIN_USERNAME)
    login_page.enter_password(LOGIN_PASSWORD)
    login_page.click_login()


@allure.step("Enter invalid credentials")
@when("I enter invalid username and password")
def enter_invalid_credentials(login_page):
    login_page.enter_username(LOGIN_USERNAME_INVALID)
    login_page.enter_password(LOGIN_PASSWORD_INVALID)
    login_page.click_login()


@allure.step("Enter custom credentials from scenario outline")
@when(parsers.parse('I enter "{username}" and "{password}"'))
def enter_custom_credentials(login_page, username, password):
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()


# ── THEN steps ────────────────────────────────────────────────────────────────

@allure.step("Verify dashboard heading is visible")
@then("I should see the dashboard heading")
def verify_dashboard_visible(login_page):
    heading = login_page.get_dashboard_heading()
    assert heading, (
        f"Login failed — dashboard heading not found. "
        f"Current URL: {login_page.page.url}"
    )
    print(f"Dashboard heading: {heading}")


@allure.step("Verify error message is shown")
@then("I should see an error message")
def verify_error_message(login_page):
    message = login_page.get_toast_message(timeout=5000)

    assert message is not None, "Expected a toast error message but got nothing"
    assert "Invalid Credentials" in message or "invalid" in message.lower(), (
        f"Unexpected toast message: '{message}'"
    )
    print(f"Correctly got error toast: {message}")


@allure.step("Verify login outcome matches expected")
@then(parsers.parse('the result should be "{outcome}"'))
def verify_outcome(login_page, outcome):
    if outcome == "success":
        heading = login_page.get_dashboard_heading()
        assert heading, "Expected dashboard heading after successful login"
    else:
        toast = login_page.page.locator("hot-toast")
        toast.wait_for(state="visible", timeout=5000)
        message = toast.text_content()
        assert message, "Expected error toast after failed login"
        assert "success" not in message.lower()
