from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pages.base_page import BasePage
from test_data.config import DEPOSIT_URL


class DepositPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.qr_code = page.locator('canvas, [class*="qr-code"], [class*="qrcode"], img[class*="qr"]').first
        self.deposit_address = page.locator('input[readonly]').first
        self.copy_button = page.locator('.copy-container').first
        self.currency_selector = page.locator('input[placeholder="Please Select"]').first
        self.chain_selector = page.locator('input[placeholder="Please Select"]').nth(1)
        self.selected_currency = page.locator('.el-select input').first

    def navigate(self, currency="USDT"):
        self.page.goto(f"{DEPOSIT_URL}{currency}", wait_until="domcontentloaded")
        self.wait_for_page_ready()
        # Dismiss overlays blocking interaction
        self.page.evaluate("""
            ['.driver-overlay', '#driver-popover-content', '.v-modal',
             '[data-testid="notificationDialog"]']
            .forEach(sel => document.querySelectorAll(sel).forEach(el => el.remove()));
        """)

    def select_network(self):
        try:
            # Click parent div of the chain input (input is readonly, must click wrapper)
            self.page.locator('.el-select').nth(1).click()
            self.page.wait_for_selector('.el-select-dropdown__item', timeout=5000)
            self.page.locator('.el-select-dropdown__item').first.click()
            self.page.wait_for_selector('input[readonly]', timeout=5000)
        except PlaywrightTimeoutError:
            pass

    def is_page_loaded(self):
        return "deposit" in self.page.url

    def get_selected_currency(self):
        return self.selected_currency.input_value()
