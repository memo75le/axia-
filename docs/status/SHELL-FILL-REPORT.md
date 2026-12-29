# AXIA — Rapport de remplissage des coquilles vides

**Date :** 2026-12-29  
**Script :** `scripts/fill-shells/fill_shells.py`  
**Statut :** toutes les entrées restent `SCAFFOLD_ONLY` ; aucun contrat métier n'est inventé.

## Comptage par type

| Extension | Fichiers remplis |
|---|---|
| `(sans extension)` | 1 |
| `.1_banques` | 1 |
| `.1_collecte` | 1 |
| `.1_rgpd` | 1 |
| `.1_unitaires` | 1 |
| `.2_analyse` | 1 |
| `.2_bceao` | 1 |
| `.2_integration` | 1 |
| `.2_telecoms` | 1 |
| `.3_centif` | 1 |
| `.3_dashboards` | 1 |
| `.3_e2e` | 1 |
| `.3_gouvernements` | 1 |
| `.4_contrats` | 1 |
| `.4_entreprises` | 1 |
| `.4_ia_predictive` | 1 |
| `.4_securite` | 1 |
| `.5_charge` | 1 |
| `.5_data_warehouse` | 1 |
| `.5_propriete_intellectuelle` | 1 |
| `.conf` | 1 |
| `.go` | 1 |
| `.hcl` | 1 |
| `.html` | 3 |
| `.java` | 1 |
| `.js` | 2 |
| `.kt` | 1 |
| `.md` | 7 |
| `.php` | 1 |
| `.py` | 438 |
| `.rs` | 1 |
| `.sh` | 8 |
| `.swift` | 1 |
| `.tf` | 3 |
| `.tsx` | 1 |
| `.txt` | 2 |
| `.yaml` | 27 |
| `.yml` | 10 |

## Règles appliquées

- seuls les fichiers portant encore le marqueur `AXIA SCAFFOLD ONLY` sont modifiés ;
- `.py` : docstring de contrat + `STATUS = "SCAFFOLD_ONLY"`, aucune logique métier ;
- `.sh` : scripts sûrs qui n'écrivent rien (`deploy`, `install`, `restore` refusent et sortent en 2) ;
- `.tf` / `.yml` / `.yaml` : squelettes sans ressource, sans provider, sans secret ;
- modèles SMS/e-mail, locales, configs : variables `{{...}}` et valeurs `[À FOURNIR]` ;
- `.go/.rs/.js/.php/.java/.kt/.swift` : types minimaux sans opération réseau.

## Suite

Chaque coquille reste à implémenter avec contrat, tests et preuve (voir `AGENTS.md`).
Un fichier rempli n'est pas une fonction opérationnelle.
