from .base_page import BasePage

class HomePage(BasePage):
    SIGNUP_LOGIN = "a[href='/login']"
    PRODUCTS = "a[href='/products']"
    CART = "a[href='/view_cart']"

    def open_signup_login(self):
        self.click(self.SIGNUP_LOGIN)

    def open_products(self):
        self.page.locator(self.PRODUCTS).click()
        self.page.wait_for_load_state("domcontentloaded")


    def open_cart(self):
        self.click(self.CART)
