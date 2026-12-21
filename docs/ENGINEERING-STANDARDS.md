# Standards d'ingénierie AXIA

Ce document applique les pratiques communes aux 20 plateformes. Il définit des exigences de
construction et de livraison, pas des fonctions déjà disponibles.

## Stack par domaine

- Backend/API : Python, Go, Java, Kotlin, Rust, C# ou autres langages seulement après ADR.
- Web : HTML, CSS, JavaScript, TypeScript et WebAssembly.
- Mobile : Kotlin/Android, Swift/iOS et options Dart/Kotlin Multiplatform validées par l'architecture.
- Data/IA : Python, SQL, Scala ou Julia, avec provenance des données et évaluation des modèles.
- Infra/DevOps : Go, Python, Bash, HCL, YAML, Docker et IaC versionnée.
- Tests : pytest, TestClient HTTP, tests Go, BDD/Gherkin, contrats API et parcours E2E.
- Sécurité : SAST, DAST, scan de dépendances, secret scanning, menaces modélisées et moindre privilège.

## Méthodes obligatoires avant production

1. DDD et API-first : contrats versionnés avant implémentation.
2. TDD/BDD/ATDD : scénario métier et test reproductible avant code.
3. Trunk-based development avec feature flags et revue obligatoire.
4. CI/CD et DevSecOps : chaque changement passe des tests et des contrôles automatisés.
5. Observabilité : logs structurés, métriques, traces et SLO documentés.
6. GitOps/IaC : infrastructure reproductible et revue.
7. SRE : canary ou blue-green, alertes, gestion d'incidents et postmortem.
8. FinOps : coûts mesurés, quotas et budgets pour les environnements.
9. MLOps/Data mesh : seulement avec qualité, provenance et validation des données.

## Limites

Aucune intégration bancaire, assurance, santé, paiement, transport, IoT, IA autonome ou autre
action réelle n'est autorisée simplement parce que cette documentation existe. Chaque intégration
requiert un fournisseur raccordé, des tests, une revue de sécurité, des contrôles de conformité et
un changement de statut explicite.
