# MP01 — Architecture technique et algorithmes V1

## 1. Arborescence du domaine

```text
src/backend/finance/
├── money.js                  # représentation monétaire exacte
├── accounts.js               # identité et règles de compte
├── ledger.js                 # écritures, journal, validation et soldes
├── wallet.js                 # projection portefeuille depuis le grand livre
├── legacy-route-manifest.js  # inventaire API historique, non activé
└── reconciliation.js         # balance de vérification multi-devises

tests/
├── finance-money.test.mjs
├── finance-accounts.test.mjs
├── finance-ledger.test.mjs
├── finance-wallet.test.mjs
└── finance-legacy-routes.test.mjs
```

Cette arborescence est le noyau MP01 V1 déjà présent, enrichi par la validation croisée du journal et du catalogue de comptes. Elle ne prétend pas remplacer l'arborescence complète U-ARCH/UOS : elle constitue le sous-arbre métier Finance.

## 2. Responsabilités et frontières

| Module | Responsabilité | Interdit |
|---|---|---|
| money | montants entiers en unités mineures + devise | calcul monétaire en flottants |
| accounts | identifiant, devise, côté normal | créer implicitement un compte |
| ledger | partie double, idempotence, intégrité du journal | accepter une écriture déséquilibrée |
| wallet | lecture du solde depuis le ledger | stocker ou accepter un solde client |
| legacy-route-manifest | traçabilité des contrats historiques | exposer une route legacy |

Le grand livre MP01 est l'unique source de vérité des soldes financiers AXIA. Les autres plateformes consomment des services autorisés ; elles ne créent pas de portefeuille comptable parallèle.

## 3. Algorithmes V1

### A. Construction monétaire
1. Vérifier que `amountMinor` est un entier sûr strictement positif.
2. Vérifier le code devise de trois lettres majuscules.
3. Construire un objet immuable.
4. Rejeter toute valeur invalide avant calcul.

### B. Création d'une écriture
1. Valider identifiant, clé d'idempotence, description et date.
2. Exiger au moins deux lignes.
3. Valider compte, sens, montant et devise sur chaque ligne.
4. Interdire le mélange de devises dans une écriture.
5. Additionner débits et crédits avec détection de dépassement d'entier sûr.
6. Exiger des totaux égaux et non nuls.
7. Retourner une écriture immuable.

### C. Ajout au journal
1. Revalider toutes les écritures déjà présentes.
2. Détecter les identifiants et clés d'idempotence dupliqués.
3. Valider la nouvelle écriture.
4. Refuser toute collision.
5. Retourner un nouveau journal immuable, sans muter l'ancien.

### D. Validation catalogue ↔ journal
1. Valider et indexer les comptes par identifiant.
2. Refuser les définitions de compte dupliquées.
3. Revalider chaque écriture.
4. Vérifier l'existence de chaque compte référencé.
5. Vérifier l'égalité de devise entre compte et ligne.
6. Retourner un rapport déterministe avec erreurs explicites.

### E. Calcul du solde
Pour un compte de solde normal débiteur : débits − crédits.
Pour un compte de solde normal créditeur : crédits − débits.
Le portefeuille lit ce résultat ; il ne calcule pas un solde fourni par le client.

### F. Balance de vérification multi-devises (`reconciliation.js`)
1. Valider le catalogue et le journal avec le validateur croisé existant.
2. Initialiser une ligne par compte, y compris les comptes sans mouvement.
3. Parcourir les écritures validées et agréger débits/crédits en unités mineures.
4. Maintenir des totaux distincts par devise : aucune conversion ni addition inter-devises.
5. Calculer le solde de chaque compte selon son côté normal.
6. Trier les lignes et totaux par identifiant/devise pour produire un résultat déterministe.
7. Retourner un rapport immuable ; rejeter les comptes inconnus, devises incompatibles et dépassements d'entiers sûrs.

## 4. Flux de traitement

```text
Commande métier
    │
    ▼
Validation entrée + identité
    │
    ▼
Résolution comptes autorisés
    │
    ▼
Construction écriture équilibrée
    │
    ▼
Contrôle idempotence + intégrité
    │
    ▼
Journal comptable (V1 mémoire)
    │
    ├──► Balance de vérification multi-devises (reconciliation.js)
    └──► Projection du solde portefeuille
```

La persistance transactionnelle, l'autorisation métier et l'audit durable sont des étapes obligatoires avant toute activation réelle.

## 5. Tests et critères de validation

- montants nuls, négatifs, flottants et dépassements ;
- devise invalide et devise mélangée ;
- écritures déséquilibrées ou mono-ligne ;
- doublons d'identifiants et d'idempotence ;
- entrées falsifiées ou journal altéré ;
- compte absent ou devise incompatible ;
- solde débiteur et créditeur ;
- balance de vérification, comptes sans mouvement et séparation des devises ;
- immutabilité des entrées et sorties.

## 6. Héritage technique à préserver

Le manifeste de routes conserve les 31 déclarations FastAPI du code original et les références prestataires MTN, Wave, Orange, Moov, Wizall et UBA. Ce sont des sources de migration et non des intégrations actives. Les structures, routes et comportements originaux doivent être comparés au contrat approuvé avant toute migration ; aucune route ne doit être inventée ou activée sur la seule base d'une maquette.

## 7. Limites connues

- Journal en mémoire : pas de durabilité après redémarrage.
- Pas de transactions DB, verrouillage concurrent ou reprise après incident.
- Pas de chart of accounts validé ni règles FX/arrondis approuvées.
- Pas de service d'autorisation ou d'authentification métier dans ce sous-domaine.
- Pas de paiement, transfert bancaire ou Mobile Money actif.

Ces éléments sont des travaux non implémentés, pas des tests échoués.
