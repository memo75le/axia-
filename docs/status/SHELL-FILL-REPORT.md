# AXIA — Rapport de remplissage des coquilles vides

**Date :** 2026-12-29  
**Script :** `scripts/fill-shells/fill_shells.py`  
**Statut :** toutes les entrées restent `SCAFFOLD_ONLY` ; aucun contrat métier n'est inventé.

## Comptage par type

| Extension | Fichiers remplis |
|---|---|
| `.py` | 230 |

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
