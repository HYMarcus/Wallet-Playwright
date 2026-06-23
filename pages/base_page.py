from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class BasePage:
    def __init__(self, page):
        self.page = page
        self.loading_mask = page.locator('.el-loading-mask')
        self.tour_button = page.locator('button.driver-popover-next-btn')
        self.notification_dialog = page.locator('[data-testid="notificationDialog"]')
        self.notification_close = page.locator('[data-testid="notificationDialog"] .ht-dialog__close')

    def wait_for_page_ready(self):
        try:
            self.loading_mask.wait_for(state='hidden', timeout=15000)
        except PlaywrightTimeoutError:
            pass

    def dismiss_overlays(self):
        # Step 1: dismiss tour
        try:
            self.tour_button.wait_for(state="visible", timeout=10000)
            self.tour_button.click()
            self.page.wait_for_selector('.driver-overlay', state='hidden', timeout=5000)
        except PlaywrightTimeoutError:
            pass

        # Step 2: wait for loading spinner
        self.wait_for_page_ready()

        # Step 3: close notification dialog
        try:
            self.notification_dialog.wait_for(state='visible', timeout=8000)
            self.notification_close.click()
            self.notification_dialog.wait_for(state='hidden', timeout=5000)
        except PlaywrightTimeoutError:
            pass

        # Step 4: remove backdrop
        self.page.evaluate("document.querySelectorAll('.v-modal').forEach(el => el.remove())")
