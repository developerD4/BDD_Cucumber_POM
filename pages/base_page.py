import allure
from playwright.sync_api import Page, expect


class BasePage:
    """
    All page classes inherit from here.
    Add a method once — all 15 module pages get it automatically.
    """

    def __init__(self, page: Page):
        self.page = page

    @allure.step("Navigate to {url}")
    def navigate(self, url: str):
        print(f"Navigating to: {url}")
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")

    def wait_for_element(self, locator, timeout=10000):
        """Wait for a locator to be visible and return it."""
        locator.wait_for(state="visible", timeout=timeout)
        return locator

    def is_visible(self, locator, timeout=3000) -> bool:
        """Return True if element is visible within timeout, else False."""
        try:
            expect(locator).to_be_visible(timeout=timeout)
            return True
        except Exception:
            return False


    @allure.step("Get toast message")
    def get_toast_message(self, timeout=3000) -> str | None:
        try:
            self.page.wait_for_selector(
                ".hot-toast-bar-base-container",
                state="attached",
                timeout=timeout
            )
            message = self.page.locator(".hot-toast-bar-base-container").inner_text()
            return message.strip() if message else None
        except Exception as e:
            print(f"Toast not found: {e}")
            return None