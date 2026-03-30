import allure
from pytest_bdd import scenarios, given, then

# ── Link to the .feature file ─────────────────────────────────────────────────
scenarios("../features/dashboard.feature")


# ── GIVEN steps ───────────────────────────────────────────────────────────────

@allure.step("User is logged into the application")
@given("I am logged into the application")
def user_is_logged_in(dashboard_page):
    # dashboard_page fixture in conftest.py handles login automatically
    pass


# ── THEN steps ────────────────────────────────────────────────────────────────

@allure.step("Verify dashboard heading is visible")
@then("I should see the dashboard heading")
def verify_dashboard_heading(dashboard_page):
    heading = dashboard_page.get_heading()
    assert heading, "Dashboard heading not found after login"
    print(f"Dashboard heading: {heading}")


@allure.step("Verify Add Data button is visible")
@then("I should see the Add Data button")
def verify_add_data_button(dashboard_page):
    assert dashboard_page.is_visible(dashboard_page.add_data_btn), (
        "Add Data button not visible on dashboard"
    )
