# ABOUTME: UI tests for user registration — new account creation flow.
# ABOUTME: Test case TC-03 from the capstone test plan.

import allure
import pytest
from playwright.sync_api import expect

from pages.register_page import RegisterPage
from utils.helpers import random_email


@allure.feature("Authentication")
@allure.story("Registration")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_new_user_registration(register_page: RegisterPage, users: dict):
    """TC-03: A new user can register and is redirected after success."""
    email = random_email()
    with allure.step("Navigate to register page"):
        register_page.navigate()
    with allure.step(f"Fill registration form with email {email}"):
        register_page.register(
            first_name=users["new_user_template"]["first_name"],
            last_name=users["new_user_template"]["last_name"],
            email=email,
            password=users["new_user_template"]["password"],
        )
    with allure.step("Verify redirect away from /register"):
        expect(register_page.page).not_to_have_url("**/register**", timeout=10_000)
