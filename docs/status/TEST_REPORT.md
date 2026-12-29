# AXIA — Rapport de tests et d'intégration continue

**Date du relevé :** 29 décembre 2026
**Dépôt :** `memo75le/axia-` · **Commit de référence sur `main` :** `f406329946a36cc23c7fb605ebc88408087c24e9`
**Objet :** répondre à l'issue #7 (pôle QA/DevOps — rendre la CI fiable) avec des preuves reproductibles.

## 1. Workflows et dernier résultat sur `main`

| Workflow | Fichier | Dernier run sur `main` | Conclusion | Commit |
|---|---|---|---|---|
| AXIA structure check | `.github/workflows/structure-check.yml` | 26/12/2026 | ✅ succès | `f4063299` |
| AXIA quality checks | `.github/workflows/quality.yml` | 26/12/2026 | ✅ succès | `f4063299` |
| AXIA backend tests | `.github/workflows/backend-tests.yml` | 25/12/2026 | ✅ succès | `59b98e09` |
| AXIA model registry checks | `.github/workflows/ai-models.yml` | 25/12/2026 | ✅ succès | `6330efe1` |
| AXIA polyglot smoke | `.github/workflows/polyglot-smoke.yml` | 21/12/2026 | ✅ succès | `f2f39929` |
| AXIA orchestration tests | `.github/workflows/orchestration-tests.yml` | déclenché par `orchestration/**` | ✅ sur la tête de `axia/streaming-orchestrator-3413-v1` (`45b2fd32`) | `45b2fd32` |
| AXIA native C++ build and tests | `.github/workflows/native-cpp.yml` (PR #65) | 29/12/2026 | ✅ succès | `1285f817` |

## 2. Échecs constatés et traitement

| Run | Workflow | Branche / commit | Cause | Traitement |
|---|---|---|---|---|
| 51894709582 | AXIA orchestration tests | `axia/streaming-orchestrator-3413-v1` @ `1ab956b8` (26/12) | test de branche antérieur au durcissement du moteur (`t1: source_ids and record_ids or segment_uri are required`) | relancé le 29/12 : échoue toujours sur ce commit intermédiaire ; le commit suivant `45b2fd32` du même auteur passe. Aucun impact sur `main`. |
| 51894712525 | AXIA orchestration tests | `axia/streaming-orchestrator-3413-v1` @ `cd5c94f6` (26/12) | idem | idem |

Aucun run rouge non expliqué ne reste sur `main` au 29/12.

## 3. Commandes reproductibles (exécutées par la CI, pas par un poste local)

```bash
# Qualité et contrats (quality.yml)
python scripts/validation/validate_repo.py
npm run check && npm run check:backend && npm run check:platforms && npm test

# Backend + PostgreSQL (backend-tests.yml, service postgres:16)
cd backend && PYTHONPATH=. pytest -q

# Orchestration (orchestration-tests.yml)
python -m json.tool orchestration/models/catalog-27.json
python -m unittest discover -s orchestration/tests -v

# Catalogue public (structure-check.yml)
python3 scripts/check_public_catalogue.py

# Composants C++ natifs (native-cpp.yml, PR #65)
cmake -S native/cpp -B native/cpp/build -DCMAKE_BUILD_TYPE=Release
cmake --build native/cpp/build --parallel
ctest --test-dir native/cpp/build --output-on-failure
```

## 4. Contrôles recommandés (à ajouter, coût nul)

- [ ] Une passe CI unique regroupant `npm test`, `check`, `check:backend`, `check:platforms`, `check:company` (déjà répartis entre workflows).
- [ ] Contrôle anti-doublon de l'arborescence générée : comparer les dossiers de `AXIA_IMPERIUM_KIMIA_GLOBAL/` au registre (cf. doublons `9.collecte` / `collecte` corrigés dans la PR #62).
- [ ] Contrôle « aucun secret » : grep des motifs `ghp_`, `github_pat_`, `sk-`, `BEGIN PRIVATE KEY` sur la diff.
- [ ] Extension de `scripts/check_public_catalogue.py` au cas API (chaque `MP01`–`MP20` conserve son logo après fusion, cf. PR #26).

## 5. Limites

Ce rapport est établi à partir des runs GitHub Actions et des journaux d'exécution du dépôt. Aucun environnement de production n'est revendiqué, aucun déploiement n'a été tenté.
