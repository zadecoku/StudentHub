"""Security baseline: headers, admin exposure and production safeguards (NFR-SEC-02, NFR-SEC-03)."""

import os
import subprocess
import sys
from pathlib import Path

import pytest
from django.conf import settings
from django.urls import reverse

BASE_DIR = Path(settings.BASE_DIR)

VALID_PRODUCTION_ENV = {
    "DJANGO_SETTINGS_MODULE": "config.settings.prod",
    "DJANGO_SECRET_KEY": "synthetic-value-for-production-settings-validation-0123456789",
    "DJANGO_ALLOWED_HOSTS": "studenthub.example.org",
    "DJANGO_CSRF_TRUSTED_ORIGINS": "https://studenthub.example.org",
    "POSTGRES_PASSWORD": "a-long-unique-database-password",
}


def run_with_settings(
    env_overrides: dict[str, str | None], *args: str
) -> subprocess.CompletedProcess[str]:
    env = {
        k: v for k, v in os.environ.items() if not k.startswith(("DJANGO_", "POSTGRES_PASSWORD"))
    }
    env.update(VALID_PRODUCTION_ENV)
    for key, value in env_overrides.items():
        if value is None:
            env.pop(key, None)
        else:
            env[key] = value
    command = args or ("-c", "import django; django.setup()")
    return subprocess.run(
        [sys.executable, *command],
        cwd=BASE_DIR,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_security_headers_on_public_page(client):
    response = client.get(reverse("pages:landing"))
    csp = response["Content-Security-Policy"]
    assert "default-src 'self'" in csp
    assert "script-src 'self'" in csp
    assert "'unsafe-inline'" not in csp
    assert "frame-ancestors 'none'" in csp
    assert response["X-Frame-Options"] == "DENY"
    assert response["X-Content-Type-Options"] == "nosniff"
    assert response["Referrer-Policy"] == "same-origin"
    assert response["Cross-Origin-Opener-Policy"] == "same-origin"
    assert "camera=()" in response["Permissions-Policy"]


def test_landing_sets_no_cookies(client):
    response = client.get(reverse("pages:landing"))
    assert not response.cookies


def test_admin_not_routed_outside_development(client):
    assert client.get("/admin/").status_code == 404


def test_cookie_settings_baseline():
    assert settings.SESSION_COOKIE_HTTPONLY
    assert settings.CSRF_COOKIE_HTTPONLY
    assert settings.SESSION_COOKIE_SAMESITE == "Lax"
    assert settings.CSRF_COOKIE_SAMESITE == "Lax"


def test_production_settings_load_with_valid_configuration():
    result = run_with_settings({})
    assert result.returncode == 0, result.stderr


def test_production_passes_django_deployment_checks():
    result = run_with_settings({}, "manage.py", "check", "--deploy", "--fail-level", "WARNING")
    assert result.returncode == 0, result.stdout + result.stderr


def test_production_uses_argon2_first():
    code = (
        "import django; django.setup(); from django.conf import settings; "
        "print(settings.PASSWORD_HASHERS[0])"
    )
    result = run_with_settings({}, "-c", code)
    assert result.stdout.strip().endswith("Argon2PasswordHasher"), result.stderr


@pytest.mark.parametrize(
    ("overrides", "expected_message"),
    [
        ({"DJANGO_SECRET_KEY": None}, "DJANGO_SECRET_KEY"),
        ({"DJANGO_SECRET_KEY": "too-short"}, "DJANGO_SECRET_KEY"),
        ({"DJANGO_SECRET_KEY": "dev-only-" + "x" * 60}, "DJANGO_SECRET_KEY"),
        ({"DJANGO_ALLOWED_HOSTS": None}, "DJANGO_ALLOWED_HOSTS"),
        ({"DJANGO_ALLOWED_HOSTS": "*"}, "wildcard"),
        ({"DJANGO_DEBUG": "true"}, "DJANGO_DEBUG"),
        ({"DJANGO_CSRF_TRUSTED_ORIGINS": "http://studenthub.example.org"}, "https"),
        ({"POSTGRES_PASSWORD": None}, "POSTGRES_PASSWORD"),
        ({"POSTGRES_PASSWORD": "dev-only-app-password"}, "POSTGRES_PASSWORD"),
        ({"DJANGO_ADMIN_ENABLED": "true"}, "Admin"),
    ],
)
def test_production_refuses_insecure_configuration(overrides, expected_message):
    result = run_with_settings(overrides)
    assert result.returncode != 0
    assert "ImproperlyConfigured" in result.stderr
    assert expected_message in result.stderr


def test_production_disables_development_features():
    code = (
        "import django; django.setup(); from django.conf import settings as s; "
        "print(s.DEBUG, s.ADMIN_ENABLED, s.DESIGN_PREVIEW_ENABLED, s.SESSION_COOKIE_SECURE, "
        "s.CSRF_COOKIE_SECURE, s.SECURE_SSL_REDIRECT, s.SECURE_HSTS_SECONDS)"
    )
    result = run_with_settings({}, "-c", code)
    assert result.stdout.split() == ["False", "False", "False", "True", "True", "True", "31536000"]
