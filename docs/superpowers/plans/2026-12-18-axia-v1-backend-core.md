# AXIA V1 — socle backend et registre canonique

## Objectif
Créer un premier socle backend vérifiable sans interface, sans route HTTP inventée, sans fournisseur externe et sans opération financière réelle.

## Périmètre
- Registre technique canonique des 20 plateformes dérivé de `src/ecosystem.js`.
- État connu : MP01, MP14 et MP16 en développement ; les 17 autres planifiées.
- Invariants : identifiants uniques, une seule suite par plateforme, huit services communs, AXIA Finance seul système de référence des paiements.
- Validateur exécutable et tests automatisés.
- Documentation des limites et des éléments manquants.

## Hors périmètre
- UI/frontend, routes API publiques, base de données, fournisseurs réels, paiements, déploiement et fusion dans `main`.
- Toute affirmation d'exploitation ou de disponibilité en production.

## Fichiers
- `src/backend/platform-registry.js`
- `scripts/check-backend-registry.mjs`
- `tests/backend-registry.test.mjs`
- `docs/BACKEND-V1.md`
- `package.json` : commande `check:backend`.

## Vérification
1. Tests Node natifs sur les 20 plateformes et les invariants.
2. Exécution du validateur autonome.
3. Exécution de `npm test` et `npm run check` dans CI.
4. Toute erreur bloquante invalide cette version ; aucune note ne compense une violation de sécurité.

## Risques et entrées manquantes
- [À FOURNIR] export API original et schémas approuvés avant tout contrat HTTP.
- [À FOURNIR] propriétaires métiers nommés et responsables de données par plateforme.
- [ALERTE] ce registre décrit l'organisation technique, pas des fonctionnalités opérationnelles.
- [ALERTE] pas de validation réglementaire ni de prestataire financier dans ce lot.

## Acceptation
20 identifiants uniques, 4 suites cohérentes, statuts connus, 8 services partagés, autorité de paiement unique, validation automatisée et documentation explicite.
