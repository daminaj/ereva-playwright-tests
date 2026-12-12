import re

import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage


@pytest.mark.smoke
def test_home_page_loads_with_search(page):
    BasePage(page).open().expect_loaded()
    expect(page).to_have_title(re.compile("Ereva"))
    expect(page.get_by_role("textbox", name=re.compile("Search", re.I)).first).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize("link,path", [
    ("Discover", "/discover"), ("How it works", "/how-it-works"),
    ("Pricing", "/pricing"), ("For organizers", "/organizers"),
])
def test_main_navigation(page, link, path):
    BasePage(page).open()
    page.get_by_role("navigation", name="Main").get_by_role("link", name=link).click()
    expect(page).to_have_url(re.compile(re.escape(path) + "$"))
    expect(page.get_by_role("heading", level=1)).to_be_visible()


@pytest.mark.regression
def test_list_an_event_points_to_workspace(page):
    BasePage(page).open()
    href = page.get_by_role("link", name="List an event").first.get_attribute("href")
    assert "ereva-workspace" in href


@pytest.mark.regression
def test_unknown_route_shows_not_found(page, base_url):
    response = page.goto(f"{base_url}/this-page-does-not-exist-qa")
    assert response.status == 404
