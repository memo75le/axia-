# MP01 — Tests

Tests unitaires, intégration et contrats pour AXIA Finance.

## Responsabilités
- Cas nominaux, limites et erreurs.
- Tests de permissions et isolation.
- Données synthétiques uniquement.

## État
**Tests du noyau disponibles.** Le test principal du ledger est [`backend/tests/test_mp01_wallet.py`](../../../backend/tests/test_mp01_wallet.py).

L'interface locale [`../web/index.html`](../web/index.html) est vérifiée par le test Node [`tests/mp01-platform-slice.test.mjs`](../../../tests/mp01-platform-slice.test.mjs). Aucun test ne revendique une opération financière réelle.

## Fiche plateforme

Fiche plateforme : [MP01 — AXIA Finance](../README.md).
