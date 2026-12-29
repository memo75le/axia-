## Résumé

<!-- Ce que fait la PR, en 2–4 lignes -->

## Type

- [ ] Correction (`fix`)
- [ ] Nouvelle fonctionnalité (`feat`)
- [ ] Documentation (`docs`)
- [ ] CI / outillage (`ci`, `chore`)

## Risques

<!-- [ALERTE] / [HYPOTHÈSE] / [À FOURNIR] -->

## Tests exécutés

- [ ] `npm run check && npm run check:backend && npm run check:platforms && npm test`
- [ ] `cd backend && PYTHONPATH=. pytest -q` (si backend modifié)
- [ ] `python -m unittest discover -s orchestration/tests -v` (si orchestration modifiée)
- [ ] `python3 scripts/check_public_catalogue.py` (si catalogue modifié)
- [ ] `cmake -S native/cpp -B build && ctest --test-dir build` (si natif modifié)

Commande(s) et résultat(s) :

## Retour arrière

<!-- Procédure de retour arrière -->

## Checklist

- [ ] Aucun secret ni donnée réelle dans la PR
- [ ] Une tâche = une branche = une PR (pas de push direct sur `main`)
- [ ] Documentation mise à jour si nécessaire
- [ ] Aucune revendication de disponibilité sans preuve
