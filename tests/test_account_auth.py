import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.xdist_group("customer_session")  # sign-out is global in Supabase
def test_customer_can_sign_in(page, customer_credentials):
    LoginPage(page).open().sign_in(**customer_credentials)
    expect(page).to_have_url(re.compile("/account$"))
    expect(page.get_by_text(customer_credentials["email"])).to_be_visible()


@pytest.mark.regression
@pytest.mark.xdist_group("customer_session")  # sign-out is global in Supabase
def test_wrong_password_shows_error(page, customer_credentials):
    login = LoginPage(page).open().sign_in(customer_credentials["email"], "WrongPassword!123")
    expect(page).to_have_url(re.compile("/account/login"))
    expect(page.get_by_role("alert").filter(has_text="match")).to_contain_text("don’t match")
    expect(login.password).to_be_visible()


@pytest.mark.regression
def test_account_requires_sign_in(page):
    page.goto("/account")
    expect(page).to_have_url(re.compile("/account/login"))


@pytest.mark.regression
@pytest.mark.xdist_group("customer_session")  # sign-out is global in Supabase
def test_sign_out_ends_session(signed_in_page):
    page = signed_in_page
    page.get_by_role("button", name="Sign out").click()
    expect(page.get_by_role("banner").get_by_role("link", name="Sign in")).to_be_visible(timeout=10_000)
    page.goto("/account")
    expect(page).to_have_url(re.compile("/account/login"))


@pytest.mark.regression
def test_password_field_is_masked(page):
    expect(LoginPage(page).open().password).to_have_attribute("type", "password")
