#!/usr/bin/env bash
# Restore a development backup created by ops/backup.sh. Replaces current local data.
# Usage: ops/restore.sh backups/<file>.dump [--yes]
set -euo pipefail
cd "$(dirname "$0")/.."

file="${1:?Usage: ops/restore.sh backups/<file>.dump [--yes]}"
[ -f "$file" ] || { echo "Backup not found: $file" >&2; exit 1; }

if [ "${2:-}" != "--yes" ]; then
  read -r -p "This replaces all data in the local development database. Type 'restore' to continue: " answer
  [ "$answer" = "restore" ] || { echo "Cancelled."; exit 1; }
fi

# Stop the application so no connection holds locks during the restore.
web_was_running=$(docker compose ps --status running --services | grep -cx web || true)
docker compose stop web > /dev/null

docker compose exec -T db sh -c \
  'pg_restore --clean --if-exists --no-owner --no-privileges --single-transaction \
     --role "$POSTGRES_APP_USER" --username "$POSTGRES_USER" --dbname "$POSTGRES_DB"' \
  < "$file"

if [ "$web_was_running" = "1" ]; then
  docker compose start web > /dev/null
fi
echo "Restored $file"
