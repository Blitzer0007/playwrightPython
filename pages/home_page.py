# ABOUTME: Home page object for https://eventhub.rahulshettyacademy.com/
# ABOUTME: Covers the landing page navigation bar and hero section.

from playwright.sync_api import Page


class HomePage:
    NAV_LOGIN = "a[href*='login'], a:has-text('Login'), button:has-text('Login')"
    NAV_REGISTER = "a[href*='register'], a:has-text('Register'), a:has-text('Sign Up')"
    NAV_EVENTS = "a[href*='events'], a:has-text('Events')"
    NAV_CART = "a[href*='cart'], [aria-label*='cart'], .cart-icon"
    USER_MENU = "[aria-label*='user'], .user-icon, .avatar"
    LOGOUT_BTN = "button:has-text('Logout'), a:has-text('Logout')"
    HERO_HEADING = "h1, .hero h1, .banner h1"
    EVENT_CARDS = ".event-card, .card, [data-testid='event-card']"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto("/")
        self.page.wait_for_load_state("networkidle")

    def go_to_login(self) -> None:
        self.page.locator(self.NAV_LOGIN).first.click()

    def go_to_register(self) -> None:
        self.page.locator(self.NAV_REGISTER).first.click()

    def go_to_events(self) -> None:
        self.page.locator(self.NAV_EVENTS).first.click()

    def go_to_cart(self) -> None:
        self.page.locator(self.NAV_CART).first.click()

    def logout(self) -> None:
        self.page.locator(self.USER_MENU).first.click()
        self.page.locator(self.LOGOUT_BTN).first.click()

    def get_hero_heading(self) -> str:
        return self.page.locator(self.HERO_HEADING).inner_text()

    def count_event_cards(self) -> int:
        return self.page.locator(self.EVENT_CARDS).count()

    def is_logged_in(self) -> bool:
        return self.page.locator(self.USER_MENU).is_visible()
