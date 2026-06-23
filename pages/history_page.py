from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pages.base_page import BasePage
from test_data.config import HISTORY_URL


class HistoryPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.fund_history_tab = page.locator('.el-tabs__item:has-text("Fund History")')
        self.transaction_history_tab = page.locator('.el-tabs__item:has-text("Transaction History")')
        self.coin_filter = page.locator('input[placeholder="All coins"]').first
        self.type_filter = page.locator('input[placeholder="All types"]').first
        self.date_filter = page.locator('.el-date-editor').first
        self.table_headers = page.locator('.el-table__header .cell')

    def navigate(self):
        self.page.goto(HISTORY_URL, wait_until="domcontentloaded")
        self.wait_for_page_ready()
        try:
            self.page.wait_for_selector('.el-table__header .cell', timeout=10000)
        except PlaywrightTimeoutError:
            pass

    def dismiss_notification(self):
        try:
            self.notification_dialog.wait_for(state='visible', timeout=5000)
            if self.notification_close.count() > 0:
                self.notification_close.click()
            self.notification_dialog.wait_for(state='hidden', timeout=5000)
        except PlaywrightTimeoutError:
            pass
        self.page.evaluate("document.querySelectorAll('.v-modal').forEach(el => el.remove())")

    def click_transaction_history_tab(self):
        self.dismiss_notification()
        self.page.locator('#tab-transaction').click()
        try:
            self.page.wait_for_selector('.el-table__header .cell', timeout=5000)
        except PlaywrightTimeoutError:
            pass

    def is_page_loaded(self):
        return "history" in self.page.url

    def get_header_texts(self):
        return self.table_headers.evaluate_all("els => els.map(e => e.innerText.trim()).filter(t => t)")
