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

## Architecture consolidée AXIA
Le catalogue du premier lot expose maintenant une architecture cible de **4 plateformes KIMIA regroupant les 20 mégapôles**, avec les domaines d'origine conservés comme modules métier :
- [Architecture et matrice des 20 mégapôles](docs/ECOSYSTEM-ARCHITECTURE.md)
- [Registre des raccordements et conditions d'activation](docs/PLATFORM-INTEGRATION-REGISTER.md)

Le registre frontend est dans `src/ecosystem.js`. Le contrat central de paiement est défini dans `src/payment-architecture.js` : tous les paiements métier passent par AXIA Finance. La navigation `#/ecosystem`, `#/suite/kimia-1` à `#/suite/kimia-4` et `#/domaine/<id>` permet d'explorer les regroupements et le portefeuille Finance documenté. Le détail des 138 sous-plateformes reste à importer depuis le catalogue source complet.

**Important :** ces ajouts créent le catalogue et les liens de navigation du prototype. Ils ne créent pas à eux seuls les APIs, microservices, agents IA, connexions bancaires, fournisseurs de paiement, identités de production ou bases de données. Les raccordements restent inactifs tant que leurs contrats, accès, tests et validations ne sont pas fournis.


### Audit d'inventaire ajouté
- Vérification des 20 volumes par méga-pôle : la somme est de 140, tandis que le récapitulatif général annonce 138.
- Les huit sous-plateformes de MP01 Finance sont nommées dans la source ; les autres noms doivent être importés depuis le catalogue métier officiel.
- Ajout de `docs/INVENTORY-RECONCILIATION.md` avec les totaux par KIMIA et les règles pour éviter les doublons et les inventions.
- L'arborescence technique AXIA_IMPERIUM_KIMIA_GLOBAL est distinguée du catalogue des sous-plateformes métier.

### Identité visuelle 3D
- [Identité visuelle 3D des 20 mégapôles](docs/3D-VISUAL-IDENTITY.md) — style mixte et interactions animées.
- Le registre `src/visual-identity.js` définit un univers visuel spécifique pour chacun des 20 domaines. Les aperçus CSS proposent l'activation/désactivation de l'animation et le changement d'objet présenté, avec contrôles accessibles.
- Les pages de domaine affichent un aperçu CSS interactif ; les scènes WebGL/3D finales, les modèles et leurs intégrations métier restent à réaliser.

### Organisation des pages et ambiance visuelle
- Les pages métier privilégient le texte, les informations, les modules et les services.
- Les objets 3D sont regroupés dans une zone d'attraction facultative, après le contenu principal.
- Des arrière-plans vivants discrets (halos et particules) donnent une ambiance aux pages, avec adaptation mobile et respect de la réduction des animations.
