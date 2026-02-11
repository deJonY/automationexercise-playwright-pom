import allure
from pages.home_page import HomePage
from pages.signup_login_page import SignupLoginPage
from pages.account_page import AccountPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage
from utils.data_gen import unique_email


@allure.feature("E-Commerce")
@allure.story("E2E Purchase Flow")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("E2E: Register -> Add 2 Products -> Verify Cart -> Buy")
def test_e2e_buy_flow(page, base_url):
    home = HomePage(page)
    login = SignupLoginPage(page)
    account = AccountPage(page)
    products = ProductsPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)
    payment = PaymentPage(page)

    with allure.step("Open site"):
        home.goto(base_url)

    with allure.step("Registration"):
        home.open_signup_login()
        email = unique_email("retake")
        login.signup_start("Retake User", email)
        login.fill_account_info_and_create()
        account.assert_account_created()
        login.continue_after_created()
        account.assert_logged_in()

    with allure.step("Add 2 products to cart"):
        home.open_products()
        products.add_two_products_via_details()

    with allure.step("Verify cart has 2 items"):
        cart.assert_two_items_in_cart()

    with allure.step("Checkout and pay"):
        cart.proceed_to_checkout()
        checkout.place_order()
        payment.pay()
        payment.assert_success()
