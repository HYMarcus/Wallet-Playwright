class HomePage:
    def __init__(self, page):
        self.page = page
        self.tour_button = page.locator('button.driver-popover-next-btn')
        self.loading_mask = page.locator('.el-loading-mask')
        self.notification_dialog = page.locator('[data-testid="notificationDialog"]')
        self.notification_close = page.locator('[data-testid="notificationDialog"] .ht-dialog__close')

    def is_wallet_menu_visible(self):
        return self.page.locator('use[*|href="#ht-icon-menu-wallet"]').count() > 0

    def dismiss_overlays(self):
        # Step 1: wait for tour to appear and dismiss it
        try:
            self.tour_button.wait_for(state="visible", timeout=10000)
            self.tour_button.click()
            self.page.wait_for_selector('.driver-overlay', state='hidden', timeout=5000)
        except:
            pass

        # Step 2: wait for loading spinner to auto dismiss
        try:
            self.loading_mask.wait_for(state='hidden', timeout=15000)
        except:
            pass

        # Step 3: wait for notification dialog and close it properly
        try:
            self.notification_dialog.wait_for(state='visible', timeout=8000)
            self.notification_close.click()
            self.notification_dialog.wait_for(state='hidden', timeout=5000)
        except:
            pass

        # Step 4: remove v-modal backdrop if still present
        self.page.evaluate("""
            document.querySelectorAll('.v-modal').forEach(el => el.remove());
        """)
        self.page.wait_for_timeout(300)

    def wait_for_wallet_menu(self):
        self.page.wait_for_selector('use[*|href="#ht-icon-menu-wallet"]', timeout=15000)

    def click_wallet_menu(self):
        self.dismiss_overlays()
        self.page.evaluate("""
            document.querySelector('[data-testid="menu.wallet"]').click();
        """)
