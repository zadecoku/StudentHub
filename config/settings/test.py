"""Automated tests. Uses the same PostgreSQL engine as other environments."""

import os

os.environ.setdefault("DJANGO_SECRET_KEY", "test-only-secret-key-not-used-outside-automated-tests")

from .base import *

DEBUG = False
ALLOWED_HOSTS = ["testserver", "localhost", "127.0.0.1"]
ADMIN_ENABLED = False
DESIGN_PREVIEW_ENABLED = True

# A fast hasher keeps tests quick. Production hashing is checked in the settings tests.
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
