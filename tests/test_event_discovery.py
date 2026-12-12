import pytest
from playwright.sync_api import expect

from pages.events_page import EventsPage


@pytest.mark.smoke
def test_events_listing_shows_cards(page):
    events = EventsPage(page).open()
    expect(events.cards.first).to_be_visible()


@pytest.mark.smoke
def test_search_finds_event_by_title(page, test_event):
    events = EventsPage(page).open().search(test_event["title"])
    events.expect_card(test_event["title"])
    expect(events.cards).to_have_count(1)


@pytest.mark.regression
def test_search_with_no_match_shows_no_cards(page):
    events = EventsPage(page).open().search("zz-no-such-event-qa-0000")
    expect(events.cards).to_have_count(0)


@pytest.mark.regression
def test_open_event_from_listing(page, test_event):
    events = EventsPage(page).open().search(test_event["title"])
    events.open_event(test_event["title"])
    expect(page.get_by_role("heading", level=1)).to_have_text(test_event["title"])


@pytest.mark.regression
def test_when_filter_is_selectable(page):
    events = EventsPage(page).open().filter_when("This month")
    expect(events.when.get_by_role("button", name="This month")).to_have_attribute("aria-pressed", "true")


@pytest.mark.regression
def test_location_filter_lists_cities(page):
    events = EventsPage(page).open()
    expect(events.location.locator("option").first).to_have_text("All locations")
