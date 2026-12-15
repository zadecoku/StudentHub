"""Checks used by the readiness endpoint."""

import logging

from django.db import DEFAULT_DB_ALIAS, DatabaseError, connections
from django.db.migrations.executor import MigrationExecutor

logger = logging.getLogger(__name__)


def database_is_ready() -> bool:
    """Return True when the database answers and every migration is applied."""
    connection = connections[DEFAULT_DB_ALIAS]
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        executor = MigrationExecutor(connection)
        pending = executor.migration_plan(executor.loader.graph.leaf_nodes())
    except DatabaseError:
        logger.warning("Readiness check failed: database unavailable.")
        return False
    if pending:
        logger.warning("Readiness check failed: %d unapplied migrations.", len(pending))
        return False
    return True
