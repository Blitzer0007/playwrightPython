# ABOUTME: Login page object for the sign-in route.
# ABOUTME: Encapsulates the email/password form and error message locators.

from playwright.sync_api import Page


class LoginPage:
    EMAIL_INPUT = "input[type='email'], input[name='email'], input[placeholder*='email' i]"
    PASSWORD_INPUT = "input[type='password'], input[name='password']"
    SUBMIT_BTN = "button[type='submit'], button:has-text('Login'), button:has-text('Sign In')"
    ERROR_MSG = ".error, .alert-danger, [role='alert'], .toast-error"
    REGISTER_LINK = "a:has-text('Register'), a:has-text('Sign Up')"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto("/login")
        self.page.wait_for_load_state("networkidle")

    def login(self, email: str, password: str) -> None:
        self.page.locator(self.EMAIL_INPUT).fill(email)
        self.page.locator(self.PASSWORD_INPUT).fill(password)
        self.page.locator(self.SUBMIT_BTN).click()

    def get_error_message(self) -> str:
        self.page.locator(self.ERROR_MSG).wait_for(state="visible", timeout=5_000)
        return self.page.locator(self.ERROR_MSG).inner_text()

    def go_to_register(self) -> None:
        self.page.locator(self.REGISTER_LINK).click()
