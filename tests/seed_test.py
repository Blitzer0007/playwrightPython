# ABOUTME: Seed test that validates the framework fixtures are wired up correctly.
# ABOUTME: Run this first to confirm the site is reachable and fixtures work.

import re
import allure
import pytest
from playwright.sync_api import Page, expect

from pages.home_page import HomePage


@allure.feature("Framework Health")
@allure.story("Site Reachability")
@pytest.mark.smoke
def test_site_is_reachable(home_page: HomePage):
    """The home page loads and contains the expected title."""
    with allure.step("Navigate to home page"):
        home_page.navigate()
    with allure.step("Verify page title contains 'EventHub'"):
        expect(home_page.page).to_have_title(re.compile(r"EventHub|Event", re.IGNORECASE))


@allure.feature("Framework Health")
@allure.story("Route Availability")
@pytest.mark.smoke
def test_login_page_is_accessible(page: Page):
    """The login route loads without a 404."""
    with allure.step("Navigate to /login"):
        page.goto("/login")
    with allure.step("Verify URL is not a 404"):
        expect(page).not_to_have_url("**/404**")
        expect(page).not_to_have_url("**/not-found**")


@allure.feature("Framework Health")
@allure.story("Route Availability")
@pytest.mark.smoke
def test_register_page_is_accessible(page: Page):
    """The register route loads without a 404."""
    with allure.step("Navigate to /register"):
        page.goto("/register")
    with allure.step("Verify URL is not a 404"):
        expect(page).not_to_have_url("**/404**")
