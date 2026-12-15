# ABOUTME: Events listing page object for browsing and searching events.
# ABOUTME: Covers event cards, search input, and the "Book Now" / "Add to Cart" action.

from playwright.sync_api import Page


class EventsPage:
    SEARCH_INPUT = "input[placeholder*='search' i], input[type='search'], input[name='search']"
    EVENT_CARDS = ".event-card, .card, [data-testid='event-card']"
    EVENT_TITLE = ".event-title, .card-title, h3, h4"
    BOOK_BTN = "button:has-text('Book'), button:has-text('Add to Cart'), a:has-text('Book Now')"
    NO_RESULTS = ".no-results, :has-text('No events found')"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto("/events")
        self.page.wait_for_load_state("networkidle")

    def search(self, keyword: str) -> None:
        self.page.locator(self.SEARCH_INPUT).fill(keyword)
        self.page.keyboard.press("Enter")
        self.page.wait_for_load_state("networkidle")

    def count_events(self) -> int:
        return self.page.locator(self.EVENT_CARDS).count()

    def get_event_titles(self) -> list[str]:
        return self.page.locator(self.EVENT_TITLE).all_inner_texts()

    def book_event_by_index(self, index: int = 0) -> None:
        self.page.locator(self.EVENT_CARDS).nth(index).locator(self.BOOK_BTN).click()

    def book_event_by_name(self, name: str) -> None:
        self.page.locator(self.EVENT_CARDS).filter(has_text=name).locator(self.BOOK_BTN).click()

    def is_no_results_shown(self) -> bool:
        return self.page.locator(self.NO_RESULTS).is_visible()
