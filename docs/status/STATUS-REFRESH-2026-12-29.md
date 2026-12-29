# AXIA — Rafraîchissement d'état au 29 décembre 2026

**Dépôt :** `memo75le/axia-` · **Branche de référence :** `main` (dernier commit observé : `f406329946a36cc23c7fb605ebc88408087c24e9`, merge de la PR #54).
**Nature :** addendum correctif au `BUILD_INVENTORY.md` (21/12) et à `AXIA-COMPANY-COMPLETION-GATES.md` (22/12), dont certaines mentions sont périmées. Aucun statut opérationnel n'est revendiqué ici.

## 1. PR déjà fusionnées (à retirer des listes « ouvertes »)

| PR | Titre | État réel | Date de fusion |
|---|---|---|---|
| #31 | security: fail closed in legacy authentication | **fusionnée** | 25/12/2026 |
| #32 | audit: verify atomic AXIA platform matrix | **fusionnée** | 21/12/2026 |
| #33 | feat: integrate U-ARCH and UOS skill catalog | **fusionnée** | 21/12/2026 |
| #39 | feat(skills): add 54 AXIA agent skills | **fusionnée** | 21/12/2026 |
| #43 | Axia/codespaces connectors v1 | **fusionnée** | 21/12/2026 |
| #44 | fix(hermes): harden KIMIA gateway setup | **fusionnée** | 21/12/2026 |
| #45 | docs(axia): reconcile company overview and build inventory | **fusionnée** | 21/12/2026 |
| #48 | Intégration Codespaces AXIA — socle backend et connecteurs | **fusionnée** | 21/12/2026 |
| #50 | Audit et classement exhaustif du dépôt AXIA | **fusionnée** | 25/12/2026 |
| #54 | AXIA — agents métier pour les 20 plateformes | **fusionnée** | 26/12/2026 |

Conséquence : les lignes de `BUILD_INVENTORY.md` qui présentent #43, #44 et #45 comme « ouvertes » ou « brouillons » décrivent un état antérieur à leur fusion. Le contenu de ces branches est désormais sur `main` via les fusions ci-dessus.

## 2. Ce qui est désormais sur `main` (et ne doit plus être décrit comme absent)

- `backend/app/core/authentication.py` : vérification JWT RS256 (issuer/audience) + rattachement à une organisation ; exige un fournisseur OIDC réel configuré (sinon 503).
- `backend/app/core/authorization.py` : politique de refus par défaut, rôles (`owner`, `admin`, …) et permissions (`platform:read`, `system:operate`, `agent:run`…).
- `backend/app/core/gemini.py`, `agent_catalog.py`, `agents.py`, `navigation.py`, `platform_engineering.py`, `platform_tools.py`, `polyglot_catalog.py`, `runtime_primitives.py`, `sandra.py`.
- `backend/app/platforms/navigation_settings.py` : paramètres sandbox par plateforme (`GET/PUT /api/v1/platforms/{code}/settings`) — 5 niveaux, volatils en mémoire.
- L'ancienne mention « l'authentification, le RBAC … ne sont pas inclus » dans `backend/README.md` est corrigée dans cette PR : le code existe, mais un fournisseur OIDC réel et une revue sécurité restent requis avant toute exposition publique.

## 3. CI — état vérifié le 29/12

- Derniers runs sur `main` : `structure check` et `quality checks` au vert (26/12, commit `f4063299`) ; `backend tests` (25/12), `model registry checks` (25/12), `polyglot smoke` (21/12) au vert.
- Workflows présents : `quality`, `structure-check`, `backend-tests`, `kimia-llm-ci`, `orchestration-tests`, `polyglot-smoke`, `ai-models`, `axia-automation`, `axia-global-scaffold` (branche #62), `native-cpp` (PR #65).
- Les 2 échecs `AXIA orchestration tests` du 26/12 (runs sur la branche `axia/streaming-orchestrator-3413-v1`, commits intermédiaires `1ab956b8` et `cd5c94f6`) ont été relancés le 29/12 : ils échouent toujours **sur ces anciens commits** (`t1: source_ids and record_ids or segment_uri are required`, test antérieur au durcissement du moteur). Le commit suivant de la même branche (`45b2fd32`) passe ce même workflow au vert. Aucune régression sur `main`.
- Détail dans `docs/status/TEST_REPORT.md`.

## 4. PR ouvertes au 29/12 (16)

- **Base `main`** : #56 (300 tâches, fusionnable), #62 (arborescence, brouillon), #58 (fiches de remplissage), #61 (doublon de #62, en conflit).
- **Pile intermédiaire non fusionnée** : #12 → #13 → #14 → #15 → #16 → #17 → #18 → #19 → #20, plus #24 (`foundation/axia-core-v1`) et #35 (`axia/global-preparation-v1`). #12, #18 et #35 sont en conflit.
- **Nouvelles PR du 29/12** : #65 (socle C++ natif : moteur de paramètres, invariants du grand livre, générateur 86 000 paramètres) — CI verte.

## 5. Ce qui reste `[À FOURNIR]` (inchangé)

- Sources officielles AXIA V5 (`AXIA_SITES_NORME_5.zip`, `setup_part_01` à `setup_part_12`) — issue #3.
- Archive originale des routes API et des simulations — issue #4.
- Preuves juridiques, fournisseurs réels, OIDC de production, RLS multi-organisation, sauvegarde restaurée.

## 6. Règle de lecture

Ce fichier ne remplace pas `BUILD_INVENTORY.md` ni les gates : il en corrige les points datés. En cas de divergence, l'état GitHub du dépôt au jour de la lecture fait foi.
