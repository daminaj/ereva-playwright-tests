from playwright.sync_api import Page

from .base_page import BasePage


class AccountPage(BasePage):
    path = "/account"

    def __init__(self, page: Page):
        super().__init__(page)
        self.greeting = page.get_by_role("main").get_by_text("MY ACCOUNT", exact=False)
        self.sign_out = page.get_by_role("button", name="Sign out")

    def tab(self, name: str):
        return self.page.get_by_role("tab", name=name).or_(self.page.get_by_role("link", name=name)).first
