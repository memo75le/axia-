# AXIA — agents métier

Ce répertoire définit une première couverture métier des **20 plateformes publiques MP01–MP20**. Chaque plateforme possède un profil appelable dans `.github/agents/` et une procédure réutilisable dans `.github/skills/`.

## Appel dans GitHub

Dans un environnement compatible avec les custom agents GitHub Copilot : ouvrir le dépôt, sélectionner le profil `AXIA [domaine]`, puis décrire la tâche, le pays, les sources, les contraintes et le livrable attendu. Pour une tâche transverse, utiliser `AXIA Workforce Router`.

## Couverture

Finance, assurance, santé, science, éducation, BTP/territoire, technologie, intelligence artificielle/données, télécommunications/communautés, industrie/robotique, énergie, défense (administration et résilience non sensible), agriculture/environnement, mobilité/logistique, médias, commerce, administration publique, RH/social, loisirs/tourisme et exploration/recherche.

Le fichier `registry.json` contient les métiers répertoriés et les chemins des profils. Il est dérivé des spécifications canoniques MP01–MP20 et de la nomenclature historique 00–55, qui restent séparées.

## Distinction des statuts

- `SPECIFICATION_NOT_RUNTIME_CONNECTED` : profil et procédure présents dans GitHub.
- `IMPLEMENTED` : code métier réalisé.
- `TESTED` : tests exécutés avec résultats vérifiables.
- `DEPLOYED` : runtime connecté et vérifié.

La présence d'un fichier `.agent.md` ou `SKILL.md` ne prouve ni le téléchargement d'un modèle, ni l'activation d'un worker, ni une connexion Hermes. Les agents sensibles sont soumis à une validation humaine et aux limites propres à leur domaine.
