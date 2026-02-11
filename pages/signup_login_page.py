from .base_page import BasePage

class SignupLoginPage(BasePage):
    # Signup
    SIGNUP_NAME = "input[data-qa='signup-name']"
    SIGNUP_EMAIL = "input[data-qa='signup-email']"
    SIGNUP_BTN = "button[data-qa='signup-button']"

    # Account info
    TITLE_MR = "#id_gender1"
    PASSWORD = "input[data-qa='password']"
    DAYS = "select[data-qa='days']"
    MONTHS = "select[data-qa='months']"
    YEARS = "select[data-qa='years']"
    FIRST_NAME = "input[data-qa='first_name']"
    LAST_NAME = "input[data-qa='last_name']"
    ADDRESS = "input[data-qa='address']"
    STATE = "input[data-qa='state']"
    CITY = "input[data-qa='city']"
    ZIP = "input[data-qa='zipcode']"
    MOBILE = "input[data-qa='mobile_number']"
    CREATE_ACCOUNT_BTN = "button[data-qa='create-account']"
    CONTINUE_BTN = "a[data-qa='continue-button']"

    def signup_start(self, name: str, email: str):
        self.fill(self.SIGNUP_NAME, name)
        self.fill(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BTN)

        # keyingi sahifa ochilishini kutamiz
        self.page.wait_for_selector("text=Enter Account Information", timeout=30000)

    def fill_account_info_and_create(self, password="Pass1234!"):
        self.page.wait_for_selector("#id_gender1", timeout=30000)
        
        self.click(self.TITLE_MR)
        self.fill(self.PASSWORD, password)
        self.page.locator(self.DAYS).select_option("10")
        self.page.locator(self.MONTHS).select_option("5")
        self.page.locator(self.YEARS).select_option("1999")

        self.fill(self.FIRST_NAME, "Test")
        self.fill(self.LAST_NAME, "User")
        self.fill(self.ADDRESS, "Tashkent, Street 1")
        self.fill(self.STATE, "Tashkent")
        self.fill(self.CITY, "Tashkent")
        self.fill(self.ZIP, "100000")
        self.fill(self.MOBILE, "901234567")

        self.click(self.CREATE_ACCOUNT_BTN)

    def continue_after_created(self):
        self.click(self.CONTINUE_BTN)
