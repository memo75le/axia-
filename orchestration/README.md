# AXIA Streaming Orchestrator — 27 modèles / 3 413 agents

**État :** fondation de référence en développement. Ce dépôt contient le contrat, le catalogue, le schéma SQL et un moteur de DAG de démonstration. Il ne constitue pas encore un service de production connecté à 27 fournisseurs ou à 3 413 agents actifs.

## Référentiel des 27 domaines métier

Les 27 domaines N2 fournis par le propriétaire sont désormais enregistrés dans [agents/domains/registry-27.json](agents/domains/registry-27.json). Le dossier TXT du 26 décembre indiquait que ces noms manquaient ; le registre les reprend depuis la liste fournie séparément par le propriétaire.

**Important :** les 27 domaines métier ne sont pas les 27 modèles de [models/catalog-27.json](models/catalog-27.json). Les modèles sont des moteurs possibles ; les domaines possèdent le périmètre métier. Aucun lien un-à-un n'est supposé. Les rattachements domaines ↔ plateformes MP01–MP20 ↔ systèmes 00–55 restent non mappés tant que les sources et responsables n'ont pas validé la correspondance. Aucun code ISCO/ESCO/O*NET/ROME n'est inventé.

## Cibles de conception

- 27 entrées de modèles, conservées exactement selon la liste de référence fournie.
- 27 domaines N2, conservés dans un registre séparé.
- 3 413 profils d'agents générés depuis les données de référence, pas 3 413 prompts écrits à la main.
- Hiérarchie : Domaine > Métier > Poste > Emploi > Compétence.
- SANDRA est l'orchestrateur central. Le nombre cible de 3 413 est enregistré séparément; le détail de répartition par niveau reste à calculer depuis les référentiels. Une ancienne somme AXIA annonçait 3 430 : l'écart de 17 doit être réconcilié, pas masqué.
- Chaque tâche reçoit un manifeste et un segment borné. Aucun agent ne charge le référentiel complet.
- Agents en veille par défaut; réveil sur affectation, bail avec expiration et heartbeat seulement pendant le travail.
- Toute création de nœud reste proposée jusqu'à validation humaine.
- L'autopilote est désactivé tant que la traçabilité, les quotas, le sandbox et le rollback ne sont pas vérifiés.

## Référentiels à importer

1. ISCO-08 — nomenclature internationale.
2. ROME 4.0 — France Travail.
3. ESCO — Commission européenne.
4. O*NET — National Center for O*NET Development.
5. Référentiels nationaux et locaux pour couvrir les spécificités pays/langues.

Ne jamais fusionner les codes de ces référentiels dans un espace de noms commun sans conserver `source`, `code_externe`, version, date d'import et URI source. Les correspondances entre référentiels sont des liens de rapprochement, pas des équivalences automatiques.

## Contrat de tâche

Chaque segment porte au minimum : `task_id`, `parent_task`, `chunk_id`, `dependencies`, `priority`, `source_scope`, `tools`, `token_budget`, `time_budget`, `max_retries`, `idempotency_key`, `rollback_ref`.

Un segment doit identifier les enregistrements ou la plage de données autorisés, jamais demander à l'agent de charger une base entière. Le préchargement, le buffer et le cache doivent être plafonnés et soumis à un TTL.

## Modèles : politique de téléchargement

Le fichier `models/catalog-27.json` conserve les 27 noms. Il ne présume pas que chaque nom correspond à un poids téléchargeable. Avant tout pull, vérifier le dépôt officiel, le nom exact de la variante, le format, la licence, les conditions commerciales, le hash et les besoins matériels.

Les modèles servis uniquement par API ne sont pas téléchargés localement. Les poids ne sont pas stockés dans Git; Git conserve manifestes, versions, scripts et preuves. Ne pas télécharger automatiquement de modèle coûteux ou de plusieurs centaines de Go.

## Architecture d'exécution cible

- Orchestration : DAG avec dépendances explicites, priorité, concurrence maximale, timeouts, retries et checkpoints.
- Exécution : workers réveillés par événement; contexte minimal; outils explicitement autorisés.
- Données : PostgreSQL comme registre transactionnel; stockage objet pour les sources; cache borné avec TTL; Neo4j optionnel pour les relations et chemins de taxonomie.
- Recherche : RAG sur les fiches officielles; citations de codes uniquement si présents dans les sources importées.
- API : FastAPI.
- Événements : SSE ou WebSocket pour le tableau de bord de progression.
- Journal : append-only, chaîne de hashes, accès restreint, sauvegarde et rétention définie.
- Évaluation : cas réels, ambiguïtés, sources absentes, échec worker, expiration de bail, reprise après crash, tentative d'invention de code.

## Statuts obligatoires

- `propose` : proposition créée, non validée.
- `valide` : revue humaine terminée, validateur et preuve enregistrés.
- `rejete` : proposition refusée avec motif.
- Agent : `idle`, `wake`, `busy`, `sleep`, `failed`, `disabled`.

## Démarrage local du moteur de référence

```bash
python -m pip install -r orchestration/requirements.txt
python -m unittest discover -s orchestration/tests -v
```

Le moteur Python est un noyau de référence en mémoire pour valider les contrats et le flux d'exécution. Pour la production, remplacer le stockage mémoire par les tables PostgreSQL de `sql/001_core.sql`, ajouter une file durable (Redis Streams, RabbitMQ ou équivalent), une identité de worker, un sandbox réel, un adaptateur LLM par fournisseur et des tests d'intégration sur l'infrastructure cible.

## Garde-fous

- Aucun outil implicite; aucun shell, écriture GitHub, paiement, déploiement ou accès aux secrets par défaut.
- Les outils proposés dans la spécification utilisateur sont des noms de contrat, pas des implémentations autorisées tant qu'ils ne sont pas reliés à des handlers contrôlés.
- Les résultats LLM sont non fiables; valider JSON, codes externes, sources et permissions côté serveur.
- Une tâche avec effet de bord doit être idempotente ou disposer d'une compensation explicite.
- Un hash-chain prouve l'intégrité relative des événements reçus; il ne rend pas à lui seul le stockage inviolable. En production, compléter par stockage append-only/WORM, rôles DB, sauvegardes et ancrage périodique externe.
