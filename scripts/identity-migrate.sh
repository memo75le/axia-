#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
: "${DATABASE_URL:?DATABASE_URL must point to the AXIA PostgreSQL database}"

psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f "$ROOT_DIR/database/migrations/0003_customer_identity.sql"
printf '%s\n' "AXIA customer identity migration 0003 applied."
