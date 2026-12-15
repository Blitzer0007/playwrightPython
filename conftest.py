# ABOUTME: Root conftest providing browser config, page fixtures, and Allure attachment hooks.
# ABOUTME: Screenshots, traces, and videos are auto-attached to every Allure test report.

import json
import os
import allure
import pytest
from pathlib import Path
from playwright.sync_api import Browser, BrowserContext, Page

from config.env import BASE_URL, HEADLESS, SLOW_MO
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.events_page import EventsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.register_page import RegisterPage

STORAGE_STATE_PATH = Path("config/storage_state.json")
TESTDATA_DIR = Path("testdata")
ARTIFACTS_DIR = Path("reports/artifacts")


# ---------------------------------------------------------------------------
# Browser configuration
# ---------------------------------------------------------------------------

# browser_context_args is a built-in pytest-playwright fixture that controls how every
# browser context (tab/session) is created. Defining it here overrides the default.
# scope="session" means this runs ONCE for the entire test run, not once per test.
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,          # keeps pytest-playwright defaults (tracing, video etc.)
        "base_url": BASE_URL,            # page.goto("/login") works instead of full URL
        "viewport": {"width": 1280, "height": 720},  # browser window size for every test
        "locale": "en-US",               # date/number formatting + Accept-Language header
    }


# browser_type_launch_args controls the BROWSER PROCESS itself (Chrome/Firefox/Safari).
# It runs one level above browser_context_args: browser → context → page.
# scope="session" means the browser launches once and is reused across all tests.
@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,  # keeps defaults pytest-playwright already set
        "headless": HEADLESS,        # True = invisible browser (CI/CD), False = watch it run
        "slow_mo": SLOW_MO,          # ms delay between actions — set >0 in .env to debug step by step
    }


# ---------------------------------------------------------------------------
# Allure attachment hooks — screenshot + trace on every test
# ---------------------------------------------------------------------------

# pytest_runtest_makereport is a pytest hook — pytest calls it automatically after every test.
# hookwrapper=True: wraps the report-building process; yield pauses here, pytest does its work,
#   then returns control back so we can act on the finished result.
# tryfirst=True: run this hook before any other plugin (e.g. Allure's own hook).
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield          # PAUSE: let pytest build the report
    rep = outcome.get_result()  # RESUME: grab the finished report object

    # rep.when has 3 phases: "setup" (fixtures created), "call" (test body ran), "teardown" (cleanup)
    # We only want a screenshot after the actual test body — not 3 screenshots per test
    if rep.when == "call":
        # funcargs = all fixtures available to this test
        # tries "page" first (normal tests), falls back to "auth_page" (logged-in tests)
        page: Page | None = item.funcargs.get("page") or item.funcargs.get("auth_page")
        if page is not None:
            try:
                screenshot = page.screenshot(full_page=True)  # full scrollable page, not just visible area
                allure.attach(
                    screenshot,
                    name=f"screenshot-{item.name}",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:
                pass  # page may already be closed if test crashed hard

            # Attach trace path if one was saved by pytest-playwright
            trace_path = ARTIFACTS_DIR / item.nodeid.replace("::", "_").replace("/", "_") / "trace.zip"
            if trace_path.exists():
                with open(trace_path, "rb") as f:
                    allure.attach(
                        f.read(),
                        name="trace.zip",
                        attachment_type=allure.attachment_type.ZIP,
                    )


# ---------------------------------------------------------------------------
# Test data helpers
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def users():
    with open(TESTDATA_DIR / "users.json") as f:
        return json.load(f)


@pytest.fixture(scope="session")
def events_data():
    with open(TESTDATA_DIR / "events.json") as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Page object fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def register_page(page: Page) -> RegisterPage:
    return RegisterPage(page)


@pytest.fixture
def events_page(page: Page) -> EventsPage:
    return EventsPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


# ---------------------------------------------------------------------------
# Authenticated context — saves login session once per test run
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def authenticated_context(browser: Browser, users):
    """Logs in once and saves session to disk so other tests reuse it."""
    context = browser.new_context(
        base_url=BASE_URL,
        viewport={"width": 1280, "height": 720},
    )
    page = context.new_page()
    login = LoginPage(page)
    login.navigate()
    login.login(users["valid_user"]["email"], users["valid_user"]["password"])
    page.wait_for_url("**/dashboard**", timeout=15_000)

    STORAGE_STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    context.storage_state(path=str(STORAGE_STATE_PATH))
    page.close()
    yield context
    context.close()


@pytest.fixture
def auth_page(authenticated_context: BrowserContext) -> Page:
    """Returns a page that is already logged in."""
    page = authenticated_context.new_page()
    yield page
    page.close()
