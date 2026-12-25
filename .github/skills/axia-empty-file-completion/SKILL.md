---
name: axia-empty-file-completion
description: Procédure source-first pour compléter les fichiers vides AXIA sans inventer de logique ni masquer les manques.
---

# AXIA empty-file completion

1. Lire `agents/business/empty-files-manifest.json` et sélectionner un lot cohérent de 5 à 15 fichiers.
2. Consulter les sources originales, les documents métier, l'architecture, les imports et les tests.
3. Classer chaque fichier : spécification suffisante, dépendance manquante, configuration sensible, marqueur de dossier ou artefact historique.
4. Implémenter du comportement réel uniquement si le contrat est démontré.
5. Pour les configurations, utiliser des valeurs locales sûres, des exemples non secrets et des déploiements désactivés par défaut.
6. Pour les scripts, refuser les opérations destructives ou distantes sans approbation explicite.
7. Ajouter des tests qui vérifient le comportement et les erreurs ; lancer les commandes prévues et consigner les sorties.
8. Mettre à jour l'inventaire avec le statut et la preuve, puis ouvrir une PR ciblée.

Ne pas utiliser de docstrings génériques pour faire artificiellement disparaître les fichiers vides. Ne pas toucher aux `.gitkeep`, aux `__init__.py` intentionnellement vides ni aux chemins ambigus sans preuve et approbation.
