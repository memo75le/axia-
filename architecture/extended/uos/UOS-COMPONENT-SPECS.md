# UOS / KIMIA OS — composants à compléter
Statut SCAFFOLD_ONLY. Sources: système 01, page KIMIA OS/Vault/Neural System, mapping UOS→AXIA.
- Kernel: spawn/kill/list/signals, limites, isolation, erreurs, concurrence.
- Capabilities: permissions par processus, délégation minimale, révocation, audit.
- Scheduler: RT-EDF/CFS annoncés, priorités, équité, déterminisme, benchmarks.
- IPC/Bus: sync/async, segments flux/commande/mémoire/sécurité, DLQ, contrats.
- Memory: court/long terme, vectorielle, cache, index, rétention.
- HAL/Watchdog: abstraction matériel, heartbeat, seuils, récupération.
- Drivers→neurones: registre, adaptateurs, permissions, cycle de vie.
- WASM sandbox: runtime, quotas CPU/mémoire, tests d'évasion.
- Virtualisation: isolation processus, frontières et ressources.
- Recovery: health, restart, rollback, état cohérent, runbooks.
- Updates: A/B, signature, compatibilité, migration.
- Configuration: schémas, environnements, secrets externalisés.
- Observabilité: logs, métriques, traces, alertes.
- Filesystem: volumes, snapshots, intégrité, permissions, chiffrement.
- Network stack: QUIC/WS annoncés, TLS/mTLS, reconnexion.
Pour chaque composant: objectif, API/événements, entrées/sorties, dépendances, données, menaces, tests, performance, déploiement, monitoring et preuves. Auditer le code historique avant réécriture.
