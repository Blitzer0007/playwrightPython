# ABOUTME: Event detail page object for a single event's full info view.
# ABOUTME: Covers title, description, date/venue fields, and the booking button.

from playwright.sync_api import Page


class EventDetailPage:
    TITLE = "h1, .event-name, [data-testid='event-title']"
    DESCRIPTION = ".description, .event-description, p"
    DATE = ".event-date, [data-testid='event-date']"
    VENUE = ".event-venue, [data-testid='event-venue']"
    PRICE = ".price, .event-price, [data-testid='price']"
    BOOK_BTN = "button:has-text('Book'), button:has-text('Add to Cart')"
    BACK_BTN = "button:has-text('Back'), a:has-text('Back')"

    def __init__(self, page: Page):
        self.page = page

    def get_event_title(self) -> str:
        return self.page.locator(self.TITLE).inner_text()

    def get_price(self) -> str:
        return self.page.locator(self.PRICE).inner_text()

    def book(self) -> None:
        self.page.locator(self.BOOK_BTN).click()

    def go_back(self) -> None:
        self.page.locator(self.BACK_BTN).click()
