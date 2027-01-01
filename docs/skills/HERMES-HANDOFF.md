# AXIA — dossier de prise en main pour Hermès

Ce document est le point d'entrée pour un agent chargé de construire l'écosystème AXIA. Il oriente vers les sources de référence et les Skills versionnés ; il ne donne aucune autorisation supplémentaire.

## Ordre de lecture obligatoire

1. `AGENTS.md` — règles de travail du dépôt.
2. `README.md` — état du socle et limites de ce dépôt.
3. `docs/DELIVERY-ROADMAP.md` — étapes et prérequis.
4. `docs/INTEGRATION-API.md` — source de vérité API et interdiction d'inventer des routes.
5. `docs/SECURITY-BASELINE.md` — exigences de sécurité.
6. `docs/skills/README.md` et `docs/skills/NOTION-GITHUB-MAP.md` — inventaire des Skills et correspondance Notion/GitHub.
7. Les pages Notion techniques et décisions ci-dessous, puis les Skills pertinents.

## Sources Notion de référence

- [AXIA — Registre technique global et traçabilité](https://app.notion.com/p/43a02a5d634b81d0a6d7efd49d81fad0)
- [Spécifications techniques U-ARCH/UOS](https://app.notion.com/p/43a02a5d634b810f8010fdfdfb262d17)
- [AXIA — Arborescence détaillée (systèmes 00 à 55)](https://app.notion.com/p/43902a5d634b81ce836ec189d536e5b7)
- [AXIA — Plateformes MP01–MP20 et trois espaces](https://app.notion.com/p/43902a5d634b81bd8e91d7d16affc260)
- [AXIA — Registre des 54 agents](https://app.notion.com/p/43902a5d634b812b842bdc5bee3a09de)
- [AXIA — Journal d'évolution et feuille de route](https://app.notion.com/p/cc902a5d634b827d946f817dc49154e9)

Notion porte les rôles, décisions, spécifications et contexte. GitHub porte les Skills, manifests, tests, code et historique versionné. En cas de divergence, ne pas choisir silencieusement : rapporter les deux sources et demander arbitrage.

## Dossier institutionnel de l'entreprise

Lire également [AXIA — Dossier institutionnel et fiche détaillée de présentation de l'entreprise](../company/AXIA-PRESENTATION-ENTREPRISE.md). Ce dossier expose le périmètre métier, les 12 entités du registre logiciel, les 20 plateformes, les trois espaces, les services partagés, les rôles d'agents, l'architecture, les statuts, les limites juridiques et la feuille de route. Les champs à confirmer doivent rester signalés comme tels.

## Sélection des Skills

- `.github/skills/u-arch-uos/` : charger pour les travaux U-ARCH/UOS et les 20 plateformes atomiques indépendantes. Ne pas appliquer leurs contraintes à toutes les plateformes AXIA sans vérifier le périmètre.
- `.github/skills/axia-agents/` : 54 profils de rôles AG-001 à AG-054. Ce sont des spécifications, pas des agents runtime installés.
- `.github/skills/axia-workflows/` : procédures transversales pour cadrage, planification, TDD, debugging, revue, GitHub, QA, recherche et documentation.
- Les cinq Skills Copilot existants restent distincts.

Charger uniquement les Skills utiles à la tâche. Ne pas mélanger les responsabilités de plusieurs agents si leurs périmètres ou permissions diffèrent.

## Règles de construction AXIA

- Préserver les trois espaces : AXIA Catalogue (vitrine), AXIA Console-Dev (interne), AXIA Console (clients). AXIA Lab est un composant, pas un quatrième espace principal.
- Préserver les 20 plateformes MP01–MP20 et leurs identités ; ne pas confondre plateformes métier, systèmes 00–55, services partagés, agents et Skills.
- Traiter les versions d'architecture comme candidates tant qu'elles ne sont pas arbitrées et testées.
- Respecter les contrats et dépendances approuvés. Aucun endpoint API inventé ; aucun changement de stack silencieux.
- Paiements, transferts, KYC, décisions crédit, santé et actions physiques restent soumis aux validations humaines et aux intégrations/conformités réellement vérifiées.
- Les prototypes, squelettes et exemples ne sont pas des services opérationnels.

## Cycle de travail

1. Confirmer objectif, périmètre, source, dépendances et critères d'acceptation.
2. Inspecter l'état réel du dépôt et les branches/PR existantes avant d'écrire.
3. Créer une branche dédiée depuis la base explicitement confirmée.
4. Travailler par lots atomiques ; éviter les modifications concurrentes sur les mêmes fichiers.
5. Écrire les tests, exécuter les commandes, consigner les résultats réels et les limites.
6. Mettre à jour les docs et le registre de sources.
7. Ouvrir une PR documentée avec fichiers, tests, risques et rollback.
8. S'arrêter avant tout merge, déploiement, changement de permissions/secrets, dépense ou action réelle nécessitant validation humaine.

## Statuts obligatoires

- `idea` / `candidate` : proposition non arbitrée.
- `specification` : rôle ou comportement décrit, non implémenté.
- `in-development` : code en cours.
- `tested` : tests exécutés avec preuves.
- `operational` : runtime connecté, tests réussis, permissions vérifiées et observabilité active.

Ne pas promouvoir un statut sans preuve. La présence d'un fichier SKILL.md ne rend pas un agent exécutable.

## État de cet import

Branche : `axia/skills-catalogue-reconciliation-v1`  
PR brouillon : PR #85 ouverte : https://github.com/memo75le/axia-/pull/85  
Dépendance : PR #33, base `audit/add-uarch-uos-skills`.  
Aucune fusion dans `main` ni aucun déploiement n'a été effectué.
