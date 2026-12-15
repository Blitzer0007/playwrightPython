# ABOUTME: Cart page object for reviewing booked events before checkout.
# ABOUTME: Covers item rows, remove button, total, and checkout navigation.

from playwright.sync_api import Page


class CartPage:
    CART_ITEMS = ".cart-item, tr.item, [data-testid='cart-item']"
    ITEM_NAME = ".item-name, td:first-child, [data-testid='item-name']"
    ITEM_PRICE = ".item-price, [data-testid='item-price']"
    REMOVE_BTN = "button:has-text('Remove'), button:has-text('Delete'), .remove-btn"
    CHECKOUT_BTN = "button:has-text('Checkout'), a:has-text('Checkout'), button:has-text('Proceed')"
    EMPTY_MSG = ".empty-cart, :has-text('Your cart is empty'), :has-text('No items')"
    ORDER_TOTAL = ".total, .order-total, [data-testid='total']"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto("/cart")
        self.page.wait_for_load_state("networkidle")

    def count_items(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def get_item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAME).all_inner_texts()

    def remove_item_by_index(self, index: int = 0) -> None:
        self.page.locator(self.REMOVE_BTN).nth(index).click()

    def proceed_to_checkout(self) -> None:
        self.page.locator(self.CHECKOUT_BTN).click()

    def is_empty(self) -> bool:
        return self.page.locator(self.EMPTY_MSG).is_visible()

    def get_total(self) -> str:
        return self.page.locator(self.ORDER_TOTAL).inner_text()
