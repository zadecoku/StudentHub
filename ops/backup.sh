#!/usr/bin/env bash
# Back up the local development database to backups/ (git-ignored).
# Usage: ops/backup.sh
# Development only: production backups are designed in Phase 5 (docs/DEPLOYMENT.md).
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p backups
file="backups/studenthub-$(date -u +%Y%m%dT%H%M%SZ).dump"

docker compose exec -T db sh -c \
  'pg_dump --format=custom --no-owner --no-privileges --username "$POSTGRES_USER" "$POSTGRES_DB"' \
  > "$file"

# A backup that cannot be read is not a backup.
docker compose exec -T db pg_restore --list > /dev/null < "$file"

echo "Backup written to $file ($(wc -c < "$file") bytes)"
