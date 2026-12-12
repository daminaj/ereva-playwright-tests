from playwright.sync_api import Page, expect

from .base_page import BasePage


class EventsPage(BasePage):
    path = "/events"

    def __init__(self, page: Page):
        super().__init__(page)
        self.search_box = page.get_by_role("textbox", name="Search")
        self.location = page.get_by_role("combobox", name="Location")
        self.when = page.get_by_role("group", name="When")
        self.category = page.get_by_role("group", name="Category")
        self.results = page.get_by_role("region", name="Events")
        self.cards = self.results.get_by_role("link")

    def search(self, text: str):
        self.search_box.fill(text)
        self.search_box.press("Enter")
        return self

    def filter_when(self, label: str):
        self.when.get_by_role("button", name=label).click()
        return self

    def filter_category(self, label: str):
        self.category.get_by_role("button", name=label, exact=True).click()
        return self

    def card(self, title: str):
        return self.results.get_by_role("link").filter(has=self.page.get_by_role("heading", name=title))

    def open_event(self, title: str):
        self.card(title).click()

    def expect_card(self, title: str):
        expect(self.card(title)).to_be_visible()
