# AXIA — Audit de classement complet du dépôt

- Dépôt : `memo75le/axia-`
- Branche de référence auditée : `main`
- Commit audité : `6a253de8e95f37af8091a28a6af91f5c4f0ca777`
- Date de l'inventaire : 21 décembre 2026
- Périmètre : arbre GitHub récursif complet, non tronqué.

## 1. Mesure réelle du dépôt

| Indicateur | Résultat |
|---|---:|
| Entrées Git (fichiers + dossiers) | 3145 |
| Fichiers suivis | 1790 |
| Dossiers | 1355 |
| Fichiers vides | 694 |
| Fichiers dans le grand arbre historique AXIA_IMPERIUM_KIMIA_GLOBAL | 738 |
| Fichiers dans architecture/ | 647 |
| Fichiers dans apps/ | 22 |
| Fichiers dans backend/ | 85 |
| Fichiers dans platforms/ | 100 |

L'inventaire complet, chemin par chemin, est dans [REPOSITORY-FILE-MAP.csv](./REPOSITORY-FILE-MAP.csv). Les tailles et SHA de blobs sont relevés depuis GitHub ; les statuts de revue sont des classifications de tri, pas des validations fonctionnelles.

## 2. Classement canonique retenu

| Domaine | Emplacement de référence | Contenu à y conserver |
|---|---|---|
| Gouvernance du dépôt | racine, `.github/`, `AGENTS.md` | règles de contribution, CI, agents de développement |
| Applications | `apps/` | Catalogue, Console, Console-Dev, entités, prototypes et applications livrables |
| Backend | `backend/` | API, noyau KIMIA, domaines, authentification, RBAC, registres, adaptateurs |
| Plateformes métier | `platforms/MP01…MP20/` | fiches, contrats, domaines et tests propres à chaque plateforme |
| Services transverses | `services/` | identité, gateway, audit, billing, fichiers, notifications, organisations, recherche, temps réel, orchestration IA |
| Bibliothèques partagées | `packages/` | composants, contrats et utilitaires réutilisables |
| Données | `database/` | migrations, schémas, seeds et contrats de données |
| Frontend et registres | `src/` | shell public historique, registre écosystème, entités, architecture paiement, identité visuelle |
| Infrastructure | `infra/`, `toolchains/`, `.devcontainer/`, `docker-compose.yml` | environnements, images, outils, exécution locale |
| Sécurité et conformité | `security/` | politiques, modèles de menace, conformité |
| Observabilité | `observability/` | métriques, logs, traces et alertes |
| Tests et qualité | `tests/`, `backend/tests/` | tests unitaires, intégration, contrats, E2E |
| Automatisation | `automation/`, `scripts/`, `.github/workflows/` | générateurs, contrôles, sauvegarde, CI |
| Documentation de référence | `docs/` | architecture canonique, décisions, état réel, guides, sources |
| Architecture historique | `architecture/` | nomenclature documentaire des systèmes 00–55 |
| Sources historiques complètes | `AXIA_IMPERIUM_KIMIA_GLOBAL/` | arborescence historique et code hérité à préserver et auditer |
| Sources importées | `A_IMPORTS/` | documents et code d'origine, jamais écrasés par une synthèse |
| Anciennes zones parallèles | `B_BACKEND/`, `C_FRONTEND/`, `D_INFRASTRUCTURE/` | zones candidates à réconciliation, pas à supprimer sans analyse |
| Mission Hermès | `HERMES_AUTONOMOUS_MISSION.md`, `docs/hermes/`, `scripts/hermes/` | mandat, limites, installation et exécution locale |

## 3. Invariants d'architecture

1. Les 20 plateformes MP01–MP20 sont le registre des domaines publics AXIA.
2. Les 4 pôles A–D regroupent les plateformes ; ils ne remplacent pas leurs identifiants.
3. Les 12 entités commerciales ont leur registre propre ; elles ne sont ni les 20 plateformes ni automatiquement des sociétés juridiques constituées.
4. Les systèmes historiques 00–55 restent une nomenclature distincte, conservée sous `architecture/` pour la référence et sous `AXIA_IMPERIUM_KIMIA_GLOBAL/` pour les sources historiques.
5. Les trois espaces principaux sont AXIA Catalogue, AXIA Console et AXIA Console-Dev. AXIA Lab est rattaché à Console-Dev et aux services techniques.
6. MP01 AXIA Finance reste l'autorité unique des paiements, transferts, remboursements, règlements et du grand livre ; pas de portefeuille ou grand livre concurrent dans les autres plateformes.
7. Un chemin, un README ou un prototype ne prouve pas qu'une fonctionnalité est opérationnelle.

## 4. Désordre constaté — éléments concrets

- Deux arbres portent la nomenclature 00–55 : `architecture/` (référence structurée) et `AXIA_IMPERIUM_KIMIA_GLOBAL/` (sources historiques et prototypes). Ils ont des rôles différents, mais la frontière doit être explicitée.
- Quatre familles principales coexistent : `apps/`, `C_FRONTEND/`, des interfaces sous l'arbre historique, et le shell `src/` + `index.html`. Il faut établir l'application propriétaire de chaque interface avant de déplacer quoi que ce soit.
- Le backend et les services sont répartis entre `backend/`, `B_BACKEND/`, `services/` et des composants sous l'arbre historique.
- L'infrastructure est répartie entre `infra/`, `D_INFRASTRUCTURE/`, `toolchains/`, les scripts historiques et plusieurs fichiers Docker Compose.
- Les sources originales `A_IMPORTS/` et les documents consolidés `docs/source-of-truth/` contiennent des contenus proches. Ils doivent être comparés par contenu, provenance et date, pas fusionnés sur la seule ressemblance du nom.
- 694 fichiers sont vides, dont de nombreux `.gitkeep` et fichiers Python historiques. Les marqueurs `.gitkeep` sont intentionnels ; les fichiers de code vides doivent être marqués « emplacement réservé » et ne pas être comptés comme implémentations.
- Plusieurs noms de fichiers récurrents (`README.md`, `main.py`, `api.py`, `domain.py`, `flow.py`, `report.py`, `client.py`) sont normaux dans des modules séparés ; un même nom n'est pas une preuve de doublon.
- Les grands fichiers sources (par exemple `AXIA_MEGA_CODE_NOTION.txt`, l'arborescence source importée et les dossiers techniques) doivent rester intacts jusqu'à une comparaison détaillée.

## 5. Plan de rangement — ordre obligatoire

### Phase A — inventaire (effectuée)
- Capture de l'arbre GitHub complet au commit indiqué.
- Classification de chaque fichier dans le CSV.
- Mesure des fichiers vides, des grandes sources et des zones parallèles.

### Phase B — réconciliation (à faire ensuite)
- Comparer `A_IMPORTS/` à `docs/source-of-truth/` et aux sources historiques.
- Comparer les implémentations réelles entre `backend/`, `B_BACKEND/` et les prototypes historiques.
- Comparer `apps/`, `C_FRONTEND/`, `src/` et les interfaces historiques.
- Comparer les générateurs et scripts dans `scripts/`, `automation/` et les scripts historiques.
- Relever imports, chemins relatifs, workflows CI, Docker, scripts et références documentaires avant chaque déplacement.
- Construire une matrice « fichier source → destination canonique → imports/consommateurs → tests → décision ».

### Phase C — déplacements contrôlés (non effectués dans cet audit)
- Déplacer uniquement les fichiers dont la destination et les dépendances sont démontrées.
- Préserver les historiques Git via des commits de renommage/déplacement.
- Mettre à jour imports, workflows, Docker, documentation et scripts dans le même lot.
- Exécuter les contrôles structure, backend, plateformes et tests concernés après chaque lot.
- Garder une zone d'archive explicite pour les prototypes et versions historiques, sans supprimer les sources.

### Phase D — clôture
- Publier le nouvel arbre canonique et son registre de correspondance.
- Vérifier que chaque fichier suivi est classé, que les liens sont valides et que les tests passent.
- Ne déclarer le rangement achevé qu'après revue de la PR et validation des résultats.

## 6. Décision de sécurité

Cet audit ne déplace, ne supprime et ne réécrit aucun fichier existant. Il crée une carte de classement exhaustive et un plan de réconciliation. Les déplacements physiques constituent une étape distincte : ils exigent d'abord la preuve des dépendances et des tests pour ne pas casser les applications ni perdre les sources originales.

## 7. Références de conception

- `docs/architecture/AXIA_CANONICAL_ARCHITECTURE.md`
- `docs/AXIA-ARBORESCENCE-DETAILLEE.md`
- `docs/AXIA-PLATEFORMES-MP01-MP20.md`
- `docs/STATUS-REAL.md`
- `docs/REPOSITORY-TREE.md`
- `A_IMPORTS/Arborescence AXIA_IMPERIUM_KIMIA_GLOBAL(1).txt`
