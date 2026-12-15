"""Browser checks for the landing page: FR-PUB-01, NFR-UX-01, NFR-A11Y-01, NFR-PRV-02.

Automated checks find some accessibility problems; they do not prove WCAG conformance.
"""

import pytest
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, ViewportSize, expect

pytestmark = pytest.mark.e2e

MOBILE: ViewportSize = {"width": 375, "height": 812}
DESKTOP: ViewportSize = {"width": 1280, "height": 900}
WCAG_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]


def test_landing_loads_with_brand_and_headline(page: Page, live_server):
    page.goto(live_server.url)
    expect(page).to_have_title("StudentHub · Një komunitet. Më shumë mundësi.")
    expect(page.get_by_role("heading", level=1)).to_have_text("Një komunitet. Më shumë mundësi.")
    expect(page.locator("html")).to_have_attribute("lang", "sq")


def test_stylesheet_and_fonts_load(page: Page, live_server):
    page.goto(live_server.url)
    page.evaluate("document.fonts.ready")
    heading_font = page.get_by_role("heading", level=1).evaluate(
        "e => getComputedStyle(e).fontFamily"
    )
    assert "Plus Jakarta Sans" in heading_font
    assert page.evaluate("document.fonts.check('16px Inter')")


def test_no_requests_leave_the_site(page: Page, live_server):
    requests: list[str] = []
    page.on("request", lambda request: requests.append(request.url))
    page.goto(live_server.url)
    page.wait_for_load_state("networkidle")
    assert requests, "expected the page to load assets"
    assert all(url.startswith(live_server.url) for url in requests), requests


def test_no_cookies_are_set(page: Page, live_server):
    page.goto(live_server.url)
    assert page.context.cookies() == []


@pytest.mark.parametrize("width", [320, 375, 768, 1024, 1440])
def test_no_horizontal_scrolling(page: Page, live_server, width: int):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(live_server.url)
    overflow = page.evaluate(
        "document.documentElement.scrollWidth - document.documentElement.clientWidth"
    )
    assert overflow <= 0, f"{overflow}px horizontal overflow at {width}px"


def test_mobile_navigation_opens_and_closes(page: Page, live_server):
    page.set_viewport_size(MOBILE)
    page.goto(live_server.url)
    toggle = page.get_by_role("button", name="Menyja")
    menu_link = page.get_by_role("navigation", name="Navigimi kryesor").get_by_role(
        "link", name="Misioni"
    )

    expect(toggle).to_be_visible()
    expect(toggle).to_have_attribute("aria-expanded", "false")
    expect(menu_link).to_be_hidden()

    toggle.click()
    expect(toggle).to_have_attribute("aria-expanded", "true")
    expect(menu_link).to_be_visible()

    page.keyboard.press("Escape")
    expect(toggle).to_have_attribute("aria-expanded", "false")
    expect(menu_link).to_be_hidden()
    expect(toggle).to_be_focused()


def test_mobile_navigation_link_closes_menu(page: Page, live_server):
    page.set_viewport_size(MOBILE)
    page.goto(live_server.url)
    toggle = page.get_by_role("button", name="Menyja")
    toggle.click()
    page.get_by_role("navigation", name="Navigimi kryesor").get_by_role(
        "link", name="Veçoritë"
    ).click()
    expect(toggle).to_have_attribute("aria-expanded", "false")
    expect(page).to_have_url(f"{live_server.url}/#vecorite")


def test_desktop_navigation_visible_without_toggle(page: Page, live_server):
    page.set_viewport_size({"width": 1280, "height": 800})
    page.goto(live_server.url)
    expect(page.get_by_role("button", name="Menyja")).to_be_hidden()
    expect(
        page.get_by_role("navigation", name="Navigimi kryesor").get_by_role("link", name="Misioni")
    ).to_be_visible()


def test_navigation_works_without_javascript(browser, live_server):
    context = browser.new_context(java_script_enabled=False, viewport=MOBILE)
    page = context.new_page()
    page.goto(live_server.url)
    nav = page.get_by_role("navigation", name="Navigimi kryesor")
    expect(nav.get_by_role("link", name="Misioni")).to_be_visible()
    expect(page.get_by_role("button", name="Menyja")).to_be_hidden()
    context.close()


def test_skip_link_is_first_and_moves_focus(page: Page, live_server):
    page.goto(live_server.url)
    page.keyboard.press("Tab")
    skip = page.get_by_role("link", name="Kalo te përmbajtja kryesore")
    expect(skip).to_be_focused()
    expect(skip).to_be_in_viewport()
    page.keyboard.press("Enter")
    expect(page.locator("#main")).to_be_focused()


def test_keyboard_focus_is_visible(page: Page, live_server):
    page.goto(live_server.url)
    cta = page.get_by_role("link", name="Shiko çfarë po ndërtojmë")
    cta.focus()
    outline = cta.evaluate(
        "e => [getComputedStyle(e).outlineStyle, getComputedStyle(e).outlineWidth]"
    )
    style, width = outline
    assert style != "none", outline
    assert width != "0px", outline


def test_every_interactive_element_is_reachable_by_keyboard(page: Page, live_server):
    page.goto(live_server.url)
    expected = page.evaluate(
        "Array.from(document.querySelectorAll('a[href], button'))"
        ".filter(e => e.offsetParent !== null).length"
    )
    seen = set()
    for _ in range(expected + 5):
        page.keyboard.press("Tab")
        seen.add(page.evaluate("document.activeElement.outerHTML"))
    assert len(seen) >= expected


@pytest.mark.parametrize("viewport", [MOBILE, DESKTOP], ids=["mobile", "desktop"])
def test_automated_accessibility_scan(page: Page, live_server, viewport: ViewportSize):
    page.set_viewport_size(viewport)
    page.goto(live_server.url)
    results = Axe().run(page, options={"runOnly": {"type": "tag", "values": WCAG_TAGS}})
    assert results.violations_count == 0, results.generate_report()


def test_error_page_accessibility(page: Page, live_server):
    page.goto(f"{live_server.url}/nuk-ekziston/")
    expect(page.get_by_role("heading", level=1)).to_have_text("Faqja nuk u gjet")
    results = Axe().run(page, options={"runOnly": {"type": "tag", "values": WCAG_TAGS}})
    assert results.violations_count == 0, results.generate_report()


def test_design_preview_accessibility(page: Page, live_server):
    page.goto(f"{live_server.url}/design/")
    results = Axe().run(page, options={"runOnly": {"type": "tag", "values": WCAG_TAGS}})
    assert results.violations_count == 0, results.generate_report()
