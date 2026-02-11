from .base_page import BasePage

class CheckoutPage(BasePage):
    PLACE_ORDER_1 = "a:has-text('Place Order')"
    PLACE_ORDER_2 = "a.btn.btn-default.check_out"
    COMMENT = "textarea[name='message']"

    def place_order(self):
        self.page.wait_for_url("**/checkout", timeout=30000)
        self.page.wait_for_load_state("domcontentloaded")

        if self.page.locator(self.COMMENT).count() > 0:
            self.page.locator(self.COMMENT).fill("Automation order checkout")

        # place order tugmasini topamiz
        if self.page.locator(self.PLACE_ORDER_1).count() > 0:
            btn = self.page.locator(self.PLACE_ORDER_1).first
        else:
            self.page.wait_for_selector(self.PLACE_ORDER_2, timeout=30000)
            btn = self.page.locator(self.PLACE_ORDER_2).first

        btn.scroll_into_view_if_needed()

        # click + paymentga o‘tishni kutish
        with self.page.expect_navigation(url="**/payment", wait_until="domcontentloaded", timeout=30000):
            btn.click()
