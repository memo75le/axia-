# AXIA — identité visuelle 3D par mégapôle

- Décision artistique : **style mixte**, adapté au domaine (réaliste/cinématique, holographique ou premium).
- Interaction : **animations automatiques et objets interactifs**.
- Couverture : 20 mégapôles, répartis dans les quatre plateformes KIMIA.
- Statut : registre de direction artistique et aperçu CSS interactif ; les scènes 3D finales restent à produire.

## Principes communs

1. Un univers visuel distinct par mégapôle ; pas de décor générique répété.
2. Les objets représentent les activités réelles du domaine.
3. Les animations racontent une action métier : battre, s'ouvrir, tourner, circuler, construire, protéger, explorer.
4. Les interactions sont explicites, accessibles au clavier et tactiles ; elles ne déclenchent aucune opération réelle.
5. Le rendu s'adapte à la taille et aux capacités du terminal, avec respect de `prefers-reduced-motion`.
6. Les effets décoratifs ne doivent jamais masquer les libellés, les prix, les alertes ou les actions.
7. Les données sensibles (santé, finance, défense, administration) ne sont jamais exposées dans une scène de démonstration.

## Direction artistique des 20 mégapôles

| ID | Domaine | Univers 3D | Objets et mouvements | Interaction proposée |
|---|---|---|---|---|
| MP01 | Finance | Premium monétaire | Pièces tournantes, portefeuille qui s'ouvre, billets, cartes, graphiques | Faire tourner une pièce, ouvrir le portefeuille, explorer les instruments |
| MP02 | Assurance | Cinématique protecteur | Bouclier autour d'une maison ou d'un véhicule | Choisir un bien et révéler ses protections |
| MP03 | Santé | Cinématique anatomique | Cœur animé, ADN, cellules, organes, imagerie | Faire pivoter un modèle anatomique et sélectionner une zone |
| MP04 | Science | Laboratoire holographique | Atomes, molécules, liaisons, microscope | Assembler une molécule et examiner ses composants |
| MP05 | Éducation | Pédagogique mixte | Livre qui s'ouvre, globe, modèles interactifs | Ouvrir un chapitre et manipuler un modèle |
| MP06 | Territoire | Maquette cinématique | Bâtiments, routes, quartiers, reliefs | Pivoter la maquette et afficher les couches urbaines |
| MP07 | Tech | Holographique technique | Puces, circuits, serveurs, réseaux | Suivre un flux et explorer les composants |
| MP08 | Intelligence | Holographique cognitif | Cerveau numérique, réseau neuronal, données | Sélectionner un nœud et voir ses relations |
| MP09 | Connect | Holographique réseau | Satellite, antenne, globe, ondes | Choisir un point et suivre un signal |
| MP10 | Industrie | Cinématique industriel | Bras robotisé, chaîne de production, machines | Activer une étape simulée et inspecter une machine |
| MP11 | Énergie | Holographique énergétique | Turbine, solaire, éolienne, réseau électrique | Basculer entre sources et visualiser les flux |
| MP12 | Défense | Premium protecteur | Bouclier numérique, couches de sécurité, centre de contrôle | Explorer des couches de protection abstraites |
| MP13 | Planète | Cinématique naturel | Globe, océans, forêts, nuages, écosystèmes | Faire tourner la planète et sélectionner un écosystème |
| MP14 | Mobilité | Cinématique transport | Voiture, train, avion, navire, routes | Choisir un mode et parcourir un trajet de démonstration |
| MP15 | Média | Premium studio | Caméra, écrans, projecteur, ondes audio, timeline | Orienter une caméra et explorer une séquence fictive |
| MP16 | Commerce | Premium vitrine | Produits rotatifs, vitrine, panier, emballage | Tourner un produit, changer de vue, panier de démonstration |
| MP17 | État | Premium institutionnel | Bâtiment public, documents, sceau, guichet | Ouvrir un dossier fictif et parcourir un parcours administratif |
| MP18 | Social | Cinématique humain | Mains solidaires, personnes, réseau communautaire | Choisir un parcours d'accompagnement fictif |
| MP19 | Loisirs | Mixte expérientiel | Scène, ballon, billet, destination touristique | Explorer une activité ou un événement |
| MP20 | Exploration | Cinématique découverte | Planètes, télescope, sous-marin, océan, fossiles | Explorer un environnement et examiner les découvertes |

## Réalisation technique par étapes

### Phase 1 — Socle visuel
- Registre central `src/visual-identity.js` : une fiche de direction artistique par mégapôle.
- Le contenu métier reste prioritaire : présentation, informations, modules, services et pages détaillées.
- Les objets 3D sont regroupés dans une zone d'attraction facultative, compacte et placée après le contenu principal.
- Arrière-plans vivants discrets : halos lumineux, particules et mouvements d'ambiance, sans gêner la lecture.
- Bouton d'activation des mouvements interactifs.
- Mise en page responsive et réduction des animations si le système ou l'utilisateur le demande.

### Phase 2 — Scènes 3D réelles
- Choisir Three.js ou Babylon.js après un prototype comparatif de performance.
- Créer les modèles 3D, matériaux, éclairages et animations spécifiques.
- Ajouter les contrôles tactiles, souris et clavier.
- Charger les scènes à la demande et prévoir des versions allégées pour les téléphones.

### Phase 3 — Intégration métier
- Relier les scènes aux données métier uniquement via des APIs autorisées.
- Finance : aucun solde ou transfert simulé ne doit être présenté comme réel ; AXIA Finance demeure le cœur de paiement unique.
- Santé : données médicales cloisonnées, consentement et accès stricts.
- Défense et État : espaces sensibles séparés et non publics.
- Ajouter tests de performance, accessibilité, sécurité et compatibilité mobile.

## Limite de la version actuelle

Le registre et les aperçus CSS démontrent la direction artistique et l'interaction de base. Ils ne sont pas encore des scènes WebGL/3D photoréalistes, ne contiennent pas de modèles 3D finaux et ne se connectent à aucun système opérationnel. Aucune opération financière, médicale ou institutionnelle n'est exécutée.
