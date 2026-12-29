# Fiche de remplissage — AXIA-FASTAPI-SDK-CLI

> Statut initial : SECURITY_CRITICAL. Fiche de travail, pas preuve de fonctionnalité opérationnelle.

## Identité
- **Composant :** FastAPI / SDK / CLI
- **Cible :** `backend/legacy-fastapi/FASTAPI-SDK-CLI-SPEC.md`
- **Source Notion :** FastAPI main.py / SDK / CLI Notion
- **Statut :** SECURITY_CRITICAL
- **Responsable :** à attribuer après validation

## Objectif
Transformer les réponses démo et TODO en backend réel et sécurisé.

## Périmètre et garde-fous
Supprimer secrets par défaut; fail-fast si config absente; pas de faux soldes/transferts/trading; persistance et ledger transactionnel requis.

## Exigences à remplir
Auth JWT; refresh rotation; blacklist/revocation; DB; migrations; idempotence; ledger; validation; API contracts.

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
Auth; DB integration; invariants financiers; concurrency; security; API contract tests.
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
