# Conteneurs et portabilité

Les services backend destinés à une exécution conteneurisée devront fournir :
- Dockerfile multi-stage et utilisateur non privilégié.
- Image versionnée et reproductible.
- Configuration par variables d'environnement.
- Endpoint de santé et arrêt propre.
- Limites CPU/mémoire et journaux sur stdout/stderr.
- Aucun secret intégré à l'image.

Ne pas créer un Dockerfile générique avant de connaître le runtime, le langage et les dépendances de chaque service.
