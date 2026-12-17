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
- [x] Tests unitaires écrits pour le noyau, le registre, la mémoire et le bus.

## Non réalisé / non vérifié
- [ ] Exécution des tests dans un runner réel (pas encore observée).
- [ ] Authentification, RBAC, RLS et gestion de sessions.
- [ ] Bus distribué et mémoire persistante/vectorielle.
- [ ] Connexion d'un modèle IA à SANDRA et politiques d'outils.
- [ ] Services ERP, business/revenus, intégrations de paiement.
- [ ] Interfaces web/mobile connectées au backend.
- [ ] Revue de sécurité, observabilité complète et déploiement public.

## Règle de preuve
Un fichier versionné n'est pas une preuve d'exécution. Un composant est déclaré fonctionnel seulement après tests observés et intégration vérifiée. Aucun paiement, transfert ou mouvement financier réel n'est activé.
