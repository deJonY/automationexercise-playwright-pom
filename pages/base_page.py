from playwright.sync_api import Page, Locator, expect

class BasePage:
    DEFAULT_TIMEOUT = 30_000  # 30s

    def __init__(self, page: Page):
        self.page = page

    def goto(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded", timeout=self.DEFAULT_TIMEOUT)

    def _loc(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def click(self, selector: str):
        loc = self._loc(selector).first
        loc.wait_for(state="visible", timeout=self.DEFAULT_TIMEOUT)
        loc.scroll_into_view_if_needed()
        loc.click(timeout=self.DEFAULT_TIMEOUT)

    def fill(self, selector: str, value: str):
        loc = self._loc(selector).first
        loc.wait_for(state="visible", timeout=self.DEFAULT_TIMEOUT)
        loc.scroll_into_view_if_needed()
        loc.fill(value, timeout=self.DEFAULT_TIMEOUT)

    def expect_visible(self, selector: str):
        expect(self._loc(selector).first).to_be_visible(timeout=self.DEFAULT_TIMEOUT)

    def expect_text(self, selector: str, text: str):
        expect(self._loc(selector).first).to_contain_text(text, timeout=self.DEFAULT_TIMEOUT)
