# Ereva Storefront — Playwright (Python) UI Suite

![UI tests](https://github.com/daminaj/ereva-playwright-tests/actions/workflows/ui-tests.yml/badge.svg)

End-to-end tests for the **Ereva** storefront (Next.js): discovering events, booking free tickets, signing in and finding the ticket in your account. Runs on Chromium, Firefox and WebKit.

| | |
|---|---|
| **Stack** | Playwright for Python, pytest-playwright, pytest-xdist, axe-core, Allure |
| **Coverage** | 32 tests: booking, discovery, auth, accessibility (WCAG 2.2 AA), mobile |
| **Found** | [DEF-001](https://github.com/daminaj/qa-leadership/blob/main/docs/06-bug-reports-and-triage.md#def-001--colour-contrast-below-wcag-22-aa-on-key-pages): colour contrast below AA on 4 pages |
| **CI** | PR: smoke on Chromium. Main/nightly: full suite × 3 browsers, Allure report on GitHub Pages |

## Highlights
- **Page Object Model** with accessible locators (`get_by_role`, `get_by_label`), so tests read like user actions and survive CSS changes.
- **API-backed fixtures**: every booking test creates a fresh event with 3 seats through the API, then drives the UI. No shared data, no ordering assumptions.
- **Parallel and stable**: 4 workers with `xdist`. Supabase sign-out is global, so session tests share one `xdist_group`. That took the flaky rate from 3% to 0 without leaning on retries.
- **Accessibility gate**: axe-core runs on key pages. Known issues are tracked by defect ID and reported as xfail; any *new* serious violation fails the build.
- **Debuggable failures**: trace, screenshot and video kept on failure.

## Run it
```bash
pip install -r requirements.txt && playwright install
cp .env.example .env
pytest -m smoke                       # quick check
pytest -n 4 --browser firefox         # full suite, parallel
pytest --headed --slowmo 300 -k booking
```

## Structure
```
pages/       Page objects (events list, event page, login, account)
tests/       booking, discovery, auth, accessibility, mobile
utils/       API client + data factories + cleanup
conftest.py  fixtures (test_event, signed_in_page)
```

Part of [Damilola Najeem's QA portfolio](https://daminaj.github.io).
