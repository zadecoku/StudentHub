"""FR-PUB-01: public landing page. Also NFR-UX-01 (states) and NFR-A11Y-01 (structure)."""

import re
from html.parser import HTMLParser
from itertools import pairwise

import pytest
from django.test import override_settings
from django.urls import reverse

from apps.pages.content import ROADMAP_STEPS


@pytest.fixture
def landing_html(client):
    response = client.get(reverse("pages:landing"))
    assert response.status_code == 200
    return response.content.decode()


class _HeadingCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.levels: list[int] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if re.fullmatch(r"h[1-6]", tag):
            self.levels.append(int(tag[1]))


def test_landing_is_in_albanian(landing_html):
    assert '<html lang="sq">' in landing_html
    assert "Një komunitet." in landing_html
    assert "Më shumë mundësi." in landing_html
    assert "Nga studentët, për studentët." in landing_html


def test_landing_has_required_sections(landing_html):
    for anchor in ("platforma", "vecorite", "misioni", "ecuria"):
        assert f'id="{anchor}"' in landing_html
    for module in (
        "Biblioteka akademike",
        "Bursa dhe mundësi",
        "Komuniteti studentor",
        "Grupet e studimit",
        "Mentorimi",
        "Asistenti AI",
    ):
        assert module in landing_html


def test_mission_keeps_heading_and_core_principles(landing_html):
    assert "Arsim pa barriera" in landing_html
    for principle in (
        "Qasje falas",
        "Ndarje e dijes",
        "Mundësi të barabarta",
        "Bashkëpunim",
        "Siguri dhe privatësi",
    ):
        assert principle in landing_html


def test_landing_is_transparent_about_development(landing_html):
    assert "Regjistrimi nuk është hapur ende" in landing_html
    assert "StudentHub po merr jetë!" in landing_html
    assert "asnjë veçori nuk mund të përdoret" in landing_html


def test_platform_preview_is_labelled_as_conceptual(landing_html):
    assert 'data-testid="platform-preview"' in landing_html
    assert "Ilustrim konceptual. Këto veçori nuk janë ende të disponueshme." in landing_html


def test_landing_has_no_forms_or_data_collection(landing_html):
    assert "<form" not in landing_html
    assert "<input" not in landing_html
    assert "csrfmiddlewaretoken" not in landing_html


def test_landing_makes_no_registered_nonprofit_claim(landing_html):
    lowered = landing_html.lower()
    for claim in (
        "organizatë e regjistruar",
        "regjistruar si",
        "registered nonprofit",
        "ojf e regjistruar",
    ):
        assert claim not in lowered
    assert "Forma ligjore e organizatës" in landing_html


def test_landing_invents_no_contacts_or_figures(landing_html):
    assert "mailto:" not in landing_html
    assert "tel:" not in landing_html
    assert re.search(r"\d+\s?%", landing_html) is None, "no progress percentages"


def test_landing_loads_no_third_party_resources(landing_html):
    external = re.findall(r'(?:src|href)="(https?:)?//[^"]+"', landing_html)
    assert external == []


def test_landing_has_one_main_heading_and_skip_link(landing_html):
    assert landing_html.count("<h1") == 1
    assert 'href="#main"' in landing_html
    assert 'id="main"' in landing_html


def test_heading_levels_never_skip(landing_html):
    collector = _HeadingCollector()
    collector.feed(landing_html)
    levels = collector.levels
    assert levels[0] == 1
    for previous, current in pairwise(levels):
        assert current <= previous + 1, levels


def test_roadmap_order_is_done_then_at_most_one_active_step_then_planned():
    states = [step.state for step in ROADMAP_STEPS]
    active = [i for i, state in enumerate(states) if state in ("current", "next")]
    assert len(active) <= 1, states
    boundary = active[0] if active else states.index("planned")
    assert all(state == "done" for state in states[:boundary])
    assert all(state == "planned" for state in states[boundary + 1 :])


def test_roadmap_matches_project_status():
    # docs/PROJECT_STATUS.md: Phases 0, 1 and 1.1 complete; Phase 2 not started.
    states = [step.state for step in ROADMAP_STEPS]
    assert states[:3] == ["done", "done", "next"]
    assert "current" not in states, "no step is in progress until Phase 2 starts"


def test_roadmap_shows_completed_and_next_steps(landing_html):
    assert "Themelet e platformës dhe identiteti vizual" in landing_html
    assert landing_html.count("Përfunduar") == 2
    assert "Hapi i radhës" in landing_html
    assert "Ky hap ende nuk ka filluar." in landing_html
    assert 'aria-current="step"' not in landing_html, "nothing is in progress"


@override_settings(DESIGN_PREVIEW_ENABLED=False)
def test_design_preview_hidden_when_disabled(client):
    assert client.get(reverse("pages:design-preview")).status_code == 404


def test_design_preview_renders_components_when_enabled(client):
    response = client.get(reverse("pages:design-preview"))
    assert response.status_code == 200
    content = response.content.decode()
    for component in ("btn-primary", "alert-danger", "state-error", "spinner", "aria-invalid"):
        assert component in content
