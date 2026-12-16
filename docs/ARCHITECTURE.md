# Architecture initiale AXIA

## Principes
- Socle commun pour identité, organisations, audit et catalogue.
- Plateformes modulaires consommant des contrats API versionnés.
- AXIA Catalogue, AXIA Console et AXIA Console-Dev restent trois espaces distincts.
- Services financiers et mouvements réels désactivés tant que les intégrations, contrôles, licences et validations ne sont pas obtenus.

## Couches de départ
1. Présentation web/PWA et mobile.
2. API et contrats HTTP versionnés.
3. Services métier modulaires.
4. Données PostgreSQL et cache éventuel.
5. Connecteurs externes isolés.
6. Infrastructure et gestion des secrets.
7. Sécurité, journaux, métriques et audit.

Cette branche crée le premier squelette, un registre et une migration minimale ; elle ne représente pas une architecture complète ni un service déployé.
