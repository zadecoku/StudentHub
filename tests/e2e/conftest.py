"""Browser tests. Run with `pytest -m e2e` in an environment with Playwright browsers."""

import os
from pathlib import Path

import pytest
from django.conf import settings

# Playwright's synchronous API runs an event loop in the test thread; the live server's
# database access happens in its own thread, so Django's async guard does not apply here.
os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "true")


@pytest.fixture(scope="session", autouse=True)
def _require_built_stylesheet() -> None:
    stylesheet = Path(settings.BASE_DIR) / "static" / "css" / "app.css"
    if not stylesheet.exists():
        pytest.fail(
            "Build the stylesheet first: tailwindcss -i assets/css/app.css -o static/css/app.css"
        )
