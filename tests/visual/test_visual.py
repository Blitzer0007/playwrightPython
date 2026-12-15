# ABOUTME: Visual regression tests using Playwright's built-in screenshot comparison.
# ABOUTME: Run with --update-snapshots to create/refresh baselines; masks dynamic regions.

import allure
import pytest
from playwright.sync_api import Page, expect


@allure.feature("Visual Regression")
@allure.story("Home Page Layout")
@pytest.mark.visual
def test_home_page_visual(page: Page):
    """Home page layout must match the baseline screenshot.

    Dynamic regions (countdown timers, event dates) are masked to avoid false positives.
    """
    with allure.step("Navigate to home page and wait for load"):
        page.goto("/")
        page.wait_for_load_state("networkidle")
    with allure.step("Mask dynamic elements and compare screenshot to baseline"):
        dynamic_elements = page.locator(".countdown, .event-date, time, .timer")
        expect(page).to_have_screenshot(
            "home-page.png",
            mask=[dynamic_elements],
            max_diff_pixels=200,
        )
    with allure.step("Attach screenshot to report"):
        allure.attach(
            page.screenshot(full_page=True),
            name="home-page-visual",
            attachment_type=allure.attachment_type.PNG,
        )


@allure.feature("Visual Regression")
@allure.story("Events Page Layout")
@pytest.mark.visual
def test_events_page_visual(page: Page):
    """Events listing page layout must match the baseline screenshot.

    Event images and dates are masked to avoid noise from live data.
    """
    with allure.step("Navigate to events page and wait for load"):
        page.goto("/events")
        page.wait_for_load_state("networkidle")
    with allure.step("Mask dynamic elements and compare screenshot to baseline"):
        dynamic_elements = page.locator("img, .event-date, time, .price")
        expect(page).to_have_screenshot(
            "events-page.png",
            mask=[dynamic_elements],
            max_diff_pixels=300,
        )
    with allure.step("Attach screenshot to report"):
        allure.attach(
            page.screenshot(full_page=True),
            name="events-page-visual",
            attachment_type=allure.attachment_type.PNG,
        )
