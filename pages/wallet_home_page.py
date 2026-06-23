from pages.base_page import BasePage
from test_data.config import WALLET_URL


class WalletHomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.deposit_button = page.locator('button.deposit__trigger')
        self.withdraw_button = page.locator('button:has-text("Withdraw")').first
        self.transfer_button = page.locator('button:has-text("Transfer")').first
        self.convert_button = page.locator('button:has-text("Convert")').first

    def navigate(self):
        self.page.goto(WALLET_URL, wait_until="domcontentloaded")
        self.dismiss_overlays()
