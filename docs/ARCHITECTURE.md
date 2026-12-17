# Architecture technique AXIA

## État réel

Le dépôt contient actuellement un monolithe modulaire FastAPI, PostgreSQL, des contrats Pydantic,
un bus événementiel en mémoire, un catalogue public HTML/CSS/JavaScript, Docker Compose local,
des scripts de sauvegarde/restauration et des contrôles d'accès par RBAC.

`GET /api/v1/architecture` expose l'inventaire vérifiable des couches et composants avec leur statut.
Cette route n'effectue aucun déploiement. Elle indique notamment quels composants sont implémentés,
baselines, partiels ou simplement prévus.

## Cible architecturale

- Modular monolith pour le cœur métier.
- Microservices ciblés pour les domaines nécessitant une isolation ou un scaling indépendant.
- DDD, API-first, event-driven, multi-tenancy et isolation par cellules lorsque le besoin est validé.
- Clients web, mobile, CLI, SDK et API derrière CDN/WAF/gateway/BFF.
- Services applicatifs, bus d'événements, OLTP/analytique/cache/recherche/objet et infrastructure.

## Frontend

HTML/CSS/JavaScript et FastAPI sont utilisés aujourd'hui. React/Next.js/Angular/Vue, PWA,
Storybook, micro-frontends, i18n complet, WASM et monitoring RUM restent à intégrer après choix
produit et tests d'accessibilité.

## Mobile

Swift/SwiftUI, Kotlin/Compose, Flutter/React Native sont des options documentées. Aucun binaire,
distributeur, keystore ou backend mobile opérationnel n'est connecté.

## Backend

REST/OpenAPI est disponible. GraphQL, gRPC, WebSocket/SSE, Kafka/NATS/RabbitMQ/Pulsar,
outbox, saga distribuée, service mesh et circuit breakers ne sont pas promus comme actifs.
Les sandboxs sont processuels et désactivés hors développement.

## Authentification et identité

RS256, RBAC et journalisation sont implémentés partiellement. OIDC réel, MFA, SSO/SAML/SCIM,
ABAC/OPA/Cedar, Vault et mTLS doivent être configurés avant toute mise en production.

## Infrastructure et continuité

Docker Compose et GitHub Actions existent. Kubernetes, IaC complète, GitOps, multi-région,
autoscaling, backups testés en environnement réel, chaos, blue-green et canary restent à implémenter.

## Observabilité, sécurité et qualité

Le socle fournit healthchecks et tests. Prometheus/Grafana/OpenTelemetry, alerting, SAST/DAST/SCA,
SIEM/SOAR, conformité certifiée, SLO/SRE et E2E/performance/chaos ne sont pas encore opérationnels.

## Limites

Documenter une architecture ne la déploie pas. Les composants financiers, médicaux, énergétiques,
transport, médias, IoT et IA restent soumis aux intégrations, tests, sécurité, licences et décisions
de lancement avant toute fonction réelle.
