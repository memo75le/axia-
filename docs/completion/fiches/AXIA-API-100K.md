# Fiche de remplissage — AXIA-API-100K

> Statut initial : SOURCE_COUNT_UNVERIFIED. Fiche de travail, pas preuve de fonctionnalité opérationnelle.

## Identité
- **Composant :** Catalogue des chemins API
- **Cible :** `architecture/extended/api-catalogue/API-PATH-CATALOG.md`
- **Source Notion :** Catalogue API Notion
- **Statut :** SOURCE_COUNT_UNVERIFIED
- **Responsable :** à attribuer après validation

## Objectif
Rapprocher les 100 000 chemins revendiqués (55 420 internes, 44 580 externes) avec les routes réellement définies.

## Périmètre et garde-fous
Aucun endpoint fabriqué. Importer source et marquer chaque route vérifiée, prototype, absente ou obsolète.

## Exigences à remplir
OpenAPI; méthode; chemin; auth; scopes; schémas; erreurs; rate limits; version; propriétaire.

## Dépendances à documenter
- Composants parents/enfants et propriétaires.
- API, événements, modèles de données et versions.
- Dépendances internes et externes, licences et disponibilité.
- Gestion des erreurs, reprise, observabilité et compatibilité.

## Sécurité et conformité
- Authentification et autorisation au moindre privilège.
- Classification des données et règles de conservation.
- Gestion des secrets hors du dépôt.
- Menaces, abus, journalisation et audit.
- Validation humaine obligatoire pour les opérations sensibles.

## Tests et preuves exigés
Lint OpenAPI; contract tests; auth tests; integration tests; security review.
- Commit et fichiers livrés :
- CI / logs expurgés :
- Environnement testé :
- Preuve d'intégration :
- Validateur et date :

## Critères d'acceptation
- [ ] Sources exactes et versionnées.
- [ ] Toutes les exigences reliées à un livrable.
- [ ] Code réel, sans faux résultat ni placeholder critique.
- [ ] Tests reproductibles réussis.
- [ ] Dépendances et sécurité revues.
- [ ] Intégration démontrée.
- [ ] Documentation d'exploitation et retour arrière.
- [ ] Revue humaine enregistrée.

## Questions ouvertes
- [ ] Inventaire exhaustif des sous-pages, blocs et pièces jointes consulté.
- [ ] Décisions contradictoires résolues sans inventer de données.
- [ ] Responsable et priorité confirmés.

## Historique
| Date | Événement | Référence |
|---|---|---|
| 2026-12-26 | Création de la fiche initiale | PR #58 |
