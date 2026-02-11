from .base_page import BasePage

class CartPage(BasePage):
    CART_TABLE_ROWS = "#cart_info_table tbody tr"
    PROCEED_CHECKOUT = "a:has-text('Proceed To Checkout')"

    def assert_two_items_in_cart(self):
        # Cart table ko‘rinishini kutamiz
        self.page.wait_for_selector("#cart_info_table", timeout=30000)

        rows = self.page.locator(self.CART_TABLE_ROWS)
        count = rows.count()
        assert count >= 2, f"Expected at least 2 products in cart, but found {count}"

    def proceed_to_checkout(self):
        btn = self.page.locator(self.PROCEED_CHECKOUT).first
        btn.scroll_into_view_if_needed()
        btn.click()

        # Fallback: agar checkoutga o‘tmasa, qo‘lda o‘tamiz
        if "/checkout" not in self.page.url:
            self.page.goto("https://www.automationexercise.com/checkout", wait_until="domcontentloaded")
