from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.wallet_menu = page.locator('use[*|href="#ht-icon-menu-wallet"]')

    def is_wallet_menu_visible(self):
        return self.wallet_menu.count() > 0

    def wait_for_wallet_menu(self):
        self.page.wait_for_selector('use[*|href="#ht-icon-menu-wallet"]', timeout=15000)

    def click_wallet_menu(self):
        self.dismiss_overlays()
        # Remove hover overlay that intercepts pointer events
        self.page.evaluate("document.querySelectorAll('.menu-hover-overlay').forEach(el => el.remove())")
        self.page.locator('[data-testid="menu.wallet"]').click()
