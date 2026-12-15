"""Custom user model foundation (Phase 1). Synthetic data only (NFR-PRV-03)."""

import pytest
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction

User = get_user_model()
PASSWORD = "correct-horse-battery-staple-42"  # gitleaks:allow (synthetic test value)


def test_auth_user_model_is_custom():
    assert settings.AUTH_USER_MODEL == "accounts.User"
    assert User.USERNAME_FIELD == "email"
    assert not hasattr(User, "username")


@pytest.mark.django_db
def test_create_user_hashes_password_and_normalises_domain():
    user = User.objects.create_user(email="Ana.Shembull@EXAMPLE.com", password=PASSWORD)
    assert user.email == "Ana.Shembull@example.com"
    assert user.password != PASSWORD
    assert user.check_password(PASSWORD)
    assert user.is_active
    assert not user.is_staff
    assert not user.is_superuser
    assert user.public_id is not None


@pytest.mark.django_db
def test_email_is_unique_ignoring_case():
    User.objects.create_user(email="student@example.com", password=PASSWORD)
    with pytest.raises((IntegrityError, ValidationError)), transaction.atomic():
        User.objects.create_user(email="STUDENT@example.com", password=PASSWORD)


@pytest.mark.django_db
def test_database_enforces_case_insensitive_uniqueness():
    User.objects.create_user(email="student@example.com", password=PASSWORD)
    duplicate = User(email="Student@example.com")
    duplicate.set_password(PASSWORD)
    with pytest.raises(IntegrityError), transaction.atomic():
        duplicate.save()


@pytest.mark.django_db
def test_email_required():
    with pytest.raises(ValueError, match="email"):
        User.objects.create_user(email="", password=PASSWORD)


@pytest.mark.django_db
def test_create_superuser_sets_flags():
    admin = User.objects.create_superuser(email="admin@example.com", password=PASSWORD)
    assert admin.is_staff
    assert admin.is_superuser


@pytest.mark.django_db
def test_create_superuser_rejects_non_staff():
    with pytest.raises(ValueError, match="superuser"):
        User.objects.create_superuser(email="admin@example.com", password=PASSWORD, is_staff=False)


@pytest.mark.django_db
def test_login_lookup_ignores_case():
    User.objects.create_user(email="student@example.com", password=PASSWORD)
    assert User.objects.get_by_natural_key("STUDENT@EXAMPLE.COM").email == "student@example.com"


def test_string_representation_does_not_expose_email():
    user = User(email="private@example.com")
    assert "private@example.com" not in str(user)


def test_no_phase_two_fields_yet():
    """Verification, profiles and roles belong to Phase 2 and must not appear early."""
    field_names = {field.name for field in User._meta.get_fields()}
    assert not {"university", "verified", "is_verified", "profile", "date_of_birth"} & field_names
