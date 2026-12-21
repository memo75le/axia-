#!/usr/bin/env bash
set -Eeuo pipefail
: "${DATABASE_URL:?DATABASE_URL is required}"
: "${BACKUP_PASSPHRASE:?BACKUP_PASSPHRASE is required}"
command -v pg_dump >/dev/null || { echo "pg_dump is required" >&2; exit 1; }
command -v gpg >/dev/null || { echo "gpg is required" >&2; exit 1; }
BACKUP_DIR="${BACKUP_DIR:-./backups}"
mkdir -p "$BACKUP_DIR"; chmod 700 "$BACKUP_DIR"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"; TMP_FILE="$(mktemp)"; OUT_FILE="$BACKUP_DIR/axia-$STAMP.dump.gpg"
trap 'rm -f "$TMP_FILE"' EXIT
pg_dump --format=custom --no-owner --no-acl "$DATABASE_URL" --file="$TMP_FILE"
gpg --batch --yes --symmetric --cipher-algo AES256 --pinentry-mode loopback --passphrase "$BACKUP_PASSPHRASE" --output "$OUT_FILE" "$TMP_FILE"
chmod 600 "$OUT_FILE"; sha256sum "$OUT_FILE" > "$OUT_FILE.sha256"; chmod 600 "$OUT_FILE.sha256"
echo "Encrypted backup created: $OUT_FILE — store it outside this repository."
