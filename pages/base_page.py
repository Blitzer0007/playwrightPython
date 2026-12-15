# ABOUTME: Standalone page helper — imported and called by page objects via composition.
# ABOUTME: Not a base class; page objects hold a Page directly instead of inheriting this.

from playwright.sync_api import Page


class BasePage:
    """Optional helper held by page objects that need its convenience methods."""

    def __init__(self, page: Page):
        self.page = page

    def wait_for_load(self) -> None:
        self.page.wait_for_load_state("networkidle")

    def get_title(self) -> str:
        return self.page.title()

    def take_screenshot(self, name: str) -> None:
        self.page.screenshot(path=f"reports/{name}.png", full_page=True)
