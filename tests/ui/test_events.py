# ABOUTME: UI tests for the events listing — browse, search, and book actions.
# ABOUTME: Test cases TC-04, TC-05, TC-06 from the capstone test plan.

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.events_page import EventsPage
from utils.helpers import block_third_party_requests


@allure.feature("Events")
@allure.story("Browse Events")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_events_page_shows_listings(events_page: EventsPage):
    """TC-04: The events page displays at least one event card."""
    with allure.step("Navigate to events page"):
        events_page.navigate()
    with allure.step("Verify at least one event card is visible"):
        count = events_page.count_events()
        assert count > 0, f"Expected events to be listed but found {count}"
        allure.attach(str(count), name="Event count", attachment_type=allure.attachment_type.TEXT)


@allure.feature("Events")
@allure.story("Search Events")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.ui
def test_search_filters_events(events_page: EventsPage, events_data: dict):
    """TC-05: Searching for a keyword returns relevant results or empty state."""
    with allure.step("Navigate to events page"):
        events_page.navigate()
    with allure.step(f"Search for keyword: {events_data['search_keyword']}"):
        events_page.search(events_data["search_keyword"])
    with allure.step("Verify results or empty-state message appears"):
        has_results = events_page.count_events() > 0
        has_empty = events_page.is_no_results_shown()
        assert has_results or has_empty, "Search produced neither results nor an empty-state message"


@allure.feature("Events")
@allure.story("Book Event")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_add_first_event_to_cart(auth_page: Page, events_data: dict):
    """TC-06: A logged-in user can book the first event and reach cart."""
    block_third_party_requests(auth_page, "eventhub.rahulshettyacademy.com")
    events = EventsPage(auth_page)
    with allure.step("Navigate to events page"):
        events.navigate()
    with allure.step(f"Book event at index {events_data['event_index']}"):
        events.book_event_by_index(events_data["event_index"])
    with allure.step("Verify navigation to cart or dashboard"):
        expect(auth_page).to_have_url(lambda url: "cart" in url or "dashboard" in url, timeout=10_000)
