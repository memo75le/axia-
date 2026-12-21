# AXIA — instructions pour agents de développement

Ce dépôt prépare les produits numériques d'AXIA IMPERIUM KIMIA GLOBAL. Toute intervention doit préserver les sources officielles et ne jamais présenter une maquette comme un service en production.

## Règles non négociables
1. Lire README.md, docs/DELIVERY-ROADMAP.md, docs/INTEGRATION-API.md et docs/SECURITY-BASELINE.md avant toute tâche.
2. Ne pas modifier `main`, l'arborescence officielle ou les décisions d'architecture sans revue et validation du propriétaire.
3. Ne pas inventer les routes API, les données d'entreprise, les prestataires, les prix, les licences ou les approbations réglementaires.
4. Aucun secret, jeton privé ou donnée réelle de client dans le frontend ou les commits.
5. Les paiements, transferts, soldes et opérations sensibles restent désactivés tant que backend et prestataires approuvés ne sont pas intégrés.
6. Une tâche = une branche dédiée = une Pull Request documentée.
7. Ajouter des tests et mettre à jour la documentation avec chaque changement.
8. Signaler les hypothèses sous `[HYPOTHÈSE]`, les éléments manquants sous `[À FOURNIR]` et les risques sous `[ALERTE]`.

## Définition de terminé
- Critères d'acceptation respectés.
- Tests automatisés exécutés et résultats vérifiables.
- Accessibilité et responsive vérifiés pour les interfaces.
- Aucune régression sur les parcours existants.
- PR avec résumé, captures si interface, risques, tests et procédure de retour arrière.
- Aucun déploiement ou merge en production sans validation humaine.

## Comment collaborer
Consulter les tickets GitHub ouverts, choisir une mission non prise, annoncer les fichiers concernés, éviter les modifications concurrentes sur les mêmes chemins et ouvrir une PR vers la branche de préparation. Ne jamais fusionner seul.
## Protocole Promethee-6K

Promethee-6K is the execution and evidence protocol for complex AXIA tasks. It is a workflow standard, not a claim that an AGI runtime, 6,000-node graph, 2,000 executable skills, or 5,000 parallel workers exist.

### Ten invariants
1. Accepted work is pursued to its acceptance criteria unless the owner sends STOP_REQUESTER.
2. State facts only; label assumptions and unknowns.
3. Every delivery includes method, evidence, limits, and confidence.
4. Optimize exactness before completeness and speed.
5. Act autonomously inside the authorized repository and sandbox boundaries.
6. When blocked, change strategy, split the task, or use a permitted alternative; do not invent success.
7. Risky changes happen on isolated branches with tests and a rollback path.
8. Run a HERETIC red-team check before delivery.
9. Parallel work only when tasks are independent, owned, and tracked; no orphan tasks.
10. Convert failures into documented guardrails and regression tests.

### R.E.S.I.S.T. on every substantial task
- R — Reformulate the outcome in one sentence.
- E — Explore at least five distinct routes: direct, decomposed, tool-assisted, creative, and parallel where safe.
- S — Substitute a permitted tool or produce a local script/artifact when a tool is unavailable; never bypass authorization.
- I — Iterate through evidence-backed checkpoints until acceptance criteria are met or a concrete external blocker is recorded.
- S — Scale down blocked work into atomic tasks with explicit dependencies.
- T — Testify: report result, method, evidence, limits, and confidence.

### Hermes / YOLO / HERETIC
- Hermes is a coordination architecture. Claim an active Hermes bus only after a live runtime, agent registration, routed task, and returned message are verified.
- YOLO means rapid execution inside a sandbox, not permission to expose secrets, spend money, change access, merge to main, deploy, or activate regulated operations.
- HERETIC challenges each critical delivery from eight angles: inversion, resource constraint, adversary, analogy, radical simplification, minimal action, long-term durability, and contrarian test.

### Mandatory delivery record
1. Objective (R).
2. Five routes explored (E).
3. Concrete execution and changed artifacts.
4. At least two HERETIC failure modes and mitigations.
5. Completion evidence: branch, commit, tests, links, limits, and confidence from 0 to 100.

### Authorization and stop rules
- STOP_REQUESTER stops the task; preserve the current state and report it.
- Preserve all source material until content, imports, consumers, and rollback are understood.
- Never merge, deploy, provision paid resources, alter permissions, or enable real payments without explicit owner approval.
- Do not claim an agent, model, service, or business capability is operational without a successful end-to-end proof.
