# AXIA IMPERIUM KIMIA GLOBAL

Socle de préparation technique multi-produits du groupe AXIA.

> Version de travail : présentation web et navigation multi-produits. Ce dépôt ne prouve pas la mise en production des services financiers, de paiement, d'identité ou d'IA.

## Premier lot
- AXIA Groupe : site institutionnel.
- AXIA Hub : portail de navigation.
- AXIA Pilot : espace de pilotage de démonstration.
- KimiaPay : parcours informatif, sans opération financière réelle.
- AFRI-K Shop : vitrine catalogue, sans paiement.
- AXIA Services : catalogue fonctionnel et domaines d'intégration.

## Démarrage
Aucune dépendance d'exécution n'est nécessaire. Ouvrir `index.html` dans un navigateur. Les contrôles se lancent avec `npm test` et `npm run check` (Node.js 20+).

## Règles de travail
- Ne pas inventer les chemins API : importer et vérifier les sources originales avant de générer les contrats.
- Ne jamais présenter une transaction simulée comme réelle.
- Ne jamais placer de secrets dans le frontend.
- L'arborescence officielle AXIA reste la référence ; ce socle est isolé jusqu'au rapprochement avec la V5.
- Aucun changement n'est fusionné dans `main` sans revue et validation humaine.

Le projet est compatible avec un hébergement statique. Un déploiement réel nécessite les accès et validations du propriétaire. Voir `docs/`.
