import os
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parent
try:
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
except ImportError:
    pass

from utils import factories  # noqa: E402
from utils.api_client import ErevaClient, env, sign_in  # noqa: E402


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("EREVA_STOREFRONT_URL", "https://ereva-storefront-staging.vercel.app")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1280, "height": 900}, "locale": "en-GB"}


@pytest.fixture(scope="session")
def customer_credentials():
    return {"email": env("EREVA_CUSTOMER_EMAIL"), "password": env("EREVA_CUSTOMER_PASSWORD")}


@pytest.fixture(scope="session")
def workspace_api():
    session = sign_in(env("EREVA_ORGANIZER_EMAIL"), env("EREVA_ORGANIZER_PASSWORD"))
    org = ErevaClient(session=session).get("/organizations/mine").json()[0]["id"]
    return ErevaClient(session=session, organization_id=org)


@pytest.fixture
def test_event(workspace_api):
    """Arrange through the API, act through the UI: a fresh published free event (3 seats)."""
    event = workspace_api.post("/workspace/events", json=factories.event_payload(capacity=3)).json()
    workspace_api.post(f"/workspace/events/{event['id']}/publish")
    yield event
    workspace_api.post(f"/workspace/events/{event['id']}/cancel")


@pytest.fixture
def signed_in_page(page, base_url, customer_credentials):
    from pages.login_page import LoginPage
    login = LoginPage(page).open()
    login.sign_in(**customer_credentials)
    page.wait_for_url("**/account**")
    return page
