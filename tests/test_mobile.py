import pytest
from playwright.sync_api import expect


@pytest.fixture
def mobile(browser):
    context = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    yield context.new_page()
    context.close()


@pytest.mark.mobile
def test_mobile_menu_reveals_navigation(mobile, base_url):
    mobile.goto(base_url)
    mobile.get_by_role("button", name="Menu").click()
    expect(mobile.get_by_role("navigation", name="Mobile").get_by_role("link", name="Discover")).to_be_visible()


@pytest.mark.mobile
def test_no_horizontal_scroll_on_mobile(mobile, base_url):
    for path in ["/", "/events", "/account/login"]:
        mobile.goto(base_url + path)
        overflow = mobile.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        assert overflow <= 1, f"{path} scrolls sideways by {overflow}px"
