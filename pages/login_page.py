from playwright.sync_api import Page

from .base_page import BasePage


class LoginPage(BasePage):
    path = "/account/login"

    def __init__(self, page: Page):
        super().__init__(page)
        self.email = page.get_by_role("textbox", name="Email")
        self.password = page.get_by_role("textbox", name="Password")
        self.submit = page.get_by_role("button", name="Sign in", exact=True)
        self.create_tab = page.get_by_role("tab", name="Create account")

    def sign_in(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.submit.click()
        return self
