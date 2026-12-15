# ABOUTME: Checkout page object for the order confirmation form.
# ABOUTME: Covers country input, coupon application, and place-order button.

from playwright.sync_api import Page


class CheckoutPage:
    COUNTRY_INPUT = "input[placeholder*='country' i], select[name='country'], input[name='country']"
    COUPON_INPUT = "input[placeholder*='coupon' i], input[name='coupon']"
    APPLY_COUPON_BTN = "button:has-text('Apply'), button:has-text('Apply Coupon')"
    PLACE_ORDER_BTN = "button:has-text('Place Order'), button:has-text('Confirm'), button[type='submit']"
    ORDER_CONFIRM_MSG = ".order-confirmed, .success, h2:has-text('Order'), :has-text('Order placed')"
    ORDER_ID = ".order-id, [data-testid='order-id']"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto("/checkout")
        self.page.wait_for_load_state("networkidle")

    def fill_country(self, country: str) -> None:
        self.page.locator(self.COUNTRY_INPUT).fill(country)
        suggestion = self.page.locator(f"li:has-text('{country}'), option:has-text('{country}')")
        if suggestion.count() > 0:
            suggestion.first.click()

    def apply_coupon(self, code: str) -> None:
        self.page.locator(self.COUPON_INPUT).fill(code)
        self.page.locator(self.APPLY_COUPON_BTN).click()

    def place_order(self) -> None:
        self.page.locator(self.PLACE_ORDER_BTN).click()

    def is_order_confirmed(self) -> bool:
        self.page.locator(self.ORDER_CONFIRM_MSG).wait_for(state="visible", timeout=10_000)
        return self.page.locator(self.ORDER_CONFIRM_MSG).is_visible()

    def get_order_id(self) -> str:
        return self.page.locator(self.ORDER_ID).inner_text()
