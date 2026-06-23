class DepositPage:
    def __init__(self, page):
        self.page = page
        self.loading_mask = page.locator('.el-loading-mask')
        self.qr_code = page.locator('canvas, [class*="qr-code"], [class*="qrcode"], img[class*="qr"]').first
        self.deposit_address = page.locator('input[readonly]').first
        self.copy_button = page.locator('[class*="copy"]').first
        self.currency_selector = page.locator('input[placeholder="Please Select"]').first
        self.chain_selector = page.locator('input[placeholder="Please Select"]').nth(1)
        self.selected_currency = page.locator('.el-select input').first

    def navigate(self, currency="USDT"):
        self.page.goto(
            f"https://secure-core-vt.crm-alpha.com/wallet/deposit?defaultCurrency={currency}",
            wait_until="domcontentloaded"
        )
        try:
            self.loading_mask.wait_for(state='hidden', timeout=15000)
        except:
            pass
        # Dismiss all overlays
        self.page.evaluate("""
            ['.driver-overlay', '#driver-popover-content', '.v-modal',
             '[data-testid="notificationDialog"]']
            .forEach(sel => document.querySelectorAll(sel).forEach(el => el.remove()));
        """)
        self.page.wait_for_timeout(500)

    def select_network(self):
        # Click the network selector parent div via JavaScript
        self.page.evaluate("""
            const inputs = document.querySelectorAll('input[placeholder="Please Select"]');
            if (inputs[1]) inputs[1].parentElement.click();
        """)
        self.page.wait_for_timeout(1000)
        # Click first option
        self.page.evaluate("""
            const items = document.querySelectorAll('.el-select-dropdown__item');
            if (items[0]) items[0].click();
        """)
        self.page.wait_for_timeout(2000)

    def is_page_loaded(self):
        return "deposit" in self.page.url

    def get_selected_currency(self):
        return self.selected_currency.input_value()
