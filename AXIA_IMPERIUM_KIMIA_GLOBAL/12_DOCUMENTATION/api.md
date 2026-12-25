# Référence API AXIA

Aucune route ne doit être inventée à partir du seul nom d'un dossier. Les routes réelles doivent être extraites du code FastAPI/Node existant, comparées aux documents d'origine et testées.

Pour chaque endpoint, documenter : identifiant, méthode, chemin exact, version, authentification, autorisation, schéma entrée/sortie, erreurs, idempotence, limites de débit, journalisation, données sensibles, tests et statut.

Les domaines réutilisent les services transversaux d'identité, gateway, documents, données, recherche, notifications et audit/sécurité. Les paiements réels passent exclusivement par AXIA Finance ; les routes simulées ou héritées restent désactivées tant que prestataire, contrat, authentification, idempotence, rapprochement et contrôles ne sont pas validés.

Ce document ne crée aucune route : les chemins et schémas exacts restent ceux du code source vérifié.
