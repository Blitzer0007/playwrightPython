# ABOUTME: UI tests for the checkout and order confirmation flow.
# ABOUTME: Test cases TC-09 and TC-10 — also covers network mocking.

import allure
import pytest
from playwright.sync_api import Page

from pages.events_page import EventsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.helpers import mock_api_response


@allure.feature("Checkout")
@allure.story("Place Order")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_checkout_places_order(auth_page: Page, events_data: dict):
    """TC-09: A user can complete checkout and see an order confirmation."""
    events = EventsPage(auth_page)
    with allure.step("Book an event"):
        events.navigate()
        events.book_event_by_index(events_data["event_index"])
    cart = CartPage(auth_page)
    with allure.step("Go to checkout from cart"):
        cart.navigate()
        cart.proceed_to_checkout()
    checkout = CheckoutPage(auth_page)
    with allure.step(f"Select country: {events_data['country']}"):
        checkout.fill_country(events_data["country"])
    with allure.step("Place order"):
        checkout.place_order()
    with allure.step("Verify order confirmation is shown"):
        assert checkout.is_order_confirmed(), "Expected order confirmation after placing order"


@allure.feature("Checkout")
@allure.story("API Error Handling")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_checkout_with_mocked_error_response(auth_page: Page, events_data: dict):
    """TC-10: When the order API returns a 500, the UI shows failure — not false success.

    This is the 'genuine functional failure' breakage required by the capstone healer section.
    The network mock injects the error; the assertion verifies the UI handles it correctly.
    """
    with allure.step("Mock orders API to return HTTP 500"):
        mock_api_response(
            auth_page,
            "**/api/orders**",
            {"error": "Internal Server Error", "message": "Order service unavailable"},
            status=500,
        )
        allure.attach(
            '{"error": "Internal Server Error"}',
            name="Mocked API response body",
            attachment_type=allure.attachment_type.JSON,
        )
    events = EventsPage(auth_page)
    with allure.step("Book an event"):
        events.navigate()
        events.book_event_by_index(events_data["event_index"])
    cart = CartPage(auth_page)
    with allure.step("Go to checkout from cart"):
        cart.navigate()
        cart.proceed_to_checkout()
    checkout = CheckoutPage(auth_page)
    with allure.step("Fill checkout form and place order"):
        checkout.fill_country(events_data["country"])
        checkout.place_order()
    with allure.step("Verify confirmation screen is NOT shown on API error"):
        assert not checkout.is_order_confirmed(), (
            "Order confirmation should not appear when the API returns a 500 error"
        )
