from .base_page import BasePage

class AccountPage(BasePage):
    # "ACCOUNT CREATED!" va "Logged in as ..."
    CREATED_TEXT = "text=ACCOUNT CREATED!"
    LOGGED_IN_AS = "text=Logged in as"

    def assert_account_created(self):
        self.expect_visible(self.CREATED_TEXT)

    def assert_logged_in(self):
        self.expect_visible(self.LOGGED_IN_AS)
