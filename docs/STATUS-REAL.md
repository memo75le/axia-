# État réel du socle AXIA

Date : 17 décembre 2026 · Branche : `foundation/axia-core-v1`

## Implémenté dans le dépôt
- [x] Arborescence versionnée des systèmes canoniques 00–55 sous [`architecture/`](../architecture/README.md), avec statut et chemins vers les composants présents.
- [x] Fiches métier MP01–MP20 renseignées avec statut honnête et liens vers le registre/API génériques ; aucune fonction métier n'est déclarée implémentée par erreur.
- [x] MP01 : prototype wallet en mémoire exposé par une API sandbox désactivée par défaut en dehors du développement ; contrôles d'idempotence et de solde, sans persistance ni intégration financière.
- [x] MP16 : prototype de petites annonces et offres temporaires en sandbox, sans paiement/livraison ni persistance.
- [x] MP14 : suivi sandbox de colis avec transitions autorisées et chronologie ; aucun GPS, dispatch ou stockage durable.
- [x] AXIA Catalogue : page HTML/CSS/JavaScript servie par le backend et reliée au registre public ; client Go du même endpoint.
- [x] Catalogue API des outils/capacités prévus MP01–MP20 ; endpoint de découverte authentifié, exécution de ces outils explicitement désactivée.
- [x] Contrat Pydantic dédié pour MP01–MP20 et endpoint authentifié de prévisualisation/validation sans persistance ; ce n'est pas une implémentation des workflows métier.
- [x] Profil d'ingénierie partagé pour MP01–MP20, avec DDD/API-first, tests, DevSecOps, observabilité, feature flags et exigences de revue ; ce profil ne rend aucune plateforme opérationnelle.
- [x] Matrice polyglotte AXIA versionnée pour les familles backend/API, web, mobile, data/IA, DevOps, tests, sécurité, blockchain, IoT, legacy et DSL/configuration ; des smoke tests exécutables existent pour les outils disponibles, sans intégrer d'action réelle.
- [x] CRUD sandbox local typé pour MP01–MP20, désactivé par défaut, avec validation Pydantic et mémoire processuelle uniquement.
- [x] Inventaire d'implémentation MP01–MP20 avec composants typés, opérations sandbox et frontière explicite désactivant les opérations réelles.
- [x] Shell global catalogue avec sidebar, menus plateforme, fil d'Ariane, palette Ctrl+K, raccourcis et navigation mobile.
- [x] Paramètres plateforme accessibles par RBAC et cinq niveaux affichés ; seuls les paramètres de module sont modifiables, en mémoire uniquement.
- [x] Inventaire d'architecture `/api/v1/architecture` couvrant style, edge, frontend, mobile, backend, données, identité, infrastructure, observabilité, sécurité, résilience, qualité, IDP et FinOps ; aucun déploiement cloud n'est déclaré actif.
- [x] Arborescence de référence et fiches MP01–MP20.
- [x] Registre canonique des 20 plateformes et migration PostgreSQL initiale.
- [x] Migration runtime : composants et journal d'événements.
- [x] API FastAPI : `/health/live`, `/health/ready`, `/api/v1/system`, `/api/v1/platforms`, `/api/v1/platforms/{code}`, `/api/v1/audit`, `/api/v1/me`.
- [x] Noyau KIMIA : cycle de vie déterministe et registre d'agents explicite.
- [x] Bus d'événements et mémoire de travail volatils (instance unique).
- [x] Coquille de supervision SANDRA, sans modèle IA connecté.
- [x] Docker Compose : PostgreSQL initialisé et API démarrée après healthcheck DB.
- [x] Tests unitaires du noyau, du registre, de la mémoire et du bus.
- [x] Tests d'intégration PostgreSQL : connexion et présence des 20 plateformes canoniques.
- [x] Politique RBAC explicite à refus par défaut pour owner, admin, operator et viewer.
- [x] Vérification des jetons JWT RS256 : signature, expiration, issuer et audience.
- [x] Résolution du rôle depuis une appartenance active à une organisation en PostgreSQL ; les rôles déclarés dans le jeton ne font pas autorité.
- [x] Routes `/api/v1/me`, `/api/v1/platforms` et `/api/v1/system` protégées par authentification et permissions.
- [x] Tests API couvrant l'absence de jeton et le refus d'un viewer sur la route système.
- [x] Variables d'environnement documentées dans `.env.example` ; aucun secret réel ajouté au dépôt.
- [x] Nettoyage de l'injection des dépendances FastAPI et correction de la documentation de la frontière RBAC.
- [x] Endpoint `/api/v1/audit` protégé par `audit:read`, avec requête SQL limitée à l'organisation du principal et plafond de 200 événements.
- [x] Tests API ajoutés pour le cloisonnement organisationnel, le refus viewer et la validation de la limite.
- [x] Endpoint de détail plateforme protégé, normalisation MPxx, réponse 404 pour code invalide/inconnu et tests API associés.
- [x] Première brique backend d'AXIA Lab : registre PostgreSQL persistant des composants (noyau, agents, services, plateformes), lecture protégée par `component:read` et création/mise à jour par `component:manage`.
- [x] API AXIA Lab : `GET /api/v1/lab/components` et `PUT /api/v1/lab/components/{component_key}`, avec validation des types, états, métadonnées et correspondance de clé.
- [x] Tests API ajoutés pour la lecture opérateur, le refus d'écriture opérateur et l'enregistrement administrateur.

## Vérifications observées
- [x] GitHub Actions « AXIA structure check » : succès sur le commit `bdfd969`.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `eea0f7e`, avec PostgreSQL 16, migrations, seed MP01–MP20 et tests unitaires/API/intégration.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `bdfd969`, incluant les tests RBAC.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `81dd924`, incluant les tests d'authentification et d'autorisation.
- [ ] Les commits ajoutant l'audit, le détail plateforme et AXIA Lab n'ont pas encore de résultat CI observé ; aucun run push ni statut de contrôle n'a été retourné pour le commit `77be3b5` lors de la vérification.

## AXIA Lab — périmètre actuel
La première brique livrée est un registre technique backend, pas encore l'application complète. Restent à construire : interface de laboratoire, environnements isolés, exécution sandboxée, gestion des projets et expériences, artefacts, pipelines de tests/build, secrets de développement, quotas, journaux d'exécution et raccordement contrôlé aux agents KIMIA/SANDRA. Aucun code utilisateur ni agent n'est exécuté par ce registre.

## Non réalisé / non vérifié
- [ ] Raccordement à un fournisseur OIDC réel, configuration de ses clés publiques/issuer/audience, rotation des clés et cycle de vie des sessions.
- [ ] RLS PostgreSQL et tests d'isolation multi-organisation.
- [ ] Bus distribué et mémoire persistante/vectorielle.
- [ ] Connexion d'un modèle IA à SANDRA et politiques d'outils/sandbox.
- [ ] Services ERP, gestion commerciale et intégrations de paiement.
- [ ] Interface web AXIA Lab intégrée à AXIA Console-Dev et connectée au registre backend.
- [ ] Interfaces web/mobile connectées au backend.
- [ ] Revue de sécurité complète, observabilité complète et déploiement public.

## Limites de sécurité
Les routes API concernées vérifient désormais un jeton RS256 et consultent l'appartenance active en base avant d'appliquer les permissions. Cela reste une intégration de développement : aucun fournisseur OIDC réel n'est raccordé, les sessions et la rotation des clés ne sont pas gérées, et l'isolation RLS multi-organisation n'est pas mise en place. Aucun paiement, transfert ou mouvement financier réel n'est activé.

## Règle de preuve
Un fichier versionné n'est pas une preuve d'exécution. Un composant est déclaré fonctionnel seulement après tests observés et intégration vérifiée. Les résultats CI sont rattachés aux commits exacts ci-dessus ; ils ne prouvent pas encore une exploitation en production.
