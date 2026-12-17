# AXIA — publication progressive des plateformes

Date : 17 décembre 2026  
Branche de travail : `axia/progressive-catalogue-v1`  
Base : `foundation/axia-core-v1`

## Décision produit

Publier tôt une vitrine publique pour l'ensemble des 20 plateformes MP01–MP20, puis activer les fonctionnalités par lots au fur et à mesure qu'elles sont réellement construites, testées et validées. Le catalogue public ne doit pas attendre la fin de l'écosystème.

Les espaces restent distincts :
- **AXIA Catalogue** : vitrine publique et fiches de présentation.
- **AXIA Console** : espace commercial des clients et utilisateurs.
- **AXIA Console-Dev** : espace interne d'administration et de développement.

## États publics canoniques

| Valeur API | Libellé public | Règle |
|---|---|---|
| `planned` | Bientôt opérationnelle | Présentation publiée ; fonctionnalités non disponibles. |
| `development` | En développement | Prototype ou sandbox interne uniquement ; pas de service de production. |
| `beta` | Bêta | Fonctionnalité réellement accessible à un groupe limité, avec limites affichées et retour utilisateur. |
| `operational` | Opérationnelle | Fonctionnalité déployée, testée en production, supervisée et supportée. |

Un statut ne doit jamais être avancé sur la seule base d'une maquette, d'un README, d'une variable d'environnement ou d'une intégration simulée. Chaque changement de statut doit être accompagné d'une preuve : tests, résultat CI, vérification du parcours, contrôle sécurité et URL/environnement réellement disponible.

## Première tranche livrée dans cette branche

- Ajout de `apps/axia-catalogue/platforms.json`, instantané public des 20 plateformes.
- Le catalogue tente d'abord l'API AXIA ; si l'API n'est pas disponible, il utilise l'instantané statique.
- Les fiches de plateforme peuvent afficher la présentation et le statut sans backend.
- Les commandes, paramètres et sections non implémentés restent désactivés sur les fiches publiques.
- Les statuts initiaux reflètent les éléments vérifiés : MP01, MP14 et MP16 sont indiquées « En développement » car seuls des prototypes sandbox sont documentés ; les autres sont « Bientôt opérationnelle ». Aucune plateforme n'est annoncée comme opérationnelle ou bêta.

## Direction visuelle retenue

La direction du système visuel 3D AXIA proposée dans la PR [#22 — système visuel global, zones et objets 3D](https://github.com/memo75le/axia-/pull/22) est retenue comme référence de conception, sous réserve de revue et d'intégration de cette PR.

Principes à appliquer :
- identité AXIA cohérente, avec palette et objet 3D propres à chaque domaine ;
- sites publics lumineux, consoles et applications en thème sombre ;
- illustrations 3D légères, décoratives et non bloquantes ; CSS 3D en priorité, WebGL/Three.js/Spline seulement si le bénéfice est justifié ;
- animations réduites ou supprimées avec `prefers-reduced-motion` ;
- version mobile simplifiée, chargement différé des scènes lourdes et contenu lisible sans animation ;
- aucune scène 3D ne doit masquer le statut réel ou les actions disponibles.

## Ordre de livraison

1. Rendre AXIA Catalogue publiable en statique et accessible depuis mobile.
2. Créer les fiches de présentation des 20 plateformes et vérifier chaque lien.
3. Ajouter progressivement une première fonctionnalité verticale par plateforme, sans ouvrir de faux parcours.
4. Prioriser les parcours transversaux nécessaires (identité, accès, audit, notifications) avant les fonctions qui manipulent des données réelles.
5. Garder les paiements, transferts, santé, identité et autres domaines sensibles en sandbox jusqu'aux validations techniques, sécurité, conformité et partenaires nécessaires.
6. Passer chaque fonction de « Bientôt opérationnelle » à « En développement », « Bêta », puis « Opérationnelle » uniquement sur preuve.
7. Déployer les lots validés sans attendre que les 20 plateformes soient toutes terminées.

## Conditions de mise en ligne

Cette branche prépare une vitrine statique ; elle ne réalise pas à elle seule un déploiement public. Aucun domaine, hébergement payant, abonnement ou service externe payant ne doit être provisionné. Le déploiement public doit utiliser un hébergement déjà disponible et un domaine déjà contrôlé par AXIA. Aucun secret ni donnée personnelle ne doit être publié.

Les fonctions financières réelles restent désactivées. Les prototypes MP01, MP14 et MP16 ne sont pas des services live. La disponibilité d'un site public ne vaut pas disponibilité de ses fonctionnalités métier.
