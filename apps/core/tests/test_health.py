"""Health and readiness endpoints used by the reproducible development stack (NFR-OPS-01)."""

import pytest
from django.db import DatabaseError
from django.urls import reverse


def test_live_does_not_need_the_database(client):
    response = client.get(reverse("core:live"))
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert "no-store" in response["Cache-Control"]


@pytest.mark.django_db
def test_ready_when_database_reachable_and_migrated(client):
    response = client.get(reverse("core:ready"))
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.django_db
def test_ready_reports_database_failure_without_details(client, monkeypatch):
    def broken_cursor(*args, **kwargs):
        raise DatabaseError("connection refused to db at 10.0.0.5")

    monkeypatch.setattr("django.db.backends.base.base.BaseDatabaseWrapper.cursor", broken_cursor)
    response = client.get(reverse("core:ready"))
    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}
    assert b"10.0.0.5" not in response.content


@pytest.mark.django_db
def test_ready_reports_unapplied_migrations(client, monkeypatch):
    monkeypatch.setattr(
        "django.db.migrations.executor.MigrationExecutor.migration_plan",
        lambda self, targets: [("pending", False)],
    )
    response = client.get(reverse("core:ready"))
    assert response.status_code == 503


@pytest.mark.parametrize("name", ["core:live", "core:ready"])
def test_health_endpoints_reject_post(client, name):
    assert client.post(reverse(name)).status_code == 405


@pytest.mark.django_db
def test_database_connectivity():
    from django.db import connection

    with connection.cursor() as cursor:
        cursor.execute("SELECT current_setting('server_version_num')::int")
        (version,) = cursor.fetchone()
    assert version >= 180000, "PostgreSQL 18 is the approved baseline (ADR-015)"
