# AXIA Banques — propriété de KimiaPay et périmètre des services

**Statut :** SPECIFIED — décision d'architecture à faire relire  
**Date :** 31 décembre 2026  
**Périmètre :** filiale AXIA Banques, application KimiaPay, rattachement technique à MP01 AXIA Finance.

## 1. Décision de propriété

- AXIA Imperium Kimia Global est la maison mère.
- AXIA Banques est une filiale du groupe AXIA et le propriétaire métier de KimiaPay.
- KimiaPay est une application financière d'AXIA Banques. Ce n'est ni une filiale séparée ni une plateforme MP autonome.
- Les fonctionnalités bancaires, wallet, paiement, transfert, trading, investissement, crypto et crédit décrites ci-dessous sont des services proposés sous la responsabilité d'AXIA Banques.
- Les interfaces mobile, web, API et consoles sont des canaux d'accès à ces services ; elles ne constituent pas des entités juridiques distinctes.

## 2. Positionnement technique de MP01 AXIA Finance

Le registre existant conserve MP01 — AXIA Finance comme plateforme financière technique commune et système de référence financier (ledger, paiements, remboursements, rapprochements et règlements).

Cette responsabilité technique ne transfère pas la propriété métier de KimiaPay à MP01 et ne transforme pas AXIA Finance en filiale. La relation est :

`AXIA (maison mère) → AXIA Banques (filiale propriétaire) → KimiaPay (application et offre de services)`

`KimiaPay / AXIA Banques → MP01 AXIA Finance (services techniques financiers mutualisés)`

Le champ `paymentCore.owner = "MP01 Finance"` décrit le propriétaire technique du Payment Core. Le champ `businessEntityOwner = "banques"` décrit l'entité métier responsable. Ces deux notions doivent rester distinctes.

## 3. Catalogue fonctionnel de KimiaPay

| Domaine de service | Fonctions prévues | État |
|---|---|---|
| Banque | comptes, consultation, relevés, IBAN si disponible, cartes et opérations bancaires | SPECIFIED |
| Wallet | portefeuille virtuel, soldes par devise, historique, alimentation et retrait | SPECIFIED |
| Paiements | paiements marchands, factures, QR et paiements en ligne | SPECIFIED |
| Transferts | transferts entre clients, vers banques et réseaux Mobile Money | SPECIFIED |
| Trading | accès aux marchés et passage d'ordres via intermédiaires autorisés | SPECIFIED |
| Investissement | produits, placements, portefeuille et suivi de performance | SPECIFIED |
| Crypto | achat/vente/conservation ou conversion d'actifs numériques via prestataires autorisés | SPECIFIED |
| Crédit | demande, suivi et remboursement de financements selon les autorisations | SPECIFIED |
| Banque Pro | comptes et services pour entreprises, commerçants et organisations | SPECIFIED |
| Services transverses | identité, sécurité, notifications, support, documents et historique | SPECIFIED |

SPECIFIED signifie que le périmètre est documenté, pas que le service est construit ou activé.

## 4. Organisation interne proposée

- Direction et gouvernance d'AXIA Banques.
- Banque de détail et clientèle particulière.
- Banque entreprises et commerçants.
- Comptes, dépôts, épargne et cartes.
- Paiements, transferts et opérations.
- Trésorerie, rapprochement et comptabilité.
- Trading et accès aux marchés.
- Investissement et gestion de portefeuille.
- Actifs numériques et crypto.
- Crédit et financement.
- Risques, conformité, KYC/KYB, AML et lutte contre la fraude.
- Service client, réclamations et back-office.
- Sécurité, API, intégrations et supervision.

Ces rubriques sont des domaines de responsabilité. Elles ne préjugent pas de la création de départements juridiques séparés.

## 5. Règles de séparation des données et des fonds

- Le solde d'un compte bancaire, le solde d'un wallet, les actifs en conservation et les positions de trading sont des objets distincts.
- Chaque mouvement financier doit être représenté dans le système comptable de référence et rapproché de son origine.
- Une valeur affichée dans l'interface ne constitue jamais une preuve de fonds disponibles.
- Les services partagés ne doivent pas créer de ledger concurrent.
- Les permissions, limites, journaux et contrôles doivent être définis par service et par pays.
- Aucun ordre de trading, investissement, transfert, crédit ou mouvement crypto réel ne doit être activé dans le prototype.

## 6. Parcours et rôles

Utilisateurs visés :
- particulier ;
- entrepreneur, commerçant ou entreprise ;
- opérateur autorisé d'AXIA Banques ;
- agent de support ;
- responsable conformité/risques ;
- administrateur technique à privilèges limités.

Parcours génériques :
1. découverte du service et information sur les conditions ;
2. création de compte ou authentification lorsque l'identité est intégrée ;
3. vérification d'éligibilité et contrôles requis ;
4. consultation des comptes et services disponibles ;
5. demande d'opération ;
6. validation côté serveur avec autorisation, limites et idempotence ;
7. confirmation vérifiée et rapprochement ;
8. reçu, historique et support.

Aucun parcours réel n'est considéré disponible tant que le backend, le fournisseur, les permissions, la conformité et les tests de bout en bout ne sont pas vérifiés.

## 7. Dépendances et intégrations

- MP01 AXIA Finance : ledger, Payment Core, rapprochement et contrats financiers partagés.
- Services d'identité et de sécurité AXIA : authentification, autorisation et audit.
- Prestataires bancaires, Mobile Money, cartes, marchés et conservation d'actifs : à sélectionner et contractualiser ; aucune connexion n'est présumée.
- AXIA Console / Console-Dev : administration et supervision selon les permissions.
- Support et notifications : services transversaux, sans accès indu aux données financières.

## 8. État observé dans le dépôt

À la date de rédaction :
- `apps/kimia-pay/index.html` est une interface de préparation.
- `apps/kimia-pay/app.js` n'effectue pas d'opération financière.
- `src/payment-architecture.js` décrit un contrat de paiement, avec `liveProviders: []` et `productionEnabled: false`.
- Le prototype MP01 wallet est limité au sandbox et ne constitue pas un compte bancaire réel.
- Les routes API originales et les intégrations de prestataires restent à fournir ou à valider.

## 9. Critères d'acceptation pour une tranche fonctionnelle

- Le propriétaire métier est identifié comme `AXIA Banques` dans les registres et interfaces.
- Le catalogue de services est explicite et les statuts sont honnêtes.
- Les comptes, wallets, positions de trading et actifs crypto sont modélisés séparément.
- Les opérations sont interdites par défaut et contrôlées côté serveur.
- Les contrats API sont dérivés de sources vérifiées, jamais inventés.
- Les tests couvrent permissions, limites, idempotence, erreurs, audit et rapprochement.
- Aucun service n'est déclaré opérationnel sans intégration et preuve end-to-end.

## 10. Questions encore ouvertes

- Quels produits bancaires sont effectivement déjà autorisés et par quelle entité/partenaire ?
- Quels marchés et intermédiaires sont retenus pour le trading et l'investissement ?
- Quels prestataires sont choisis pour Mobile Money, cartes, transferts et conservation crypto ?
- Quelles juridictions et licences couvrent chaque service ?

Ces questions bloquent les opérations réelles, pas la documentation de l'architecture.
