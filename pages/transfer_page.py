class TransferPage:
    def __init__(self, page):
        self.page = page
        self.loading_mask = page.locator('.el-loading-mask')
        self.from_selector = page.locator('input[placeholder="Select"]').first
        self.to_selector = page.locator('input[placeholder="Select"]').nth(1)
        self.amount_input = page.locator('input[placeholder="0"]')
        self.max_button = page.locator('button:has-text("MAX")')
        self.submit_button = page.locator('button[data-testid="submit"]')

    def navigate(self):
        self.page.goto(
            "https://secure-core-vt.crm-alpha.com/transferFunds",
            wait_until="domcontentloaded"
        )
        try:
            self.loading_mask.wait_for(state='hidden', timeout=15000)
        except:
            pass

    def is_page_loaded(self):
        return "transfer" in self.page.url
