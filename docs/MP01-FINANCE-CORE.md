# MP01 — AXIA Finance Core V1

## Composants livrés
- `src/backend/finance/money.js` : montants en unités mineures, entiers sûrs, devise explicite.
- `src/backend/finance/accounts.js` : identifiants de comptes, devise et côté normal débit/crédit.
- `src/backend/finance/ledger.js` : écritures équilibrées, journal append-only immuable, idempotence et calcul des soldes.
- `tests/finance-*.test.mjs` : tests automatisés des invariants du noyau.

## Règles métier appliquées
1. Un montant est un entier strictement positif et sûr, exprimé en unités mineures.
2. La devise est un code de trois lettres majuscules.
3. Une écriture comporte au moins deux lignes et des totaux débit/crédit égaux et non nuls.
4. Une écriture ne mélange pas les devises.
5. Chaque ligne identifie un compte, un sens, un montant et une devise.
6. Le journal refuse les identifiants d'écriture et clés d'idempotence déjà utilisés.
7. L'ajout renvoie un nouveau tableau gelé ; le journal précédent n'est pas modifié.
8. Le solde est calculé selon le côté normal explicite du compte.

## Exécution
- `npm run check:finance` : suite ciblée du domaine Finance.
- `npm test` : suite complète du dépôt.

## Limites — ne pas confondre avec la production
- Le journal est en mémoire et n'est pas durable.
- Aucun endpoint HTTP, compte bancaire, prestataire, paiement, transfert, remboursement ou règlement réel n'est connecté.
- Ce noyau ne fournit pas d'authentification, de rapprochement bancaire, de contrôle de clôture, de grand livre certifié ou de conformité.
- Les règles FX, taux, arrondis, dates de valeur et devises autorisées restent à valider.

## Éléments requis pour poursuivre
- [À FOURNIR] Plan comptable AXIA approuvé et responsables de validation.
- [À FOURNIR] Export des contrats API originaux.
- [À FOURNIR] Politique de devise, précision, arrondi, conversion FX, clôture, corrections et audit.
- [ALERTE] Avant toute persistance ou opération réelle : revue sécurité, transactions atomiques, contrôles d'accès côté serveur, journal d'audit protégé, sauvegardes/restauration, rapprochement, conformité et tests de bout en bout.
