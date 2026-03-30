import pytest
from pages.login_page import LoginPage
from config.config import BASE_URL


@pytest.fixture
def login_page(page):
    """Navigate to the login URL and return a LoginPage instance."""
    lp = LoginPage(page)
    lp.navigate(BASE_URL)
    return lp
