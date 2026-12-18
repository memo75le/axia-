# Registre des agents AXIA

## Deux familles qui ne doivent pas être confondues

### Agents de développement GitHub Copilot

Les cinq profils présents dans `.github/agents/` sont des assistants de développement utilisés dans le dépôt : Media Finance Analyst, City 3D Choreographer, Corner Video Producer, UI Design System Keeper et Atomic QA Auditor. Leur profil est défini ; cela ne prouve pas qu'une session Copilot autonome est actuellement en cours.

### Agents métier / agents à l'exécution

Le dossier technique décrit KIMIA Agent pour les fonctions spécialisées (trading, crédit, support, vente, fraude et KYC), SANDRA comme superviseur/coordinateur/arbitre, KIMIA GUARD pour la fraude et l'AML en temps réel, et un Copilot unifié pour le compte. Ces rôles sont inscrits ici avec le statut `planned` : ils ne sont pas déployés et ne disposent pas encore de runtime, de mémoire, de bus d'événements ou d'outils de production.

## Politique de sécurité

- Lecture seule par défaut pour les agents métier.
- Les secrets ne sont jamais lisibles par un agent.
- Les paiements, retraits, transferts, émission de cartes, décisions de crédit et changements sensibles exigent une approbation humaine explicite et une authentification renforcée.
- Chaque action doit être autorisée côté serveur, journalisée et idempotente lorsque pertinent.
- Les décisions de fraude/AML sont des alertes ou recommandations jusqu'à validation par les fonctions habilitées.
- Les outils d'écriture et les connecteurs live restent désactivés tant que leur revue et leur autorisation ne sont pas réalisées.

## Implémentation de cette livraison

`src/agents/registry.js` fournit un catalogue typé et une fonction pure de décision de politique. Elle ne lance aucun modèle, n'appelle aucun outil externe et ne remplace pas le contrôle d'accès backend. Les tests couvrent les rôles, les identifiants et les garde-fous d'actions sensibles.
