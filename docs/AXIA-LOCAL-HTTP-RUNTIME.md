# AXIA Local HTTP Runtime — première tranche

Cette tranche ajoute une API HTTP locale et une file persistante sans dépendance externe.

## Démarrage dans un projet Node.js

Depuis la racine du dépôt, un opérateur peut importer `createAxiaHttpServer` et
`PersistentTaskQueue`, puis appeler `listen` sur le serveur. Aucun serveur ne
démarre automatiquement à l'importation d'un module.

```js
import { createAxiaHttpServer } from "./src/cloud/http-server.js";
import { PersistentTaskQueue } from "./src/cloud/persistent-task-queue.js";

const queue = new PersistentTaskQueue({ filePath: ".axia/tasks.json" });
const server = createAxiaHttpServer({ queue });
server.listen(8080, "127.0.0.1");
```

## Routes locales

- `GET /health` : état minimal, fournisseurs externes désactivés.
- `POST /v1/tasks` : crée une tâche JSON avec `type`, `payload` et `requestedBy`.
- `GET /v1/tasks` : liste les tâches; filtres facultatifs `status` et `limit`.
- `GET /v1/tasks/:id` : lit une tâche.
- `POST /v1/workers/:workerId/claim` : attribue la prochaine tâche en attente.
- `POST /v1/tasks/:id/complete` : termine une tâche avec `workerId` et `result`.
- `POST /v1/tasks/:id/fail` : échoue une tâche avec `workerId` et `error`.

Les corps JSON sont limités à 64 Kio. Les réponses ne sont pas mises en cache.

## Sécurité et limites

- Liaison limitée à `127.0.0.1`, `::1` ou `localhost`; les interfaces publiques sont refusées.
- Aucun appel Gemini, OpenAI, Anthropic, aucune facturation et aucun déploiement.
- La file JSON est adaptée au développement local mono-processus, pas à plusieurs instances concurrentes.
- L'écriture atomique protège contre les fichiers partiellement écrits, mais ne remplace pas PostgreSQL/Redis ni une vraie file distribuée.
- Les identifiants de worker ne sont pas une authentification. Ne pas exposer cette API sur Internet.
- Le redémarrage conserve les tâches; les tâches qui étaient `running` restent dans cet état et doivent être récupérées manuellement.
- Avant toute exposition réseau : authentification, autorisation, journalisation, quotas, protection contre les abus, stockage transactionnel et revue de sécurité.

## Vérification

`npm test` et `npm run check`. Les tests utilisent des fichiers temporaires et un port local éphémère.
