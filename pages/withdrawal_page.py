class WithdrawalPage:
    def __init__(self, page):
        self.page = page
        self.loading_mask = page.locator('.el-loading-mask')
        self.coin_selector = page.locator('input[placeholder="Please Select Coin"]')
        self.address_input = page.locator('input[placeholder="Please enter Address"]')
        self.chain_selector = page.locator('input[placeholder="Please Select Chain"]')
        self.withdraw_button = page.locator('button.footer-confirm-button')
        self.cancel_button = page.locator('button.reset_btn')
        self.max_button = page.locator('button:has-text("MAX"), span:has-text("MAX")')

    def navigate(self):
        self.page.goto(
            "https://secure-core-vt.crm-alpha.com/wallet/withdrawal?defaultCurrency=",
            wait_until="domcontentloaded"
        )
        try:
            self.loading_mask.wait_for(state='hidden', timeout=15000)
        except:
            pass

    def is_page_loaded(self):
        return "withdrawal" in self.page.url
