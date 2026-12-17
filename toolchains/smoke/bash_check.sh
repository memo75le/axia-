#!/usr/bin/env bash
set -euo pipefail
code="MP01"
if [[ "$code" =~ ^MP[0-9]{2}$ ]]; then
  printf 'Bash: %s engineering-only=true\n' "$code"
else
  exit 1
fi
