# ABOUTME: Registration page object for the sign-up route.
# ABOUTME: Covers the new-user form with name, email, password fields.

from playwright.sync_api import Page


class RegisterPage:
    FIRST_NAME_INPUT = "input[name='firstName'], input[placeholder*='first' i]"
    LAST_NAME_INPUT = "input[name='lastName'], input[placeholder*='last' i]"
    EMAIL_INPUT = "input[type='email'], input[name='email'], input[placeholder*='email' i]"
    PASSWORD_INPUT = "input[name='password'], input[type='password']:not([name='confirmPassword'])"
    CONFIRM_PASSWORD_INPUT = "input[name='confirmPassword'], input[placeholder*='confirm' i]"
    SUBMIT_BTN = "button[type='submit'], button:has-text('Register'), button:has-text('Sign Up')"
    ERROR_MSG = ".error, .alert-danger, [role='alert']"
    LOGIN_LINK = "a:has-text('Login'), a:has-text('Sign In')"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto("/register")
        self.page.wait_for_load_state("networkidle")

    def register(self, first_name: str, last_name: str, email: str, password: str) -> None:
        self.page.locator(self.FIRST_NAME_INPUT).fill(first_name)
        self.page.locator(self.LAST_NAME_INPUT).fill(last_name)
        self.page.locator(self.EMAIL_INPUT).fill(email)
        self.page.locator(self.PASSWORD_INPUT).fill(password)
        self.page.locator(self.CONFIRM_PASSWORD_INPUT).fill(password)
        self.page.locator(self.SUBMIT_BTN).click()

    def get_error_message(self) -> str:
        self.page.locator(self.ERROR_MSG).wait_for(state="visible", timeout=5_000)
        return self.page.locator(self.ERROR_MSG).inner_text()
