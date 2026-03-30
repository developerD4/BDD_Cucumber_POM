import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config.config import BASE_URL, LOGIN_USERNAME, LOGIN_PASSWORD


@pytest.fixture
def dashboard_page(page):
    """Log in and return a DashboardPage instance."""
    lp = LoginPage(page)
    lp.navigate(BASE_URL)
    lp.login(LOGIN_USERNAME, LOGIN_PASSWORD)
    return DashboardPage(page)
