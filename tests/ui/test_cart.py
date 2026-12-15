# ABOUTME: UI tests for the cart — view items, remove item, proceed to checkout.
# ABOUTME: Test cases TC-07 and TC-08 from the capstone test plan.

import allure
import pytest
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.events_page import EventsPage
from utils.helpers import block_third_party_requests


@allure.feature("Cart")
@allure.story("View Cart")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_cart_shows_booked_event(auth_page: Page, events_data: dict):
    """TC-07: After booking an event it appears in the cart."""
    block_third_party_requests(auth_page, "eventhub.rahulshettyacademy.com")
    events = EventsPage(auth_page)
    with allure.step("Book an event"):
        events.navigate()
        events.book_event_by_index(events_data["event_index"])
    cart = CartPage(auth_page)
    with allure.step("Navigate to cart"):
        cart.navigate()
    with allure.step("Verify cart is not empty"):
        count = cart.count_items()
        allure.attach(str(count), name="Cart item count", attachment_type=allure.attachment_type.TEXT)
        assert count > 0, "Cart should have at least one item after booking"


@allure.feature("Cart")
@allure.story("Remove Item")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.ui
def test_remove_item_from_cart(auth_page: Page, events_data: dict):
    """TC-08: Removing an item from the cart reduces its count."""
    events = EventsPage(auth_page)
    with allure.step("Book an event"):
        events.navigate()
        events.book_event_by_index(events_data["event_index"])
    cart = CartPage(auth_page)
    with allure.step("Navigate to cart and record initial count"):
        cart.navigate()
        before = cart.count_items()
    with allure.step("Remove first item"):
        cart.remove_item_by_index(0)
    with allure.step("Verify count decreased"):
        after = cart.count_items()
        assert after < before, f"Expected fewer items after removal: before={before}, after={after}"
