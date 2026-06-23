from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pages.base_page import BasePage
from test_data.config import WITHDRAWAL_URL


class WithdrawalPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.coin_selector = page.locator('input[placeholder="Please Select Coin"]')
        self.address_input = page.locator('input[placeholder="Please enter Address"]')
        self.chain_selector = page.locator('input[placeholder="Please Select Chain"]')
        self.withdraw_button = page.locator('button.footer-confirm-button')
        self.cancel_button = page.locator('button.reset_btn')
        self.max_button = page.locator('button:has-text("MAX"), span:has-text("MAX")')

    def navigate(self, currency=""):
        self.page.goto(f"{WITHDRAWAL_URL}{currency}", wait_until="domcontentloaded")
        self.wait_for_page_ready()

    def is_page_loaded(self):
        return "withdrawal" in self.page.url
