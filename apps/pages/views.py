from typing import Any

from django import forms
from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView

from apps.pages.content import PLANNED_MODULES, ROADMAP_STEPS


class LandingView(TemplateView):
    template_name = "pages/landing.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["first_version_modules"] = [
            m for m in PLANNED_MODULES if m.stage == "first_version"
        ]
        context["later_modules"] = [m for m in PLANNED_MODULES if m.stage == "later"]
        context["roadmap_steps"] = ROADMAP_STEPS
        return context


class _PreviewForm(forms.Form):
    """Synthetic form used only to display field states in the design preview."""

    title = forms.CharField(
        label="Title",
        help_text="Help text is connected to the input.",
        widget=forms.TextInput(attrs={"class": "input"}),
    )
    note = forms.CharField(
        label="Optional note",
        required=False,
        widget=forms.TextInput(attrs={"class": "input", "placeholder": "Placeholder"}),
    )


def design_preview(request: HttpRequest) -> HttpResponse:
    """Developer-only catalogue of components. Never enabled in production."""
    if not settings.DESIGN_PREVIEW_ENABLED:
        raise Http404
    invalid_form = _PreviewForm(data={"invalid-title": ""}, prefix="invalid")
    invalid_form.is_valid()
    context = {"empty_form": _PreviewForm(prefix="empty"), "invalid_form": invalid_form}
    return render(request, "pages/design_preview.html", context)
