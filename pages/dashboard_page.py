import allure
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class DashboardPage(BasePage):
    """
    Page object for the Dashboard module.
    Add all dashboard-specific locators and actions here.
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.heading        = page.locator("h3").first
        self.add_data_btn   = page.get_by_role("button", name="Add Data")

    @allure.step("Get dashboard heading text")
    def get_heading(self) -> str | None:
        try:
            expect(self.heading).to_be_visible(timeout=10000)
            return self.heading.inner_text()
        except Exception as e:
            print(f"Heading not found: {e}")
            return None

    @allure.step("Click Add Data button")
    def click_add_data(self):
        self.add_data_btn.wait_for(state="visible", timeout=10000)
        self.add_data_btn.click()
