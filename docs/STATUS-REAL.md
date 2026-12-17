# État réel du socle AXIA

Date : 17 décembre 2026 · Branche : `foundation/axia-core-v1`

## Implémenté dans le dépôt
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

## Vérifications observées
- [x] GitHub Actions « AXIA structure check » : succès sur le commit `bdfd969`.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `eea0f7e`, avec PostgreSQL 16, migrations, seed MP01–MP20 et tests unitaires/API/intégration.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `bdfd969`, incluant les tests RBAC.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `81dd924`, incluant les tests d'authentification et d'autorisation.
- [ ] Les commits récents ajoutant l'audit et le détail plateforme n'ont pas encore de résultat CI observé dans la vérification effectuée.

## Non réalisé / non vérifié
- [ ] Raccordement à un fournisseur OIDC réel, configuration de ses clés publiques/issuer/audience, rotation des clés et cycle de vie des sessions.
- [ ] RLS PostgreSQL et tests d'isolation multi-organisation.
- [ ] Bus distribué et mémoire persistante/vectorielle.
- [ ] Connexion d'un modèle IA à SANDRA et politiques d'outils/sandbox.
- [ ] Services ERP, gestion commerciale et intégrations de paiement.
- [ ] Interfaces web/mobile connectées au backend.
- [ ] Revue de sécurité complète, observabilité complète et déploiement public.

## Limites de sécurité
Les routes API concernées vérifient désormais un jeton RS256 et consultent l'appartenance active en base avant d'appliquer les permissions. Cela reste une intégration de développement : aucun fournisseur OIDC réel n'est raccordé, les sessions et la rotation des clés ne sont pas gérées, et l'isolation RLS multi-organisation n'est pas mise en place. Aucun paiement, transfert ou mouvement financier réel n'est activé.

## Règle de preuve
Un fichier versionné n'est pas une preuve d'exécution. Un composant est déclaré fonctionnel seulement après tests observés et intégration vérifiée. Les résultats CI sont rattachés aux commits exacts ci-dessus ; ils ne prouvent pas encore une exploitation en production.
