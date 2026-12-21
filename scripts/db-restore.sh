#!/usr/bin/env bash
set -Eeuo pipefail
: "${DATABASE_URL:?DATABASE_URL target is required}"
: "${BACKUP_PASSPHRASE:?BACKUP_PASSPHRASE is required}"
BACKUP_FILE="${1:?Usage: scripts/db-restore.sh path/to/backup.dump.gpg}"
command -v gpg >/dev/null || { echo "gpg is required" >&2; exit 1; }
command -v pg_restore >/dev/null || { echo "pg_restore is required" >&2; exit 1; }
[[ -f "$BACKUP_FILE" ]] || { echo "Backup file not found" >&2; exit 1; }
echo "WARNING: this restores into the DATABASE_URL target."
read -r -p "Type RESTORE to continue: " CONFIRM
[[ "$CONFIRM" == "RESTORE" ]] || { echo "Canceled."; exit 1; }
TMP_FILE="$(mktemp)"; trap 'rm -f "$TMP_FILE"' EXIT
gpg --batch --yes --pinentry-mode loopback --passphrase "$BACKUP_PASSPHRASE" --output "$TMP_FILE" --decrypt "$BACKUP_FILE"
pg_restore --clean --if-exists --no-owner --no-acl --dbname="$DATABASE_URL" "$TMP_FILE"
echo "Restore completed. Validate application behavior before using this database."
