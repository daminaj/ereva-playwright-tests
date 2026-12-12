from playwright.sync_api import Page, expect


class BasePage:
    path = "/"

    def __init__(self, page: Page):
        self.page = page
        self.header = page.get_by_role("banner")
        self.sign_in_link = self.header.get_by_role("link", name="Sign in")

    def open(self):
        self.page.goto(self.path)
        return self

    def expect_loaded(self):
        expect(self.page.get_by_role("main")).to_be_visible()
        return self
