# Contribuer à AXIA Imperium Kimia Global

Ce dépôt prépare les produits numériques d'AXIA. Toute contribution suit `AGENTS.md` et les
règles ci-dessous.

## Règles non négociables

1. Lire `README.md`, `docs/DELIVERY-ROADMAP.md`, `docs/INTEGRATION-API.md` et
   `docs/SECURITY-BASELINE.md` avant toute tâche.
2. Ne pas modifier `main`, l'arborescence officielle ou les décisions d'architecture sans revue et
   validation du propriétaire.
3. Ne rien inventer : routes API, données d'entreprise, prestataires, prix, licences et
   approbations réglementaires sont `[À FOURNIR]` tant qu'une source ne les fournit pas.
4. Aucun secret, jeton privé ou donnée réelle de client dans le frontend ou les commits.
5. Les paiements, transferts, soldes et opérations sensibles restent désactivés.
6. Une tâche = une branche dédiée = une Pull Request documentée.
7. Ajouter tests et documentation avec chaque changement.
8. Signaler les hypothèses sous `[HYPOTHÈSE]`, les manques sous `[À FOURNIR]`, les risques sous
   `[ALERTE]`.
9. Statuts explicites : `SPECIFIED | IMPLEMENTED | TESTED | DEPLOYED | OPERATIONAL | BLOCKED`.
   Un fichier, une maquette ou un README ne prouve pas une fonction.

## Branches et Pull Requests

- Branche depuis `main` : `axia/<lot-court>` ou `docs/<sujet>`.
- Ne jamais pousser sur `main` directement.
- Une PR = un lot cohérent. Décrire : résumé, risques, tests exécutés (commandes + résultat),
  procédure de retour arrière, captures si interface.
- Aucun merge, déploiement, dépense ou changement de permissions sans accord explicite du
  propriétaire.

## Tests attendus

| Zone | Commande |
|---|---|
| Contrats Node | `npm run check`, `npm run check:backend`, `npm run check:platforms`, `npm test` |
| Backend Python | `cd backend && PYTHONPATH=. pytest -q` |
| Orchestration | `python -m unittest discover -s orchestration/tests -v` |
| Catalogue public | `python3 scripts/check_public_catalogue.py` |
| Structure | `python scripts/validation/validate_repo.py` |
| C++ natif | `cmake -S native/cpp -B native/cpp/build && cmake --build native/cpp/build && ctest --test-dir native/cpp/build` |

## Sécurité

Ne publiez jamais un secret dans une issue, une PR ou un commit. Un mot de passe, une clé ou un
jeton exposé doit être révoqué immédiatement. Voir `docs/SECURITY-BASELINE.md`.

## Contact

Le propriétaire du dépôt (`memo75le`) valide les décisions d'architecture et les fusions.
