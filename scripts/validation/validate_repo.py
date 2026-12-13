#!/usr/bin/env python3
"""Vérifications minimales de structure AXIA, sans dépendance externe."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = [
    "A_IMPORTS/README.md",
    "A_IMPORTS/tools/import_api_inventory.py",
    "B_BACKEND/README.md",
    "B_BACKEND/contracts/openapi.yaml",
    "B_BACKEND/services/api-gateway/server.mjs",
    "B_BACKEND/services/api-gateway/server.test.mjs",
    "B_BACKEND/services/api-gateway/Dockerfile",
    "C_FRONTEND/README.md",
    "C_FRONTEND/apps/institutional/index.html",
    "C_FRONTEND/apps/institutional/styles.css",
    "D_INFRASTRUCTURE/README.md",
    "D_INFRASTRUCTURE/adapters/vercel/README.md",
    "D_INFRASTRUCTURE/adapters/orange-cloud/README.md",
    "docs/architecture/api-governance.md",
    "docs/deployment/strategy.md",
    "docs/operations/secrets-and-environments.md",
    "docs/operations/deployment-status.md",
]
missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
if missing:
    print("Fichiers requis absents :")
    for item in missing:
        print(f" - {item}")
    sys.exit(1)

spec = (ROOT / "B_BACKEND/contracts/openapi.yaml").read_text(encoding="utf-8")
for marker in ("openapi: 3.1.0", "paths: {}", "x-axia-status: draft"):
    if marker not in spec:
        print(f"Contrat OpenAPI préparatoire invalide : marqueur absent {marker!r}")
        sys.exit(1)

print(f"AXIA structure OK — {len(REQUIRED)} fichiers requis présents.")
print("OpenAPI racine conservée en brouillon : aucun chemin métier inventé.")
