from .base_page import BasePage

class ProductsPage(BasePage):
    PRODUCT_DETAILS_LINKS = "a[href^='/product_details/']"
    # detail page'da Add to cart tugmasi ko'pincha shunday bo'ladi:
    ADD_TO_CART_BTN_1 = "button.btn.btn-default.cart"
    ADD_TO_CART_BTN_2 = "button:has-text('Add to cart')"

    CONTINUE_SHOPPING = "button:has-text('Continue Shopping')"
    VIEW_CART_MODAL = "a:has-text('View Cart')"

    def _add_to_cart_on_detail(self):
        # Detail page ochilganini kutamiz
        self.page.wait_for_url("**/product_details/**", timeout=30000)
        self.page.wait_for_load_state("domcontentloaded")

        # 1) eng aniq selector bilan urinib ko'ramiz
        if self.page.locator(self.ADD_TO_CART_BTN_1).count() > 0:
            self.page.locator(self.ADD_TO_CART_BTN_1).first.click()
            return

        # 2) fallback selector
        self.page.wait_for_selector(self.ADD_TO_CART_BTN_2, timeout=30000)
        self.page.locator(self.ADD_TO_CART_BTN_2).first.click()

    def add_two_products_via_details(self):
        # Products list chiqqanini kutamiz
        self.page.wait_for_selector(self.PRODUCT_DETAILS_LINKS, timeout=30000)

        links = self.page.locator(self.PRODUCT_DETAILS_LINKS)
        assert links.count() >= 2, f"Not enough product detail links. Found: {links.count()}"

        # 1-product
        links.nth(0).click()
        self._add_to_cart_on_detail()
        self.page.locator(self.CONTINUE_SHOPPING).click()

        # back to products
        self.page.go_back()
        self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_selector(self.PRODUCT_DETAILS_LINKS, timeout=30000)

        # 2-product
        links = self.page.locator(self.PRODUCT_DETAILS_LINKS)
        links.nth(1).click()
        self._add_to_cart_on_detail()

        # modal ichidagi View Cart
        self.page.locator(self.VIEW_CART_MODAL).first.click()