"""Custom error pages render in Albanian without exposing details (NFR-UX-01, NFR-I18N-01)."""

from django.template.loader import render_to_string
from django.test import override_settings


def test_404_page_is_custom_and_albanian(client):
    response = client.get("/kjo-faqe-nuk-ekziston/")
    assert response.status_code == 404
    content = response.content.decode()
    assert "Faqja nuk u gjet" in content
    assert 'lang="sq"' in content


def test_500_template_renders_without_request_context():
    html = render_to_string("500.html")
    assert "Diçka shkoi keq" in html
    assert "Traceback" not in html


@override_settings(DEBUG=False)
def test_csrf_failure_uses_custom_page(client):
    csrf_client = client.__class__(enforce_csrf_checks=True)
    response = csrf_client.post("/")
    assert response.status_code == 403
    assert "Formulari ka skaduar" in response.content.decode()


def test_other_error_templates_render():
    assert "Qasja nuk lejohet" in render_to_string("403.html")
    assert "Kërkesë e pavlefshme" in render_to_string("400.html")
