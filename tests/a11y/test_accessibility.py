# ABOUTME: Accessibility tests using axe-playwright-python on 3 key pages.
# ABOUTME: Critical/serious violations fail the test; full report attached to Allure.

import json
import allure
import pytest
from playwright.sync_api import Page
from axe_playwright_python.sync_playwright import Axe

AXE = Axe()
CRITICAL_SEVERITIES = {"critical", "serious"}


def run_axe_and_assert(page: Page, page_name: str) -> None:
    results = AXE.run(page)
    # Attach full axe results to Allure
    allure.attach(
        json.dumps(results.response, indent=2, default=str),
        name=f"axe-results-{page_name.lower().replace(' ', '-')}",
        attachment_type=allure.attachment_type.JSON,
    )
    violations = [
        v for v in results.violations
        if v.get("impact") in CRITICAL_SEVERITIES
    ]
    if violations:
        details = "\n".join(
            f"  [{v['impact'].upper()}] {v['id']}: {v['description']}"
            for v in violations
        )
        allure.attach(details, name="Violations", attachment_type=allure.attachment_type.TEXT)
        pytest.fail(f"{len(violations)} critical/serious accessibility violation(s) on {page_name}:\n{details}")


@allure.feature("Accessibility")
@allure.story("Home Page")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.a11y
def test_home_page_accessibility(page: Page):
    """Home page must have no critical or serious axe violations."""
    with allure.step("Navigate to home page"):
        page.goto("/")
        page.wait_for_load_state("networkidle")
    with allure.step("Run axe accessibility scan"):
        run_axe_and_assert(page, "Home Page")


@allure.feature("Accessibility")
@allure.story("Login Page")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.a11y
def test_login_page_accessibility(page: Page):
    """Login page must have no critical or serious axe violations."""
    with allure.step("Navigate to login page"):
        page.goto("/login")
        page.wait_for_load_state("networkidle")
    with allure.step("Run axe accessibility scan"):
        run_axe_and_assert(page, "Login Page")


@allure.feature("Accessibility")
@allure.story("Events Page")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.a11y
def test_events_page_accessibility(page: Page):
    """Events listing page must have no critical or serious axe violations."""
    with allure.step("Navigate to events page"):
        page.goto("/events")
        page.wait_for_load_state("networkidle")
    with allure.step("Run axe accessibility scan"):
        run_axe_and_assert(page, "Events Page")
