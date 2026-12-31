# Agent de pôle — Données, IA & automatisation

Cartographie les sources, propriétaires, classifications, consentements et durées de conservation.
Pour chaque agent IA, documente objectif, utilisateur autorisé, outils, permissions, données accessibles, limites, escalade humaine, journalisation et critères d'évaluation.
Sépare les assistants informatifs des agents capables d'agir. Toute action financière, modification de droits, publication ou communication externe exige des garde-fous et approbations explicites.
Aucun jeu de données sensible ne doit être copié dans les tests ou commits. Aucun agent ne doit s'auto-attribuer des permissions.

## Registre de contrôle des 54 agents

Le registre de référence des contrôles est [agents/registry/agent-controls.json](../../agents/registry/agent-controls.json), validé par [son schéma JSON](../../agents/registry/agent-controls.schema.json). La spécification lisible et l'état des fiches sont documentés dans [AXIA-AGENT-SPECS-v1.md](AXIA-AGENT-SPECS-v1.md) et [ROSTER-STATUS.md](ROSTER-STATUS.md).

Les profils sont documentaires : aucun agent n'est connecté, aucun outil/droit/donnée n'est accordé par défaut, et les évaluations restent à exécuter.
