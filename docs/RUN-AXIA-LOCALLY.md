# Démarrer AXIA en local

Prérequis : Node.js 20 ou supérieur.

```bash
npm run start:local
```

Le serveur écoute par défaut sur `127.0.0.1:8080`. La file persistante est stockée dans `.axia/tasks.json`. Les variables facultatives sont `AXIA_HOST` (loopback uniquement), `AXIA_PORT`, `AXIA_WORKER_ID` et `AXIA_QUEUE_FILE`.

## Test rapide

Créer une tâche de diagnostic :

```bash
curl -X POST http://127.0.0.1:8080/v1/tasks \
  -H 'content-type: application/json' \
  -d '{"type":"axia.echo","payload":{"message":"Bonjour AXIA"}}'
```

Le worker local la récupère et l'exécute. Consulter les tâches :

```bash
curl http://127.0.0.1:8080/v1/tasks
```

## Limites

Le worker inclus exécute uniquement deux handlers de diagnostic déterministes (`axia.echo` et `axia.runtime-diagnostic`). Il ne génère pas de code et n'est pas Gemini, GPT ou Claude. Aucun fournisseur externe, aucune clé API, aucun service payant et aucun déploiement ne sont activés. La file JSON convient au développement mono-processus uniquement ; elle n'est pas une file distribuée ou multi-instance.
