# État réel du socle AXIA

Date : 17 décembre 2026 · Branche : `foundation/axia-core-v1`

## Implémenté dans le dépôt
- [x] Arborescence de référence et fiches MP01–MP20.
- [x] Registre canonique des 20 plateformes et migration PostgreSQL initiale.
- [x] Migration runtime : composants et journal d'événements.
- [x] API FastAPI : `/health/live`, `/health/ready`, `/api/v1/system`, `/api/v1/platforms`.
- [x] Noyau KIMIA : cycle de vie déterministe et registre d'agents explicite.
- [x] Bus d'événements et mémoire de travail volatils (instance unique).
- [x] Coquille de supervision SANDRA, sans modèle IA connecté.
- [x] Docker Compose : PostgreSQL initialisé et API démarrée après healthcheck DB.
- [x] Tests unitaires du noyau, du registre, de la mémoire et du bus.
- [x] Tests d'intégration PostgreSQL : connexion et présence des 20 plateformes canoniques.
- [x] Politique RBAC explicite à refus par défaut pour owner, admin, operator et viewer, avec tests unitaires dédiés.

## Vérifications observées
- [x] GitHub Actions « AXIA structure check » : succès sur le commit `bdfd969`.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `eea0f7e`, incluant démarrage PostgreSQL 16, application des deux migrations, seed MP01–MP20 et exécution des tests unitaires/API/intégration PostgreSQL.
- [x] GitHub Actions « AXIA backend tests » : succès sur le commit `bdfd969`, incluant les tests de politique RBAC. PostgreSQL 16, migrations, seed, tests unitaires, API et intégration ont tous terminé avec succès.

## Non réalisé / non vérifié
- [ ] Authentification réelle, middleware de session, branchement RBAC aux routes HTTP et RLS PostgreSQL.
- [ ] Bus distribué et mémoire persistante/vectorielle.
- [ ] Connexion d'un modèle IA à SANDRA et politiques d'outils/sandbox.
- [ ] Services ERP, business/revenus, intégrations de paiement.
- [ ] Interfaces web/mobile connectées au backend.
- [ ] Revue de sécurité complète, observabilité complète et déploiement public.

## Limites de sécurité
Le module RBAC actuel évalue des rôles déjà considérés comme fiables. Il n'authentifie aucun utilisateur et n'est pas encore branché à un middleware HTTP : il ne constitue pas encore une frontière de sécurité de production. Aucun paiement, transfert ou mouvement financier réel n'est activé.

## Règle de preuve
Un fichier versionné n'est pas une preuve d'exécution. Un composant est déclaré fonctionnel seulement après tests observés et intégration vérifiée. Les résultats CI sont rattachés aux commits exacts ci-dessus ; ils ne prouvent pas encore une exploitation en production.
