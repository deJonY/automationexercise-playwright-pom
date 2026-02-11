import os
import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.automationexercise.com"

ADS_BLOCKLIST = (
    "doubleclick.net",
    "googlesyndication",
    "googleadservices",
    "adservice",
    "adsystem",
    "gstatic",
    "google-analytics",
)

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright):
    headless = os.getenv("HEADLESS", "1") == "1"   # default headless
    browser = playwright.chromium.launch(headless=headless)
    yield browser
    browser.close()

@pytest.fixture
def context(browser):
    context = browser.new_context()

    # Default timeouts (flaky kamayadi)
    context.set_default_timeout(30_000)
    context.set_default_navigation_timeout(30_000)

    # Ads/analytics bloklash: google_vignette muammosini kamaytiradi
    def handle_route(route, request):
        url = request.url
        if any(x in url for x in ADS_BLOCKLIST):
            route.abort()
        else:
            route.continue_()

    context.route("**/*", handle_route)

    yield context
    context.close()

@pytest.fixture
def page(context):
    page = context.new_page()
    yield page
    page.close()
