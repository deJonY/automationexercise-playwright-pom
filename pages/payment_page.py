# pages/payment_page.py
from .base_page import BasePage

class PaymentPage(BasePage):
    NAME_ON_CARD = "input[data-qa='name-on-card']"
    CARD_NUMBER = "input[data-qa='card-number']"
    CVC = "input[data-qa='cvc']"
    EXP_MONTH = "input[data-qa='expiry-month']"
    EXP_YEAR = "input[data-qa='expiry-year']"
    PAY_CONFIRM = "button[data-qa='pay-button']"

    SUCCESS_1 = "text=ORDER PLACED!"
    SUCCESS_2 = "text=Your order has been placed successfully!"
    SUCCESS_3 = "text=Congratulations!"
    SUCCESS_URL_PART = "/payment_done"

    def pay(self):
        # Payment form ko‘rinishini kutamiz (URL’ga bog‘lanmaymiz)
        self.page.wait_for_selector(self.NAME_ON_CARD, timeout=30000)

        self.fill(self.NAME_ON_CARD, "Test User")
        self.fill(self.CARD_NUMBER, "4111111111111111")
        self.fill(self.CVC, "123")
        self.fill(self.EXP_MONTH, "12")
        self.fill(self.EXP_YEAR, "2028")

        self.click(self.PAY_CONFIRM)

        # Success page yoki url o‘zgarishini kutamiz
        self.page.wait_for_load_state("domcontentloaded")

    def assert_success(self):
        if self.SUCCESS_URL_PART in self.page.url:
            return

        for sel in [self.SUCCESS_1, self.SUCCESS_2, self.SUCCESS_3]:
            if self.page.locator(sel).count() > 0:
                self.expect_visible(sel)
                return

        raise AssertionError(f"Success message not found. Current url: {self.page.url}")
