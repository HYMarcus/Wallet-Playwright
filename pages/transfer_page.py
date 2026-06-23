from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pages.base_page import BasePage
from test_data.config import TRANSFER_URL


class TransferPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.from_selector = page.locator('input[placeholder="Select"]').first
        self.to_selector = page.locator('input[placeholder="Select"]').nth(1)
        self.amount_input = page.locator('input[placeholder="0"]')
        self.max_button = page.locator('button:has-text("MAX")')
        self.submit_button = page.locator('button[data-testid="submit"]')

    def navigate(self):
        self.page.goto(TRANSFER_URL, wait_until="domcontentloaded")
        self.wait_for_page_ready()

    def is_page_loaded(self):
        return "transfer" in self.page.url
