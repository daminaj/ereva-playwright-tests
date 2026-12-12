"""WCAG 2.2 AA scan with axe-core on key pages. Serious and critical issues fail the test."""
import pytest
from axe_playwright_python.sync_playwright import Axe

PAGES = ["/", "/events", "/account/login", "/pricing"]

# Known, triaged defects. Each is tracked in qa-leadership/docs/06-bug-reports.md.
KNOWN_ISSUES = {"color-contrast": "DEF-001"}


@pytest.mark.a11y
@pytest.mark.parametrize("path", PAGES)
def test_no_serious_accessibility_violations(page, path):
    page.goto(path)
    page.wait_for_load_state("networkidle")
    results = Axe().run(page, options={"runOnly": {"type": "tag", "values": ["wcag2a", "wcag2aa", "wcag22aa"]}})
    serious = [v for v in results.response["violations"] if v["impact"] in ("serious", "critical")]
    new = [v for v in serious if v["id"] not in KNOWN_ISSUES]
    summary = "\n".join(f"- {v['id']} ({v['impact']}): {v['help']} x{len(v['nodes'])}" for v in new)
    assert not new, f"New accessibility violations on {path}:\n{summary}"
    known = [f"{KNOWN_ISSUES[v['id']]} {v['id']} x{len(v['nodes'])}" for v in serious if v["id"] in KNOWN_ISSUES]
    if known:
        pytest.xfail("Known issues still present: " + ", ".join(known))
