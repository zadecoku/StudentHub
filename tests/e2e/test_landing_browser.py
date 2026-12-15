"""Browser checks for the landing page: FR-PUB-01, NFR-UX-01, NFR-A11Y-01, NFR-PRV-02.

Automated checks find some accessibility problems; they do not prove WCAG conformance.
"""

import pytest
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, ViewportSize, expect

pytestmark = pytest.mark.e2e

MOBILE: ViewportSize = {"width": 375, "height": 812}
DESKTOP: ViewportSize = {"width": 1280, "height": 900}
# Widths reviewed in Phase 1.1.
REVIEW_WIDTHS = [320, 375, 390, 768, 1024, 1440, 1920]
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


@pytest.mark.parametrize("width", REVIEW_WIDTHS)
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


@pytest.mark.parametrize(
    "viewport",
    [{"width": 320, "height": 800}, MOBILE, DESKTOP, {"width": 1920, "height": 1080}],
    ids=["320", "mobile", "desktop", "1920"],
)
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


def test_active_section_is_marked_in_navigation(page: Page, live_server):
    page.set_viewport_size(DESKTOP)
    page.goto(live_server.url)
    nav = page.get_by_role("navigation", name="Navigimi kryesor")
    page.evaluate("document.getElementById('misioni').scrollIntoView()")
    expect(nav.get_by_role("link", name="Misioni")).to_have_attribute("aria-current", "location")
    expect(nav.locator("[aria-current]")).to_have_count(1)

    page.evaluate("document.getElementById('ecuria').scrollIntoView()")
    expect(nav.get_by_role("link", name="Ecuria")).to_have_attribute("aria-current", "location")
    expect(nav.get_by_role("link", name="Misioni")).not_to_have_attribute(
        "aria-current", "location"
    )


@pytest.mark.parametrize("viewport", [MOBILE, DESKTOP], ids=["mobile", "desktop"])
def test_section_heading_is_not_hidden_under_sticky_header(
    page: Page, live_server, viewport: ViewportSize
):
    page.set_viewport_size(viewport)
    page.emulate_media(reduced_motion="reduce")
    page.goto(f"{live_server.url}/#misioni")
    header_bottom = page.locator("header.site-header").evaluate(
        "e => e.getBoundingClientRect().bottom"
    )
    eyebrow_top = page.locator("#misioni .eyebrow").evaluate("e => e.getBoundingClientRect().top")
    assert eyebrow_top >= header_bottom, (eyebrow_top, header_bottom)


def test_smooth_scrolling_respects_reduced_motion(page: Page, live_server):
    page.emulate_media(reduced_motion="reduce")
    page.goto(live_server.url)
    assert page.evaluate("getComputedStyle(document.documentElement).scrollBehavior") == "auto"
    page.emulate_media(reduced_motion="no-preference")
    assert page.evaluate("getComputedStyle(document.documentElement).scrollBehavior") == "smooth"


def test_mobile_navigation_closes_on_outside_click(page: Page, live_server):
    page.set_viewport_size(MOBILE)
    page.goto(live_server.url)
    toggle = page.get_by_role("button", name="Menyja")
    toggle.click()
    expect(toggle).to_have_attribute("aria-expanded", "true")
    page.mouse.click(MOBILE["width"] // 2, MOBILE["height"] - 40)
    expect(toggle).to_have_attribute("aria-expanded", "false")


@pytest.mark.parametrize("width", [320, 390])
def test_header_fits_on_one_row_on_small_phones(page: Page, live_server, width: int):
    page.set_viewport_size({"width": width, "height": 800})
    page.goto(live_server.url)
    height = page.locator("header.site-header").evaluate("e => e.getBoundingClientRect().height")
    assert height <= 72, f"header is {height}px tall at {width}px"


def test_touch_targets_are_at_least_44px_on_mobile(page: Page, live_server):
    page.set_viewport_size(MOBILE)
    page.goto(live_server.url)
    page.get_by_role("button", name="Menyja").click()
    small = page.evaluate(
        """() => Array.from(document.querySelectorAll('a[href], button'))
            .filter(e => e.offsetParent !== null && !e.classList.contains('skip-link'))
            .map(e => [e.textContent.trim(), e.getBoundingClientRect().height])
            .filter(([, h]) => h < 44)"""
    )
    assert small == []


@pytest.mark.parametrize("viewport", [MOBILE, DESKTOP], ids=["mobile", "desktop"])
def test_platform_preview_is_visible_and_captioned(page: Page, live_server, viewport):
    page.set_viewport_size(viewport)
    page.goto(live_server.url)
    preview = page.get_by_test_id("platform-preview")
    expect(preview).to_be_visible()
    expect(preview.locator("figcaption")).to_have_text(
        "Ilustrim konceptual. Këto veçori nuk janë ende të disponueshme."
    )


@pytest.mark.parametrize("width", [320, 1440])
def test_text_spacing_override_causes_no_overflow(browser, live_server, width: int):
    """WCAG 1.4.12: content adapts to increased line, letter, word and paragraph spacing.

    User style sheets are not subject to the page's content security policy, so this
    context bypasses it to inject the override, as a user's extension would.
    """
    context = browser.new_context(viewport={"width": width, "height": 900}, bypass_csp=True)
    page = context.new_page()
    page.goto(live_server.url)
    page.add_style_tag(
        content="* { line-height: 1.5 !important; letter-spacing: 0.12em !important;"
        " word-spacing: 0.16em !important; } p { margin-bottom: 2em !important; }"
    )
    overflow = page.evaluate(
        "document.documentElement.scrollWidth - document.documentElement.clientWidth"
    )
    context.close()
    assert overflow <= 0, f"{overflow}px horizontal overflow at {width}px"
