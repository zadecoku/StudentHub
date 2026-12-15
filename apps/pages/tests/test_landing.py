"""FR-PUB-01: public landing page."""

import re

import pytest
from django.test import override_settings
from django.urls import reverse


@pytest.fixture
def landing_html(client):
    response = client.get(reverse("pages:landing"))
    assert response.status_code == 200
    return response.content.decode()


def test_landing_is_in_albanian(landing_html):
    assert '<html lang="sq">' in landing_html
    assert "Një komunitet. Më shumë mundësi." in landing_html
    assert "Nga studentët, për studentët." in landing_html


def test_landing_has_required_sections(landing_html):
    for anchor in ("platforma", "vecorite", "misioni", "ecuria"):
        assert f'id="{anchor}"' in landing_html
    for module in (
        "Biblioteka Akademike",
        "Bursa dhe Mundësi",
        "Komuniteti Studentor",
        "Grupet e Studimit",
        "Mentorimi",
        "Asistenti AI",
    ):
        assert module in landing_html


def test_landing_states_that_nothing_is_available(landing_html):
    assert "Regjistrimi nuk është hapur ende" in landing_html
    assert "Asnjë nga këto veçori nuk mund të përdoret ende" in landing_html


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


def test_landing_loads_no_third_party_resources(landing_html):
    external = re.findall(r'(?:src|href)="(https?:)?//[^"]+"', landing_html)
    assert external == []


def test_landing_has_one_main_heading_and_skip_link(landing_html):
    assert landing_html.count("<h1") == 1
    assert 'href="#main"' in landing_html
    assert 'id="main"' in landing_html


@override_settings(DESIGN_PREVIEW_ENABLED=False)
def test_design_preview_hidden_when_disabled(client):
    assert client.get(reverse("pages:design-preview")).status_code == 404


def test_design_preview_renders_components_when_enabled(client):
    response = client.get(reverse("pages:design-preview"))
    assert response.status_code == 200
    content = response.content.decode()
    for component in ("btn-primary", "alert-danger", "state-error", "spinner", "aria-invalid"):
        assert component in content
