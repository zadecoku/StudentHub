"""NFR-I18N-01: Albanian interface text is complete."""

import importlib.util
from pathlib import Path

from django.conf import settings
from django.utils import translation

BASE_DIR = Path(settings.BASE_DIR)


def _load_checker():
    spec = importlib.util.spec_from_file_location(
        "check_translations", BASE_DIR / "ops" / "check_translations.py"
    )
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_albanian_catalogue_has_no_missing_or_fuzzy_entries():
    checker = _load_checker()
    assert checker.find_problems(BASE_DIR / "locale" / "sq" / "LC_MESSAGES" / "django.po") == []


def test_albanian_is_the_default_language():
    assert settings.LANGUAGE_CODE == "sq"
    assert translation.get_language() == "sq"
