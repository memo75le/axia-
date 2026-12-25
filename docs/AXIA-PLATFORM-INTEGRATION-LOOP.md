# AXIA — Boucle d’intégration des 20 plateformes

Statut : proposition d’architecture et contrat d’intégration. Cette documentation ne signifie pas que les plateformes, services ou connexions sont déjà déployés.

## 1. Objectif

Relier les 20 plateformes AXIA dans un écosystème cohérent, tout en préservant leur autonomie métier, leurs données et leurs contrôles d’accès. Une panne ou une maintenance d’une plateforme ne doit pas entraîner l’arrêt général du réseau.

La « boucle » désigne un réseau d’interconnexions gouverné, et non une chaîne technique dans laquelle chaque plateforme dépend de la précédente.

## 2. Les 20 plateformes

| ID | Plateforme | Domaine |
|---|---|---|
| MP01 | AXIA Finance | Banque, paiements et services financiers |
| MP02 | AXIA Assurance | Assurance et gestion des risques |
| MP03 | AXIA Santé | Santé et services de soins |
| MP04 | AXIA Science | Recherche et données scientifiques |
| MP05 | AXIA Éducation | Formation et apprentissage |
| MP06 | AXIA Territoire | Territoires et services locaux |
| MP07 | AXIA Tech | Technologies et ingénierie |
| MP08 | AXIA Intelligence | IA et analyse |
| MP09 | AXIA Connect | Communication et collaboration |
| MP10 | AXIA Industrie | Industrie et production |
| MP11 | AXIA Énergie | Énergie et réseaux |
| MP12 | AXIA Défense | Sécurité et défense |
| MP13 | AXIA Planète | Environnement et climat |
| MP14 | AXIA Mobilité | Transport et mobilité |
| MP15 | AXIA Média | Information et médias |
| MP16 | AXIA Commerce | Commerce et marketplace |
| MP17 | AXIA État | Services institutionnels |
| MP18 | AXIA Social | Services sociaux |
| MP19 | AXIA Loisirs | Loisirs et divertissement |
| MP20 | AXIA Exploration | Exploration et projets prospectifs |

## 3. Architecture de connexion

Chaque plateforme expose uniquement des API versionnées et des événements métier autorisés. Les échanges passent par les composants partagés :

1. **Identité et accès (SSO/IAM)** : authentification, rôles, permissions par organisation et par plateforme.
2. **API Gateway** : point d’entrée, validation des jetons, quotas, routage, versionnement et limitation de débit.
3. **Registre des services** : catalogue des API, propriétaires, niveaux de disponibilité, données échangées et dépendances.
4. **Bus d’événements** : diffusion asynchrone des événements autorisés, avec reprise, déduplication et files d’échec.
5. **Services communs** : notifications, fichiers, recherche, facturation, audit et préférences.
6. **Connecteurs métier** : adaptateurs explicites entre domaines, sans accès direct aux bases de données d’une autre plateforme.
7. **Observabilité** : journaux corrélés, métriques, traces distribuées, alertes et tableaux de santé.

Les bases de données restent séparées par service. Aucun accès SQL direct inter-plateformes n’est autorisé.

## 4. Exemples de flux métier

- **Commerce → Finance** : demande de paiement, vérification du statut, confirmation signée. Les écritures financières restent dans le service Finance.
- **Finance → Assurance** : demande de couverture ou vérification d’un produit, uniquement avec consentement et base légale appropriée.
- **Éducation → Connect** : création d’une notification ou d’un espace de communication pour un cours.
- **Santé → Social** : orientation vers un service social avec consentement explicite et minimisation stricte des données.
- **Industrie → Énergie** : demande de données de consommation ou de disponibilité énergétique agrégées.
- **Mobilité → Territoire** : consultation d’informations territoriales et d’itinéraires disponibles.
- **Science → Intelligence** : traitement de jeux de données autorisés, documentés et dépersonnalisés lorsque possible.
- **Média → Connect** : distribution de contenus et notifications selon les préférences des utilisateurs.

Ces flux sont des scénarios de conception, pas des intégrations déjà actives. Les domaines sensibles (santé, finance, défense, État) nécessitent des politiques, habilitations et contrôles spécifiques.

## 5. Contrat obligatoire pour chaque échange

Chaque requête inter-plateformes doit comporter :
- identité du service appelant et identité de l’utilisateur lorsque pertinente ;
- audience, portée et permissions minimales ;
- identifiant de corrélation et clé d’idempotence pour les opérations qui modifient un état ;
- version du schéma et horodatage ;
- classification des données et finalité de traitement ;
- délai d’expiration et politique de reprise.

Chaque service doit vérifier les autorisations côté serveur. Un utilisateur connecté n’obtient pas automatiquement accès à toutes les plateformes.

## 6. Fiabilité et sécurité

- TLS en transit, chiffrement au repos et gestion centralisée des secrets.
- OAuth 2.1 / OpenID Connect ou mécanisme équivalent validé pour l’identité ; jetons courts et rotation.
- Autorisations RBAC + ABAC selon le besoin métier.
- Signature et validation des webhooks ; protection contre rejeu.
- Timeouts, retries avec backoff, circuit breakers et files de quarantaine.
- Événements financiers immuables, grand livre en partie double, transactions ACID et idempotence.
- Journal d’audit append-only avec acteur, action, ressource, motif et corrélation.
- Séparation des environnements développement, test, préproduction et production.
- Aucune clé secrète dans le navigateur, les applications mobiles ou le dépôt Git.

Les données personnelles et particulièrement sensibles ne sont jamais diffusées globalement par défaut. Le partage doit être nécessaire, limité, autorisé et traçable.

## 7. Continuité et autonomie

- Chaque plateforme doit pouvoir continuer ses fonctions locales lorsque le bus d’événements est indisponible, dans les limites de ses règles métier.
- Les événements non livrés sont conservés puis rejoués sans créer de doublons.
- Les dépendances critiques disposent de limites de temps, de mécanismes de repli et de procédures de reprise.
- Aucun service central ne doit être un point unique de défaillance : prévoir redondance, sauvegardes testées et reprise après sinistre.
- Les contrats d’API sont testés en compatibilité avant toute mise en production.

## 8. Déploiement progressif

### Phase 0 — Inventaire
Attribuer à chaque plateforme un propriétaire, un domaine de données, un catalogue d’API, une classification et une liste de flux autorisés.

### Phase 1 — Fondations communes
Mettre en place IAM/SSO, API Gateway, registre de services, audit, observabilité et environnement de test.

### Phase 2 — Pilote à faible risque
Tester des flux non sensibles, par exemple Éducation → Connect ou Mobilité → Territoire, avec données fictives en environnement isolé.

### Phase 3 — Transactions et données sensibles
Intégrer Finance, Assurance, Santé et Social après validation de sécurité, conformité, consentement et rapprochement comptable.

### Phase 4 — Extension contrôlée
Ajouter les autres plateformes par contrats d’intégration, tests automatisés, supervision et validation métier.

### Phase 5 — Exploitation
Activer progressivement la production après revue de sécurité, tests de charge, procédures d’incident, sauvegarde et approbation explicite.

## 9. Critères d’acceptation

- Les 20 plateformes sont inscrites dans le registre, avec propriétaire et statut.
- Chaque flux est documenté et autorisé explicitement.
- Aucun accès direct aux bases d’une autre plateforme.
- Tests d’authentification, d’autorisation, d’idempotence, de reprise et d’audit réussis.
- Les événements peuvent être rejoués sans doublons.
- Les données sensibles ne sont pas exposées à des services non habilités.
- Les tableaux de supervision montrent l’état des API et des flux.
- Aucun passage en production ou paiement réel sans validation dédiée.

## 10. Règle directrice

**Une seule identité d’écosystème, vingt domaines autonomes, des échanges gouvernés et une traçabilité de bout en bout.**
