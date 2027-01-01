# AXIA — audit initial de la base de finition

**Date :** 1 janvier 2027
**Dépôt :** `memo75le/axia-`
**Branche d’audit :** `completion/axia-full-audit-v1`
**Commit observé :** `83ebd9b`
**Nature :** audit documentaire et exécution locale reproductible ; aucune exécution réglementée ou production revendiquée.

## Résumé exécutif

AXIA possède une base technique réelle et une documentation importante, mais les sources actuelles ne permettent pas de déclarer l'entreprise terminée ni les plateformes opérationnelles. Le blocage principal n'est pas l'absence d'une vision ou d'une arborescence : c'est l'écart entre les structures/prototypes présents et les parcours clients complets, persistants, sécurisés, exploités et validés.

## Faits vérifiés dans les fichiers de référence

| Sujet | Observation | État prudent |
|---|---|---|
| Gouvernance juridique | Les pièces officielles, la forme légale, le pays et les pouvoirs restent à confirmer | Bloqué par preuves du propriétaire |
| Offre commerciale | Segment client, produit initial, tarification et demande non validés | À définir et tester |
| Plateformes | Registre MP01–MP20 et quatre pôles A–D présents | Référentiel présent ; couverture métier incomplète |
| Systèmes historiques | Nomenclature 00–55 conservée séparément des MP01–MP20 | Mapping détaillé à vérifier |
| Backend | FastAPI, PostgreSQL, migrations, RBAC/JWT partiels et registre de composants AXIA Lab documentés | Socle de développement |
| KIMIA/SANDRA | Cycle déterministe, bus local en mémoire, mémoire volatile ; SANDRA sans LLM connecté | Pas d'agent autonome prouvé |
| Identité | Vérification JWT RS256 et rôle depuis appartenance organisationnelle décrits | OIDC réel, rotation des clés et RLS non réalisés |
| Applications | Catalogue, Console et Console-Dev ont des structures/prototypes | Parcours end-to-end et backend à raccorder/vérifier |
| Finance | Prototypes et règles comptables existent dans différentes branches | Pas de rails de paiement réel ni de production prouvés |
| Exploitation | Docker Compose et CI existent | Pas de production, SLO, alertes et restauration réelle prouvés |

## Références examinées

- `docs/status/AXIA-COMPANY-COMPLETION-GATES.md`
- `docs/status/EMPTY-FILES-REMEDIATION.md` et `agents/business/empty-files-manifest.json`
- `docs/STATUS-REAL.md`
- `docs/AXIA-PLATEFORMES-MP01-MP20.md`
- `docs/ARCHITECTURE.md`
- `backend/README.md`
- `src/ecosystem.js` et `src/platforms.js`
- `docs/AXIA-CODE-EXISTANT.md`
- `docs/ENGINEERING-STANDARDS.md`
- PR #54 et les PR ouvertes visibles dans le dépôt.

## Preuves locales vérifiées le 1 janvier 2027

| Vérification | Résultat observé | Portée |
|---|---|---|
| `npm test` sur la branche d’audit | 76 tests réussis, 0 échec | Tests Node du dépôt |
| `npm run check` | Succès | Structure du projet et contrôles principaux |
| `npm run check:backend` | Succès | 20 plateformes, 8 services transverses, opérations financières désactivées |
| `npm run check:platforms` | Succès | 20 spécifications de plateformes |
| `npm run check:company` | Succès | Inventaire des coquilles d’entreprise, sans prétention de runtime |
| Inventaire Git | 6 945 fichiers suivis | 4 fichiers suivis actuellement vides |
| `npm run complete:platforms` | Succès | Les 20 manifestes MP01–MP20 sont réconciliés avec les identités, missions, capacités, données et services transverses canoniques |

Ces commandes permettent de fermer les tâches AXIA-121 à AXIA-124 uniquement comme preuves locales de référence. Elles ne prouvent ni une intégration frontend/backend, ni l’isolation multi-organisation, ni une inférence LLM, ni un déploiement, ni une conformité réglementaire.

## Écart majeur — fichiers vides

L'audit historique de `main` comptait 686 blobs vides, dont 138 `.gitkeep` et 2 marqueurs `__init__.py` intentionnels, laissant 546 candidats à traiter. Ce chiffre est un instantané d'un commit précis, pas un compteur temps réel. La PR #54 a complété six documents historiques sur sa branche ; ces changements ne sont pas encore intégrés à `main`. Les fichiers Python, YAML, Terraform, scripts et configurations ne doivent pas être remplis sans lecture de leurs sources et dépendances.

## Agents métier

La branche `agents/metiers-20-platforms-v1` propose 20 profils d'agents et 20 Skills, avec routeur et registre de professions. Leur statut est explicitement `SPECIFICATION_NOT_RUNTIME_CONNECTED`. Les profils listent des exemples de professions, mais ne constituent pas encore le référentiel exhaustif Domaine → Métier → Emploi/Poste → Compétences. Aucun lancement de 20 sessions Copilot ni de 300 workers n'est prouvé.

## Risques de cohérence à résoudre

1. Les documents de plateformes décrivent parfois les 20 domaines comme des structures + README, tandis que l'état backend décrit quelques sandboxes MP01, MP14 et MP16. Il faut distinguer clairement registre, prototype sandbox et produit complet.
2. Plusieurs PR sont ouvertes et certaines sont empilées. Il faut établir leur graphe de dépendances et la CI de chaque tête avant toute fusion.
3. Les fichiers vides historiques sont nombreux et de nature différente ; une complétion automatique en masse risquerait d'introduire du code faux.
4. Les documents historiques de projet contiennent des propositions qui ne sont pas nécessairement des faits juridiques, des contrats ou des capacités actives.
5. Les domaines réglementés et sensibles exigent validation locale et humaine avant toute activation.

## Ordre de livraison proposé

1. Résoudre le graphe des PR et fixer une base de code de référence.
2. Compléter l'inventaire Domaine–Métier–Emploi–Compétence et le relier aux 20 plateformes.
3. Traiter les fichiers vides par lots de 5 à 15, à partir des sources originales et avec tests.
4. Sélectionner une seule tranche produit légale et utile pour le premier lancement.
5. La rendre complète : identité, permissions, persistance, API, interface, audit, tests et support.
6. Réaliser les revues sécurité, conformité et opérationnelles.
7. Obtenir les preuves du propriétaire et l'approbation explicite avant merge, dépense, intégration réelle ou déploiement.

## Limites de cet audit

Audit documentaire uniquement. Aucun test du dépôt n'a été exécuté depuis cet audit ; les résultats CI cités dans les documents sources se rapportent à leurs commits respectifs. Aucun fichier existant n'a été déplacé, supprimé ou réécrit. Aucun agent n'a été lancé.
