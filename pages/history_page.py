class HistoryPage:
    def __init__(self, page):
        self.page = page
        self.loading_mask = page.locator('.el-loading-mask')
        self.fund_history_tab = page.locator('.el-tabs__item:has-text("Fund History")')
        self.transaction_history_tab = page.locator('.el-tabs__item:has-text("Transaction History")')
        # Fund History filters
        self.coin_filter = page.locator('input[placeholder="All coins"]').first
        self.type_filter = page.locator('input[placeholder="All types"]').first
        self.date_filter = page.locator('.el-date-editor').first
        # Table headers
        self.table_headers = page.locator('.el-table__header .cell')

    def navigate(self):
        self.page.goto(
            "https://secure-core-vt.crm-alpha.com/wallet/history",
            wait_until="domcontentloaded"
        )
        try:
            self.loading_mask.wait_for(state='hidden', timeout=15000)
        except:
            pass
        # Wait for table headers to render
        try:
            self.page.wait_for_selector('.el-table__header .cell', timeout=10000)
        except:
            pass

    def dismiss_notification(self):
        try:
            notification = self.page.locator('[data-testid="notificationDialog"]')
            notification.wait_for(state='visible', timeout=5000)
            close = self.page.locator('[data-testid="notificationDialog"] .ht-dialog__close')
            if close.count() > 0:
                close.click()
            notification.wait_for(state='hidden', timeout=5000)
        except:
            pass
        self.page.evaluate("document.querySelectorAll('.v-modal').forEach(el => el.remove())")
        self.page.wait_for_timeout(300)

    def click_transaction_history_tab(self):
        self.dismiss_notification()
        self.page.evaluate("document.querySelector('#tab-transaction').click()")
        self.page.wait_for_timeout(2000)

    def is_page_loaded(self):
        return "history" in self.page.url

    def get_header_texts(self):
        return self.table_headers.evaluate_all("els => els.map(e => e.innerText.trim()).filter(t => t)")
