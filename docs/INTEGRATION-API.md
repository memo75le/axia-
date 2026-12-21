# Contrats API — source de vérité

Les chemins API ne sont pas définis dans ce lot. L'application HTML précédemment examinée ne contenait aucun appel `fetch`, `XMLHttpRequest` ni chemin `/api/` identifiable. Cela ne prouve pas que les routes n'existent pas dans d'autres dépôts ou services.

[À FOURNIR] Export original des chemins API et des simulations annoncées.

À réception : conserver l'original, calculer son SHA-256, détecter doublons et collisions, extraire méthodes/chemins/services/versions/rôles/schémas, comparer aux simulations, faire valider les correspondances, puis générer les clients uniquement depuis les contrats approuvés.

Chaque route validée doit documenter son identifiant, méthode, chemin exact, service propriétaire, version, authentification, permissions, entrées/sorties, erreurs, limites, journalisation, classification des données, idempotence et tests.

Interdictions : ne pas inventer de routes, ne pas exposer de secrets dans le navigateur, ne pas considérer une réponse simulée comme une intégration réelle.