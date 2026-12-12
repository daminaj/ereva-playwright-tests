from playwright.sync_api import Page, expect

from .base_page import BasePage


class EventPage(BasePage):
    def __init__(self, page: Page, event_id: str | None = None):
        super().__init__(page)
        self.path = f"/events/{event_id}" if event_id else "/events"
        self.title = page.get_by_role("heading", level=1)
        self.tickets = page.get_by_role("complementary", name="Tickets")
        self.more = page.get_by_role("button", name="More tickets")
        self.fewer = page.get_by_role("button", name="Fewer tickets")
        self.quantity = self.tickets.get_by_role("status")
        self.full_name = page.get_by_label("Full name")
        self.email = page.get_by_label("Email")
        self.phone = page.get_by_label("Phone")
        self.book_free = page.get_by_role("button", name="Book for free")
        self.confirmation = page.get_by_role("complementary", name="You’re in!")

    def set_quantity(self, n: int):
        for _ in range(n - 1):
            self.more.click()
        expect(self.quantity).to_have_text(str(n))
        return self

    def fill_buyer(self, name: str, email: str, phone: str = "+2348000000000"):
        self.full_name.fill(name)
        self.email.fill(email)
        self.phone.fill(phone)
        return self

    def book(self):
        self.book_free.click()
        return self

    def order_reference(self) -> str:
        expect(self.confirmation).to_be_visible(timeout=20_000)
        return self.confirmation.locator("strong").first.inner_text()
