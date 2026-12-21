# Architecture des quatre pôles internes

- Version : 2.0
- Statut : architecture cible documentée ; réalisation technique progressive
- Date : 2026-12-13
- Source métier : AXIA GROUP — Projet Total
- Décision : quatre regroupements techniques internes (Pôles A à D), vingt mégapôles conservés.

## 1. Principe directeur

Le catalogue source décrit une holding numérique organisée en 20 mégapôles, 138 sous-plateformes annoncées et des couches transverses N0 à N12. Le présent dépôt distingue **20 plateformes publiques AXIA** et **quatre pôles internes** de gouvernance. Le registre canonique des plateformes est `src/platforms.js` ; voir `PUBLIC-PLATFORM-REGISTER.md`. Cette simplification ne supprime aucun mégapôle : les vingt domaines d'origine restent identifiés, gouvernés et séparables.

Les quatre pôles sont des regroupements internes de gouvernance et de parcours. Ils ne remplacent pas les vingt plateformes publiques. Elles ne sont pas quatre monolithes de données. Chaque mégapôle conserve son propriétaire, ses règles, ses données, ses habilitations, ses contrats et sa feuille de route.

## 2. Les quatre plateformes

| Pôle interne | Périmètre | Plateformes publiques |
|---|---|---|
| Pôle A | Économie, finance, assurance, commerce et loisirs | MP01, MP02, MP16, MP19 |
| Pôle B | Santé, science, éducation, social et exploration | MP03, MP04, MP05, MP18, MP20 |
| Pôle C | Technologie, intelligence, territoire, industrie, énergie, planète et mobilité | MP06, MP07, MP08, MP10, MP11, MP13, MP14 |
| Pôle D | Communication, médias, défense, souveraineté et institutions | MP09, MP12, MP15, MP17 |

## 3. Missions et modules

### Pôle A — Économie et échanges

**Mission :** organiser les services financiers, assurantiels et commerciaux dans une expérience commune.

- Finance : banque, comptes, paiements, cartes, Mobile Money, virements, marchés, crédit, investissement, fintech, comptabilité, trésorerie et économie.
- Assurance : vie, non-vie, réassurance et courtage.
- Commerce : marketplace, e-commerce, POS, catalogue, vendeurs, stocks, prix, commandes, achats, facturation, CRM, fidélité, retours, SAV, B2B, restauration, hôtellerie, tourisme, réservation, billetterie, livraison et commissions.
- Loisirs : sport, fitness, tourisme, activités et services de loisirs.

**Frontières :** Finance reste l'unique système de référence des paiements, écritures, remboursements et règlements. Commerce gère les opérations marchandes, pas les fonds. Assurance conserve ses contrats, sinistres et règles propres.

### Pôle B — Personnes, santé et connaissance

**Mission :** réunir les parcours de santé, d'apprentissage, de recherche et d'accompagnement humain.

- Santé : établissements, médecine, pharmacie, imagerie, laboratoires, télémédecine, psychologie, vétérinaire et dossiers patients.
- Science : génomique, biotechnologie, recherche clinique et fondamentale, drug design et humanités.
- Éducation : scolaire, universités, formation professionnelle, EdTech, inclusion et petite enfance.
- Social : RH, retraite, famille, handicap, seniors, logement, insertion et associations.
- Exploration : physique, espace, océans, archéologie, sociétés et éthique.

**Frontières :** les dossiers de santé, scolaires, sociaux et scientifiques restent cloisonnés. Consentement, habilitations, confidentialité, protection des mineurs et gouvernance de recherche sont définis séparément.

### Pôle C — Technologie et monde physique

**Mission :** fournir les outils numériques et les systèmes nécessaires à la conception, la construction, la production, l'énergie et la mobilité.

- Tech : IT, réseaux, cloud souverain, cybersécurité, DevTools, open source et quantique.
- Intelligence : données, IA, AI Studio, agents, 3D, ingénierie, neurotech et observabilité.
- Territoire : BTP, génie civil, immobilier, urbanisme, architecture, artisanat et matériaux.
- Industrie : usines 4.0, naval, automobile, ferroviaire, textile, agro-industrie et robotique.
- Énergie : réseaux, oil & gas, e-fuels, mines, chimie et matériaux.
- Planète : agriculture, pêche, forêt, alimentation, environnement, climat, eau et déchets.
- Mobilité : route, rail, air, mer, transport urbain, logistique, autonomie, cartographie et flottes.

**Frontières :** segmentation stricte entre IT et OT, protection des infrastructures critiques, séparation des données opérateurs, géographiques, industrielles et énergétiques.

### Pôle D — Communication et institutions

**Mission :** fournir les espaces de communication, de création, de diffusion et de gouvernance collective.

- Connect : télécommunications, messagerie, communautés, super-app, XR et spatial.
- Média : presse, édition, cinéma, Film Factory, streaming, audio, gaming, culture, créateurs et publicité.
- Défense : aérospatial, défense, renseignement et souveraineté.
- État : administration, élections, diplomatie, police, justice et relations internationales.

**Frontières :** les espaces médias, communications, administratifs et défense sont isolés par rôle, finalité, habilitation et infrastructure. Aucun accès automatique entre espaces publics et systèmes sensibles.

## 4. Matrice de conservation des 20 mégapôles

| Code | Domaine source | Plateforme KIMIA | Sous-domaines identifiés |
|---|---|---|---|
| MP01 | Finance | Pôle A | Banque, marchés, crédit, investissement, crypto, fintech, comptabilité, économie |
| MP02 | Assurance | Pôle A | Vie, non-vie, réassurance, courtage |
| MP03 | Santé | Pôle B | Hôpitaux, médecine, pharmacie, imagerie, laboratoires, télémédecine, psychologie, vétérinaire |
| MP04 | Science | Pôle B | Drug design, génomique, biotech, clinique, recherche, humanités |
| MP05 | Éducation | Pôle B | Scolaire, supérieur, formation, EdTech, inclusion, petite enfance |
| MP06 | Territoire | Pôle C | BTP, génie civil, immobilier, urbanisme, architecture, artisanat, matériaux |
| MP07 | Tech | Pôle C | IT, cloud, cybersécurité, DevTools, réseaux, open source, quantique |
| MP08 | Intelligence | Pôle C | Data, IA, AI Studio, 3D, ingénierie, neurotech |
| MP09 | Connect | Pôle D | Télécommunications, super-app, XR et spatial |
| MP10 | Industrie | Pôle C | Usines 4.0, naval, automobile, ferroviaire, textile, agro-industrie, robotique |
| MP11 | Énergie | Pôle C | Énergie, réseaux, oil & gas, e-fuels, mines, chimie, matériaux |
| MP12 | Défense | Pôle D | Aérospatial, défense, renseignement, souveraineté |
| MP13 | Planète | Pôle C | Agriculture, pêche, forêt, alimentation, environnement, climat, eau, déchets |
| MP14 | Mobilité | Pôle C | Route, rail, air, mer, urbain, logistique, mobilité autonome |
| MP15 | Média | Pôle D | Presse, édition, cinéma, streaming, audio, gaming, culture, créateurs, publicité |
| MP16 | Commerce | Pôle A | Retail, e-commerce, mode, restauration, hôtel, artisanat, services pro, B2B |
| MP17 | État | Pôle D | Administration, élections, diplomatie, police, justice, international |
| MP18 | Social | Pôle B | RH, retraite, famille, handicap, seniors, logement, insertion, associations |
| MP19 | Loisirs | Pôle A | Tourisme, loisirs, sport, forme et services |
| MP20 | Exploration | Pôle B | Physique, espace, océans, archéologie, sociétés, éthique |

## 5. Architecture transverse

Les quatre plateformes réutilisent les services communs du groupe sans fusionner leurs données :

- **AXIA ID** : identité, authentification, rôles, consentements et MFA.
- **AXIA Gateway** : routage API, versionnement, quotas et politiques d'accès.
- **AXIA Data** : catalogues, schémas, qualité, classification et gouvernance.
- **AXIA AI Studio** : modèles, agents, évaluations, garde-fous et supervision.
- **AXIA Search** : recherche avec filtrage des résultats selon les autorisations.
- **AXIA Notify** : notifications et préférences.
- **AXIA Documents** : contrats, factures, signatures et archivage.
- **AXIA Audit & Security** : journaux, détection, incidents et observabilité.

## 6. Cœur financier central

Tous les parcours payants passent par AXIA Finance : commande, réservation, facture ou inscription → intention de paiement → fournisseur autorisé → notification serveur vérifiée → statut confirmé → rapprochement et écriture.

Les autres plateformes ne possèdent pas de ledger, de portefeuille ou de passerelle de paiement concurrente. Mobile Money, cartes, virements, portefeuille et réseau d'agents sont des moyens candidats à connecter ; aucun n'est déclaré actif dans ce dépôt.

## 7. Canaux et produits

- AXIA Hub : point d'entrée global.
- Chaque KIMIA dispose d'une interface web responsive et d'un espace dans le Hub.
- Les sous-plateformes sont des modules métier ; elles ne deviennent pas automatiquement des applications indépendantes.
- Une application dédiée est créée lorsqu'un besoin mobile, terrain, hors-ligne, matériel ou réglementaire le justifie.
- Les agents IA sont enregistrés avec identité, capacités, outils, permissions, garde-fous, tests et supervision.

## 8. État réel de réalisation

| Élément | État |
|---|---|
| Catalogue des 20 mégapôles | Présent dans le registre |
| 4 pôles internes | Modélisées dans le frontend et la documentation |
| 138 sous-plateformes annoncées | Total déclaré par le document source ; inventaire détaillé à importer et vérifier |
| Finance et modules commerciaux | Modélisés ; fournisseurs non connectés |
| Interfaces web | Prototype de navigation |
| APIs, bases de données et microservices métier | À construire ou importer |
| Agents IA opérationnels | Non connectés |
| Paiements réels | Désactivés |
| Déploiement public | Non effectué par ce commit |

**Règle de vérité :** un module listé ou une connexion documentée n'est pas un service opérationnel. Aucun service n'est déclaré actif sans propriétaire, contrat, endpoint, authentification, tests, supervision et validation requise.

## 9. Sources et limites

Le document AXIA GROUP — Projet Total confirme l'organisation cible en 20 mégapôles, 138 sous-plateformes annoncées et couches N0 à N12. Les descriptions détaillées disponibles sont reprises ici. Le détail exhaustif des 138 sous-plateformes n'étant pas intégralement présent dans les éléments consultés, aucun nom manquant n'est inventé : le registre doit être complété à partir des catalogues sources originaux.


## 10. Audit du nombre de sous-plateformes

Un contrôle arithmétique des volumes indiqués par méga-pôle dans le document source révèle un écart : les 20 nombres annoncés totalisent **140**, alors que le récapitulatif général annonce **138**. Le détail nominatif des huit sous-plateformes MP01 Finance est disponible ; les autres pôles sont encore décrits principalement par leurs capacités et volumes annoncés.

Le dépôt ne présente donc pas les 138 comme un inventaire exhaustif déjà importé. Les totaux KIMIA calculés à partir des nombres par pôle sont : Pôle A = 25, Pôle B = 40, Pôle C = 50, Pôle D = 25, soit 140. L'écart de deux unités doit être arbitré à partir du catalogue métier officiel. Voir [l'audit de réconciliation](INVENTORY-RECONCILIATION.md).

L'arborescence AXIA_IMPERIUM_KIMIA_GLOBAL est conservée comme référentiel technique complémentaire : ses systèmes, applications, composants et dossiers ne sont pas assimilés automatiquement à des sous-plateformes métier.
