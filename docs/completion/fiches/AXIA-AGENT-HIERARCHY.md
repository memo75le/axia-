# Fiche de remplissage — AXIA-AGENT-HIERARCHY

> Statut initial : SPECIFIED. Fiche de travail, pas preuve de fonctionnalité opérationnelle.

## Identité
- **Composant :** Hiérarchie des agents
- **Cible :** `agents/hierarchy/registry.json`
- **Source Notion :** Registre 54 agents et référentiel N0–N5
- **Statut :** SPECIFIED
- **Responsable :** à attribuer après validation

## Objectif
Maintenir distincts les 54 profils documentaires, les 56 agents système et la pyramide opérationnelle de l'utilisateur.

## Périmètre et garde-fous
Conserver N0=1, N1=27, N2=27, N3=540, N4=2700, N5=135 actifs; 3430 instanciés selon référentiel. Distinguer pool théorique 20095.

## Exigences à remplir
IDs; niveaux; parent; domaine; métier; poste; compétences; cycle de vie; escalade humaine; preuves d'exécution.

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
Validation registre; délégation; droits; lifecycle; tests de routage; tests d'escalade.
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
