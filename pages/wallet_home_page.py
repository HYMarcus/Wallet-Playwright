class WalletHomePage:
    def __init__(self, page):
        self.page = page
        self.tour_button = page.locator('button.driver-popover-next-btn')
        self.loading_mask = page.locator('.el-loading-mask')
        self.notification_dialog = page.locator('[data-testid="notificationDialog"]')
        self.notification_close = page.locator('[data-testid="notificationDialog"] .ht-dialog__close')
        # Total asset module buttons
        self.deposit_button = page.locator('button.deposit__trigger')
        self.withdraw_button = page.locator('button:has-text("Withdraw")').first
        self.transfer_button = page.locator('button:has-text("Transfer")').first
        self.convert_button = page.locator('button:has-text("Convert")').first
        # Balance elements
        self.total_balance = page.locator('[class*="total-balance"], [class*="totalBalance"]').first
        self.available_balance = page.locator('[class*="available"]').first
        # Currency list
        self.currency_list = page.locator('.coin-list, [class*="currency-list"], [class*="asset-list"]').first

    def navigate(self):
        self.page.goto("https://secure-core-vt.crm-alpha.com/wallet", wait_until="domcontentloaded")
        self.dismiss_overlays()

    def dismiss_overlays(self):
        try:
            self.tour_button.wait_for(state="visible", timeout=10000)
            self.tour_button.click()
            self.page.wait_for_selector('.driver-overlay', state='hidden', timeout=5000)
        except:
            pass
        try:
            self.loading_mask.wait_for(state='hidden', timeout=15000)
        except:
            pass
        try:
            self.notification_dialog.wait_for(state='visible', timeout=8000)
            self.notification_close.click()
            self.notification_dialog.wait_for(state='hidden', timeout=5000)
        except:
            pass
        self.page.evaluate("""
            document.querySelectorAll('.v-modal').forEach(el => el.remove());
        """)
        self.page.wait_for_timeout(300)
