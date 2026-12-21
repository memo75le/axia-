# AXIA — spécifications des 20 plateformes

- État : spécifications métier et frontières techniques de référence, non services opérationnels.
- Source : `docs/ECOSYSTEM-ARCHITECTURE.md`, `docs/PLATFORM-INTEGRATION-REGISTER.md` et `src/ecosystem.js`.
- Les quatre pôles sont des regroupements ; les 20 plateformes conservent leurs identités et frontières.

## Périmètre par plateforme

| Code | Plateforme | Périmètre documenté | Données à compartimenter |
|---|---|---|---|
| MP01 | AXIA Finance | Banque, paiements, ledger, crédit, marchés, investissement, comptabilité, trésorerie | Financières |
| MP02 | AXIA Assurance | Assurance vie/non-vie, réassurance, courtage | Identité, contrats, financières |
| MP03 | AXIA Santé | Établissements, médecine, pharmacie, imagerie, laboratoires, télémédecine, psychologie, vétérinaire | Santé, identité, consentement |
| MP04 | AXIA Science | Drug design, génomique, biotechnologie, recherche clinique/fondamentale, humanités | Recherche, santé, sensibles |
| MP05 | AXIA Éducation | Scolaire, supérieur, formation, EdTech, inclusion, petite enfance | Éducation, mineurs, identité |
| MP06 | AXIA Territoire | BTP, génie civil, immobilier, urbanisme, architecture, artisanat, matériaux | Localisation, propriété, commercial |
| MP07 | AXIA Tech | IT, cloud, cybersécurité, DevTools, réseaux, open source, quantique | Infrastructure, sécurité, technique |
| MP08 | AXIA Intelligence | Data, IA, agents, 3D, ingénierie, neurotech, observabilité | Données, modèles, technique |
| MP09 | AXIA Connect | Télécoms, messagerie, communautés, super-app, XR, spatial | Identité, communications, personnel |
| MP10 | AXIA Industrie | Usines 4.0, naval, automobile, ferroviaire, textile, agro-industrie, robotique | Industrielles, IoT, opérationnelles |
| MP11 | AXIA Énergie | Énergie, réseaux, oil & gas, e-fuels, mines, chimie, matériaux | Infrastructures critiques, industrielles |
| MP12 | AXIA Défense | Aérospatial, défense, renseignement, souveraineté | Restreintes, sécurité nationale |
| MP13 | AXIA Planète | Agriculture, pêche, forêt, alimentation, environnement, climat, eau, déchets | Environnement, localisation |
| MP14 | AXIA Mobilité | Route, rail, air, mer, transport urbain, logistique, autonomie, flottes | Localisation, transport, opérationnelles |
| MP15 | AXIA Média | Presse, édition, cinéma, Film Factory, streaming, audio, gaming, culture, créateurs, publicité | Contenus, personnel, commercial |
| MP16 | AXIA Commerce | Retail, e-commerce, mode, restauration, hôtellerie, artisanat, services pro, B2B | Commerciales, identité, références financières |
| MP17 | AXIA État | Administration, citoyens, élections, diplomatie, police, justice, international | Gouvernementales, restreintes, personnelles |
| MP18 | AXIA Social | RH, retraite, famille, handicap, seniors, logement, insertion, associations | Personnelles, sociales, identité |
| MP19 | AXIA Loisirs | Tourisme, loisirs, sport, fitness, activités | Personnelles, commerciales, localisation |
| MP20 | AXIA Exploration | Physique, espace, océans, archéologie, sociétés, éthique | Recherche, environnement, sensibles |

## Frontières communes
- Chaque plateforme possède son propre périmètre métier, ses règles et ses données.
- Les huit services transversaux sont des dépendances partagées, pas des propriétaires des données métier.
- AXIA ID gère identité et habilitations ; chaque domaine doit appliquer l'autorisation côté serveur.
- AXIA Data catalogue et gouverne les données ; il ne rend pas toutes les données accessibles à tous.
- AXIA AI Studio et AXIA Search doivent appliquer les permissions du domaine source.
- Les systèmes IT et OT, les infrastructures critiques, la défense, l'État, la santé, l'éducation et les données sociales nécessitent des cloisonnements renforcés.
- AXIA Finance est l'unique autorité de paiement et de comptabilisation. Les autres plateformes ne créent pas de ledger ou de portefeuille parallèle.

## État des contrats et responsabilités
- Propriétaire métier : **À désigner** pour chaque plateforme.
- Propriétaire technique : **À désigner** pour chaque plateforme.
- Contrats API : **À FOURNIR** ; les routes ne sont pas inventées dans ce lot.
- Schémas de données détaillés, règles de conservation et bases légales : à définir par domaine.
- Les capacités décrites sont des périmètres documentés, pas des fonctionnalités implémentées ou disponibles.

## Inventaire des sous-plateformes
La source annonce 138 sous-plateformes, tandis que la somme des volumes par mégapôle donne 140. Seuls les huit modules Finance sont nommés de façon suffisamment explicite dans la source consultée. Aucun inventaire nominatif des 138 n'est fabriqué ici. Le catalogue métier officiel reste requis pour arbitrer l'écart et importer les noms, propriétaires et descriptions manquants.

## Validation
- `npm test`
- `npm run check:backend`
- `npm run check:platforms`

Une validation réussie prouve la cohérence du registre de spécifications, pas la mise en production des plateformes.
