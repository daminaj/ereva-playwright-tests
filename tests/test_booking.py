import re

import pytest
from playwright.sync_api import expect

from pages.event_page import EventPage


@pytest.mark.smoke
def test_guest_books_free_ticket(page, test_event):
    event = EventPage(page, test_event["id"]).open()
    event.fill_buyer("QA Guest", "qa.guest.portfolio@ereva.test").book()
    assert re.match(r"^ERV-[A-Z0-9]+$", event.order_reference())
    expect(event.confirmation).to_contain_text(test_event["title"])


@pytest.mark.regression
def test_booking_multiple_tickets_shows_quantity(page, test_event):
    event = EventPage(page, test_event["id"]).open().set_quantity(2)
    event.fill_buyer("QA Guest", "qa.guest.portfolio@ereva.test").book()
    expect(event.confirmation).to_contain_text("2 ×")


@pytest.mark.regression
def test_quantity_cannot_go_below_one(page, test_event):
    event = EventPage(page, test_event["id"]).open()
    expect(event.fewer).to_be_disabled()


@pytest.mark.regression
def test_quantity_capped_at_remaining_seats(page, test_event):
    event = EventPage(page, test_event["id"]).open().set_quantity(3)
    expect(event.more).to_be_disabled()


@pytest.mark.regression
def test_required_fields_block_submission(page, test_event):
    event = EventPage(page, test_event["id"]).open()
    event.book()
    expect(event.confirmation).to_be_hidden()
    assert event.full_name.evaluate("el => !el.validity.valid")


@pytest.mark.regression
def test_invalid_email_is_rejected(page, test_event):
    event = EventPage(page, test_event["id"]).open()
    event.fill_buyer("QA Guest", "not-an-email").book()
    expect(event.confirmation).to_be_hidden()


@pytest.mark.regression
def test_sold_out_event_cannot_be_booked(page, test_event):
    event = EventPage(page, test_event["id"]).open().set_quantity(3)
    event.fill_buyer("QA Guest", "qa.guest.portfolio@ereva.test").book()
    event.order_reference()
    page.reload()
    expect(event.book_free).to_be_hidden()
    expect(page.get_by_text(re.compile("sold out", re.I)).first).to_be_visible()


@pytest.mark.regression
@pytest.mark.xdist_group("customer_session")  # sign-out is global in Supabase
def test_signed_in_booking_lands_in_account(signed_in_page, test_event):
    page = signed_in_page
    event = EventPage(page, test_event["id"]).open()
    # Signed-in buyers get their name and email prefilled from the profile.
    expect(page.get_by_role("link", name="Your account and tickets")).to_be_visible(timeout=15_000)
    expect(event.email).to_have_value("qa.customer.portfolio@ereva.test", timeout=15_000)
    expect(page.get_by_text("Tickets go to your signed-in account")).to_be_visible()
    event.phone.fill("+2348000000000")
    event.book()
    event.order_reference()
    page.goto("/account")
    expect(page.get_by_text(test_event["title"]).first).to_be_visible()
