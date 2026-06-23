from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.email_tab = page.get_by_role("tabpanel", name="Email")
        self.username_input = self.email_tab.locator('input[type="text"]')
        self.password_input = self.email_tab.locator('input[type="password"]')
        self.login_button = page.locator('[data-testid="login"]')
        self.error_message = page.locator(".el-message__content")

    def login(self, username, password):
        try:
            self.username_input.wait_for(state="visible", timeout=15000)
        except PlaywrightTimeoutError:
            pass
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
