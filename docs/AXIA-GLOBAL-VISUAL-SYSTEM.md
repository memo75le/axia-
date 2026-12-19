# AXIA — système visuel global

**Statut :** fondation visuelle à intégrer progressivement. Cette livraison ne signifie pas que les 98 sites, 74 applications et 22 plateformes sont déjà tous modifiés ou publiés.

## Direction artistique

Une seule signature AXIA, plusieurs expressions métiers : bleu nuit / noir profond, or champagne en accent, bleu électrique et cyan pour les signaux numériques. Les interfaces doivent être premium, lisibles, vivantes et sobres — jamais surchargées d'effets.

- **Applications et consoles :** thème sombre, panneaux profonds, navigation structurée, zones de travail nettes.
- **Sites publics :** fonds clairs, typographie éditoriale, espaces généreux, accents bleu nuit et or.
- **Portails professionnels et API :** densité fonctionnelle, états explicites, tableaux et diagnostics prioritaires.
- **Mobile :** mêmes repères, composants empilés, interactions tactiles et animations allégées.

## Formes, coins et zones

- Cartes principales : rayon 18–28 px ; grands espaces héro : 28–36 px.
- Coins-signature : petit filet doré sur un angle, jamais quatre bordures décoratives simultanées.
- Zones : fond différencié, padding généreux, séparation claire entre contenu, navigation et actions.
- Surfaces : transparence légère et dégradés discrets, contraste texte/fond toujours prioritaire.
- Objets 3D : placés dans les zones héro, d'accueil ou de présentation produit, jamais derrière un formulaire dense ou un tableau critique.

## Langage 3D et animation

- Objets flottants, sphères, anneaux orbitaux, cartes en profondeur, maquettes d'appareils et formes géométriques.
- Animation lente et douce au repos ; réaction légère au survol sur ordinateur ; aucune animation obligatoire pour comprendre ou terminer une tâche.
- Les animations doivent être décoratives et non bloquantes : pas de mouvement sur les confirmations de paiement, saisies sensibles ou données financières.
- Respect obligatoire de `prefers-reduced-motion`, performance mobile, chargement différé des scènes lourdes et solution statique de remplacement.
- Préférer CSS 3D pour les éléments simples ; réserver WebGL/Three.js aux expériences qui justifient réellement le coût de performance.

## Expressions par domaine

| Domaine | Signature visuelle / objet 3D |
|---|---|
| Finance & Assurance | anneaux précis, cartes, sphère métallique, graphiques sobres |
| Santé & Social | formes douces, halo cyan, objets organiques et rassurants |
| Science & Exploration | molécules, orbites, globe, particules limitées |
| Éducation | livres, cubes modulaires, schémas animés |
| Territoire & État | globe, cartes topographiques, maquette urbaine |
| Tech & Intelligence | nœuds connectés, circuits, prismes, réseau de données |
| Industrie & Énergie | turbine stylisée, volumes mécaniques, flux lumineux |
| Planète & Mobilité | globe, trajectoires, véhicules stylisés |
| Connect & Média | ondes, réseau de points, rubans audio-visuels |
| Défense | géométrie technique sobre, cartographie abstraite ; pas d'imagerie agressive |
| Commerce & Loisirs | produits en vitrine 3D, formes conviviales, scènes immersives |

Cette table guide la direction artistique ; les objets finaux et les actifs de marque restent à valider par domaine.

## Familles de composants partagés

1. Navigation : barre supérieure, menu latéral, menu mobile, fil d'Ariane.
2. Contenu : hero, zone éditoriale, panneau, carte, grille, liste, tableau.
3. Données : KPI, graphique, état vide, chargement, erreur, statut.
4. Actions : bouton principal, secondaire, danger, confirmation, raccourci.
5. Expérience : scène 3D, halo, objet flottant, reveal au défilement, transition de page.

## Règles de cohérence

- Le logo AXIA, les espacements, les rayons, les états et la typographie restent communs.
- L'objet 3D, la couleur secondaire et le contenu héro changent selon le métier.
- Une plateforme peut avoir plusieurs sites et apps, mais elle réutilise les mêmes composants.
- Les 194 interfaces cibles sont classées par familles de modèles ; on ne crée pas 194 systèmes graphiques séparés.
- Toute donnée de démonstration doit être identifiée. Aucun chiffre d'exploitation, tarif, agrément ou statut ne doit être inventé.

## Intégration progressive

1. Valider les tokens et la vitrine de composants.
2. Appliquer la base aux consoles et portails clients.
3. Décliner les modèles de sites publics, plateformes métier et apps mobiles.
4. Migrer les interfaces par lots, avec tests visuels, accessibilité et performance.
5. Connecter ensuite les données et fonctions réelles via les services approuvés.

## Livrables de cette branche

- `packages/axia-design-system/tokens.css` : tokens, surfaces, coins, zones, animations et primitives 3D CSS.
- `apps/axia-design-system-showcase/index.html` : vitrine autonome de démonstration.
- Ce document : règles d'usage et matrice des expressions métier.

**Limite :** ce lot crée la fondation réutilisable et une vitrine ; il ne modifie pas automatiquement chaque site, plateforme ou application et ne constitue pas un déploiement.
