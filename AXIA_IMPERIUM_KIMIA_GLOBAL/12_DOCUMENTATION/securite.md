# Sécurité AXIA — exigences minimales

- Secrets uniquement dans un gestionnaire de secrets ou variables sécurisées ; jamais dans Git, Notion, logs ou prompts.
- Authentification et autorisation côté serveur, moindre privilège et séparation des organisations.
- Validation des entrées, limitation de débit, protection contre rejeu et idempotence pour les opérations critiques.
- Journalisation d'audit avec masquage des données personnelles et secrets.
- Sorties de modèles et contenus externes traités comme données non fiables ; prévenir injection de prompt et exécution d'outils non autorisés.
- Données de santé, financières, administratives, RH et mineurs cloisonnées par finalité et habilitation.
- Paiements, transferts, déploiements, modifications d'accès et actions irréversibles soumis à validation humaine.
- Tests de sécurité, sauvegardes, restauration et réponse aux incidents requis avant production.

Ce document exprime des exigences de conception et ne constitue pas une certification ou un audit de conformité.
