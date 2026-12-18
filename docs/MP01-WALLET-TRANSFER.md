# MP01 Finance — transfert interne de portefeuille

## Référence et rattachement

Ce module transforme une capacité déjà présente dans le prototype original en logique métier vérifiable :

- Route source conservée comme référence : `POST /api/transfer/send` (API FastAPI KIMIA AXIA v3).
- Route de consultation associée : `GET /api/transfer/history`.
- Portefeuille source : `GET /api/wallet/balance`.
- Le prototype d'origine chiffre une chaîne de transaction puis renvoie un statut `PROCESSING`, mais ne persiste pas l'opération et ne réalise aucun mouvement comptable.
- Le présent service ne remplace pas cette API héritée et n'active aucune route HTTP. Il fournit le noyau métier qui devra être appelé par un adaptateur serveur validé.

## Arborescence technique

```text
src/backend/finance/
├── money.js             # montants entiers en unités mineures
├── accounts.js          # comptes et côté normal
├── ledger.js            # écritures, journal, idempotence, validation
├── wallet.js            # projection de solde depuis le journal
├── transfers.js         # transfert interne wallet → wallet
├── reconciliation.js    # balance de vérification
└── legacy-route-manifest.js
tests/
├── finance-money.test.mjs
├── finance-accounts.test.mjs
├── finance-ledger.test.mjs
├── finance-wallet.test.mjs
├── finance-reconciliation.test.mjs
└── finance-transfers.test.mjs
```

## Algorithme du transfert

1. Vérifier les collections et le montant entier strictement positif.
2. Refuser un transfert vers le même compte.
3. Valider le journal existant contre le catalogue de comptes.
4. Résoudre les deux comptes et vérifier la devise commune.
5. Exiger des comptes de portefeuille à solde normal créditeur (comptes de passif client).
6. Construire et valider l'écriture candidate avant toute décision d'idempotence.
7. Si la clé d'idempotence existe déjà :
   - même compte source, compte destination, montant et devise : retourner l'écriture existante sans en ajouter une ;
   - opération différente : refuser la réutilisation de la clé.
8. Calculer le solde disponible du portefeuille source à partir du journal.
9. Refuser si le solde disponible est insuffisant.
10. Construire une écriture équilibrée : débit du portefeuille source, crédit du portefeuille destination.
11. Ajouter l'écriture sans mutation, puis revalider le journal complet.

## Invariants

- Aucun flottant monétaire : montants en unités mineures entières.
- Une écriture équilibrée, dans une devise unique.
- Aucun découvert implicite.
- Aucun transfert entre devises : le change est hors périmètre et exige un contrat FX explicite.
- Les comptes de portefeuille sont créditeurs par convention comptable.
- Une même clé d'idempotence ne peut créer deux mouvements.
- Une erreur laisse le journal d'entrée inchangé.
- Le solde n'est jamais fourni par le client : il est calculé depuis le grand livre.

## Frontière de sécurité et de persistance

`postWalletTransfer` est une fonction de domaine pure. Elle ne prouve pas à elle seule l'autorisation du demandeur à débiter le portefeuille. L'adaptateur backend devra vérifier l'identité, la propriété du portefeuille, les limites, l'état KYC et les politiques de risque avant l'appel.

Le résultat doit être persisté dans une transaction de base de données atomique. En base, une contrainte unique sur la clé d'idempotence, un verrouillage ou une stratégie de concurrence équivalente doit empêcher deux requêtes concurrentes de dépenser le même solde. Le journal actuel reste en mémoire : ce module ne prétend donc pas fournir une garantie de paiement durable ou de règlement réel.

Aucun fournisseur Mobile Money, banque, carte, blockchain ou système de compensation n'est connecté. Le transfert est uniquement interne au grand livre AXIA et reste hors production.

## Vérifications

Tests ciblés couvrant écriture équilibrée, soldes recalculés, fonds insuffisants, rejeu idempotent, réutilisation conflictuelle de clé, auto-transfert, compte inconnu, devise incohérente, type de compte non admissible, journal corrompu et collision d'identifiant.

L'état CI doit être vérifié sur le commit qui contient effectivement ces fichiers ; un résultat antérieur ne valide pas automatiquement cette version.
