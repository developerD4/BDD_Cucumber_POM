import allure
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.locator("#email")
        self.password_input = page.locator("#pswrd")
        self.login_button   = page.locator("button[type='submit']")
        self.dashboard_nav  = page.locator("h3").first

    @allure.step("Enter username")
    def enter_username(self, username: str):
        self.username_input.wait_for(state="visible", timeout=10000)
        self.username_input.fill(username)

    @allure.step("Enter password")
    def enter_password(self, password: str):
        self.password_input.wait_for(state="visible", timeout=10000)
        self.password_input.fill(password)

    # login_page.py

    @allure.step("Click login button")
    def click_login(self) -> str | None:
        self.login_button.wait_for(state="visible", timeout=10000)
        self.login_button.click()

        try:
            # ── Locate by the exact class name from DevTools ──────────────────
            self.page.wait_for_selector(
                ".hot-toast-bar-base-container",
                state="attached",
                timeout=3000
            )
            message = self.page.locator(".hot-toast-bar-base-container").inner_text()
            print(f"Toast: {message}")
            return message.strip()
        except Exception:
            self.page.wait_for_load_state("load")
            return self.get_dashboard_heading()

    @allure.step("Get dashboard heading")
    def get_dashboard_heading(self) -> str | None:
        try:
            expect(self.dashboard_nav).to_be_visible(timeout=10000)
            return self.dashboard_nav.inner_text()
        except Exception as e:
            print(f"Dashboard heading not found: {e}")
            return None

    @allure.step("Login with username and password")
    def login(self, username: str, password: str) -> str | None:
        try:
            self.enter_username(username)
            self.enter_password(password)
            return self.click_login()
        except Exception as e:
            print(f"Login failed: {e}")
            return None
