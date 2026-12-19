# AXIA Backend V1 — registre et invariants

## Ce qui est livré dans ce lot
- Registre backend dérivé du catalogue canonique des 20 plateformes.
- Quatre suites techniques et huit services partagés référencés.
- Statuts connus : MP01 Finance, MP14 Mobilité et MP16 Commerce en développement ; les autres plateformes planifiées.
- Validateur automatisé et tests Node natifs.
- AXIA Finance reste l'unique système de référence des paiements.

## Limites
[HYPOTHÈSE] Le registre reflète les statuts de préparation connus au 18 décembre 2026 ; il ne constitue pas une preuve d'avancement opérationnel.

[À FOURNIR] Export original des routes API, contrats et schémas approuvés. Aucun chemin HTTP n'est créé dans V1.

[À FOURNIR] Responsables métiers et responsables de données pour chaque plateforme.

[ALERTE] Aucun backend métier, fournisseur de paiement, base de données ou service de production n'est activé par ce registre. Les paiements et opérations financières réelles restent désactivés.

## Vérification
- `npm test`
- `npm run check`
- `npm run check:backend`

La validation finale dépend des résultats CI sur la branche dédiée. Aucun merge ou déploiement n'est inclus.
