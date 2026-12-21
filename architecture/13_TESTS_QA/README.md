# 13 — TESTS_QA

**Statut : Partiel.** Tests backend unitaires, API et intégration PostgreSQL sont présents ; couverture E2E/sécurité/charge non réalisée.

## Chemins existants dans le dépôt

- [`backend/tests/test_api.py`](../../backend/tests/test_api.py)
- [`backend/tests/test_authorization.py`](../../backend/tests/test_authorization.py)
- [`backend/tests/test_db_integration.py`](../../backend/tests/test_db_integration.py)
- [`backend/tests/test_kernel.py`](../../backend/tests/test_kernel.py)
- [`backend/tests/test_memory_events.py`](../../backend/tests/test_memory_events.py)
- [`backend/tests/test_lab_api.py`](../../backend/tests/test_lab_api.py)
- [`.github/workflows/backend-tests.yml`](../../.github/workflows/backend-tests.yml)

## Modules

- [`unitaires/`](./unitaires/README.md)
- [`integration/`](./integration/README.md)
- [`E2E/`](./E2E/README.md)
- [`securite/`](./securite/README.md)
- [`charge/`](./charge/README.md)
