"""Local development. Synthetic data only (NFR-PRV-03)."""

from .base import *

DEBUG = True
ALLOWED_HOSTS = ALLOWED_HOSTS or ["localhost", "127.0.0.1"]
ADMIN_ENABLED = True
DESIGN_PREVIEW_ENABLED = True
