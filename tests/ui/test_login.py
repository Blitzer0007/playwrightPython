# ABOUTME: UI tests for the login flow — valid login, invalid login, and navigation.
# ABOUTME: Test cases TC-01 and TC-02 from the capstone test plan.

import allure
import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


@allure.feature("Authentication")
@allure.story("Login")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_valid_login(login_page: LoginPage, users: dict):
    """TC-01: A registered user can log in and reach the dashboard."""
    with allure.step("Navigate to login page"):
        login_page.navigate()
    with allure.step(f"Enter credentials for {users['valid_user']['email']}"):
        login_page.login(users["valid_user"]["email"], users["valid_user"]["password"])
    with allure.step("Verify redirect away from /login"):
        expect(login_page.page).not_to_have_url("**/login**", timeout=10_000)


@allure.feature("Authentication")
@allure.story("Login")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.ui
def test_invalid_login_shows_error(login_page: LoginPage, users: dict):
    """TC-02: Incorrect credentials show an error message, not a redirect."""
    with allure.step("Navigate to login page"):
        login_page.navigate()
    with allure.step("Enter wrong credentials"):
        login_page.login(users["invalid_user"]["email"], users["invalid_user"]["password"])
    with allure.step("Verify error message appears"):
        error = login_page.get_error_message()
        assert error, "Expected an error message but got none"
    with allure.step("Verify user stays on /login"):
        expect(login_page.page).to_have_url("**/login**")
