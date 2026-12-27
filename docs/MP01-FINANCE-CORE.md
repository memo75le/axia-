# MP01 — AXIA Finance Core V1

## Composants livrés
- `src/backend/finance/money.js` : montants en unités mineures, entiers sûrs, devise explicite.
- `src/backend/finance/accounts.js` : identifiants de comptes, devise et côté normal débit/crédit.
- `src/backend/finance/ledger.js` : écritures équilibrées, journal append-only immuable, idempotence, validation croisée du journal et du catalogue de comptes, calcul des soldes.
- `src/backend/finance/reconciliation.js` : balance de vérification multi-devises, agrégation par compte, soldes selon le côté normal, détection des dépassements.
- `src/backend/finance/wallet.js` : portefeuille relié à un compte comptable ; lecture du solde calculé depuis le journal, jamais depuis une valeur fournie par le client.
- `src/backend/finance/legacy-route-manifest.js` : inventaire des 31 routes historiques et des six prestataires cités dans le backend original, tous désactivés.
- `tests/finance-*.test.mjs` : tests automatisés des invariants du noyau, de la balance multi-devises et des limites numériques.

## Règles métier appliquées
1. Un montant est un entier strictement positif et sûr, exprimé en unités mineures.
2. La devise est un code de trois lettres majuscules.
3. Une écriture comporte au moins deux lignes et des totaux débit/crédit égaux et non nuls.
4. Une écriture ne mélange pas les devises.
5. Chaque ligne identifie un compte, un sens, un montant et une devise.
6. Le journal refuse les identifiants d'écriture et clés d'idempotence déjà utilisés.
7. L'ajout renvoie un nouveau tableau gelé ; le journal précédent n'est pas modifié.
8. Le solde est calculé selon le côté normal explicite du compte.
9. La balance de vérification conserve les totaux séparés par devise ; aucune conversion implicite n'est effectuée.
10. Les agrégations utilisent des entiers sûrs et échouent explicitement en cas de dépassement.
11. Les comptes sans mouvement restent visibles avec un solde nul.

## Exécution
- `npm run check:finance` : suite ciblée du domaine Finance (30 tests dans l'exécution locale isolée du noyau).
- `npm test` : suite complète du dépôt.

## Limites — ne pas confondre avec la production
- Le journal est en mémoire et n'est pas durable.
- Aucun endpoint HTTP, compte bancaire, prestataire, paiement, transfert, remboursement ou règlement réel n'est connecté.
- La balance de vérification interne ne constitue pas un rapprochement bancaire externe, un contrôle de clôture, un grand livre certifié ou une conformité réglementaire.
- Les règles FX, taux, arrondis, dates de valeur et devises autorisées restent à valider.

## Éléments requis pour poursuivre
- [À FOURNIR] Plan comptable AXIA approuvé et responsables de validation.
- [À FOURNIR] Export des contrats API originaux.
- [À FOURNIR] Politique de devise, précision, arrondi, conversion FX, clôture, corrections et audit.
- [ALERTE] Avant toute persistance ou opération réelle : revue sécurité, transactions atomiques, contrôles d'accès côté serveur, journal d'audit protégé, sauvegardes/restauration, rapprochement, conformité et tests de bout en bout.

## Référence héritée — KIMIA AXIA API v3
Le manifeste `src/backend/finance/legacy-route-manifest.js` conserve les 31 couples méthode/chemin déclarés dans le `main.py` FastAPI original référencé dans Notion (page « 1. Backend FastAPI », 18 décembre 2026). Les six noms de prestataires Mobile Money (MTN, Wave, Orange, Moov, Wizall, UBA) sont repris comme références, pas comme intégrations actives.

Les routes historiques couvrent auth, wallet, transferts, Mobile Money, trading, IA, investissements, DeFi, cartes, KYC, IBAN, profil, crédit et santé. Le manifeste les marque toutes `legacy-prototype` et `productionEnabled: false`.

[ALERTE] Le code historique renvoie notamment des soldes, cotations, statuts de transactions, cartes, profils KYC et conseils d'investissement statiques ou de démonstration ; il contient aussi des secrets de repli de test. Il ne doit pas être exposé tel quel. Les routes sont conservées pour traçabilité et migration, pas comme contrat de production approuvé.
