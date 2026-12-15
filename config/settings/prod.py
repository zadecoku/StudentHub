"""Production. Refuses to start with missing or insecure critical settings (NFR-SEC-02).

Public deployment is not approved. These settings exist so their safeguards can be tested.
"""

from django.core.exceptions import ImproperlyConfigured

from config.env import env_bool, env_list

from .base import *

INSECURE_PREFIXES = ("dev-only", "test-only", "django-insecure", "change-me")


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ImproperlyConfigured(message)


DEBUG = False
_require(not env_bool("DJANGO_DEBUG", False), "DJANGO_DEBUG must not be enabled in production.")

_require(
    len(SECRET_KEY) >= 50
    and len(set(SECRET_KEY)) >= 5
    and not SECRET_KEY.lower().startswith(INSECURE_PREFIXES),
    "DJANGO_SECRET_KEY must be a unique random value of at least 50 characters.",
)

_require(bool(ALLOWED_HOSTS), "DJANGO_ALLOWED_HOSTS must list the production host names.")
_require("*" not in ALLOWED_HOSTS, "DJANGO_ALLOWED_HOSTS must not contain a wildcard.")

CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS")
_require(
    all(origin.startswith("https://") for origin in CSRF_TRUSTED_ORIGINS),
    "DJANGO_CSRF_TRUSTED_ORIGINS must use https://.",
)

_database_password = str(DATABASES["default"]["PASSWORD"])
_require(
    len(_database_password) >= 16 and not _database_password.lower().startswith(INSECURE_PREFIXES),
    "POSTGRES_PASSWORD must be a unique value of at least 16 characters.",
)

# Django Admin stays off until staff two-factor authentication exists (FR-ACC-09).
_require(not env_bool("DJANGO_ADMIN_ENABLED", False), "Django Admin cannot be enabled yet.")
ADMIN_ENABLED = False
DESIGN_PREVIEW_ENABLED = False

SECURE_SSL_REDIRECT = True
SECURE_REDIRECT_EXEMPT = [r"^health/"]
SECURE_HSTS_SECONDS = 31_536_000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = False
# Preloading is a hard-to-reverse browser commitment for a domain that does not exist yet.
# Reconsider during Phase 7 (docs/DEPLOYMENT.md).
SILENCED_SYSTEM_CHECKS = ["security.W021"]
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
if env_bool("DJANGO_BEHIND_TLS_PROXY", False):
    # Only trust this header when the proxy is known to set it.
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage"},
}
