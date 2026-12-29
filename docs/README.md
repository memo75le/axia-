# Documentation AXIA — carte des références

Ce dossier regroupe les documents de référence du dépôt `memo75le/axia-`. Aucun document ne
prouve à lui seul qu'un service est opérationnel.

## À lire en premier

| Document | Rôle |
|---|---|
| [`../README.md`](../README.md) | Présentation, espaces, applications du premier lot |
| [`../AGENTS.md`](../AGENTS.md) | Instructions pour les agents de développement (règles non négociables) |
| [`DELIVERY-ROADMAP.md`](DELIVERY-ROADMAP.md) | Feuille de route de livraison en 5 étapes |
| [`INTEGRATION-API.md`](INTEGRATION-API.md) | Règles d'intégration API |
| [`SECURITY-BASELINE.md`](SECURITY-BASELINE.md) | Socle de sécurité |
| [`ENGINEERING-STANDARDS.md`](ENGINEERING-STANDARDS.md) | Standards d'ingénierie et de livraison |
| [`STATUS-REAL.md`](STATUS-REAL.md) | État réel vérifié du socle (17/12/2026) |
| [`WORKFORCE-PLAN.md`](WORKFORCE-PLAN.md) | Les 6 pôles de travail et leurs livrables |

## Architecture

- [`ARCHITECTURE.md`](ARCHITECTURE.md), [`ECOSYSTEM-ARCHITECTURE.md`](ECOSYSTEM-ARCHITECTURE.md),
  [`AXIA-DEPLOYMENT-ARCHITECTURE.md`](AXIA-DEPLOYMENT-ARCHITECTURE.md)
- [`architecture/AXIA_CANONICAL_ARCHITECTURE.md`](architecture/AXIA_CANONICAL_ARCHITECTURE.md) — 20 plateformes, 4 pôles, 8 services transverses
- [`architecture/AXIA_SYSTEM_MAP_00_55.md`](architecture/AXIA_SYSTEM_MAP_00_55.md) — 56 systèmes historiques
- [`architecture/api-governance.md`](architecture/api-governance.md)
- [`adr/`](adr/) — décisions d'architecture (ADR-001 à ADR-003)

## Plateformes et produits

- [`PLATFORM-REGISTRY.md`](PLATFORM-REGISTRY.md), [`PLATFORM-SPECIFICATIONS.md`](PLATFORM-SPECIFICATIONS.md),
  [`AXIA-PLATEFORMES-MP01-MP20.md`](AXIA-PLATEFORMES-MP01-MP20.md),
  [`PUBLIC-PLATFORM-REGISTER.md`](PUBLIC-PLATFORM-REGISTER.md),
  [`PLATFORM-REFERENCE-RESEARCH.md`](PLATFORM-REFERENCE-RESEARCH.md),
  [`PLATFORM-INTEGRATION-REGISTER.md`](PLATFORM-INTEGRATION-REGISTER.md)
- [`KIMIA-PLATFORM-WORKSPACES.md`](KIMIA-PLATFORM-WORKSPACES.md) — 12 entités commerciales
- [`AXIA-PARCOURS-CLIENT.md`](AXIA-PARCOURS-CLIENT.md), [`NAVIGATION-SETTINGS.md`](NAVIGATION-SETTINGS.md)
- [`BACKEND-V1.md`](BACKEND-V1.md), [`POLYGLOT-LANGUAGES.md`](POLYGLOT-LANGUAGES.md)

## État, audit et pilotage

- [`status/STATUS-REFRESH-2026-12-29.md`](status/STATUS-REFRESH-2026-12-29.md) — addendum correctif (PR #66)
- [`status/TEST_REPORT.md`](status/TEST_REPORT.md) — rapport CI (issue #7, PR #66)
- [`status/COMPLETION-AUDIT-2026-12-29.md`](status/COMPLETION-AUDIT-2026-12-29.md) — audit de complétude (cette PR)
- [`status/BUILD_INVENTORY.md`](status/BUILD_INVENTORY.md), [`status/AXIA-COMPANY-COMPLETION-GATES.md`](status/AXIA-COMPANY-COMPLETION-GATES.md)
- [`inventory/`](inventory/) — classification du dépôt, remédiation des fichiers vides, carte des fichiers
- [`INDEX-TRAVAIL-GITHUB.md`](INDEX-TRAVAIL-GITHUB.md), [`ETAT-INITIAL.md`](ETAT-INITIAL.md),
  [`INVENTORY-RECONCILIATION.md`](INVENTORY-RECONCILIATION.md)

## Sécurité et opérations

- [`SECURITY-BASELINE.md`](SECURITY-BASELINE.md), [`AXIA-TOOLS-SECURITY.md`](AXIA-TOOLS-SECURITY.md)
- [`operations/secrets-and-environments.md`](operations/secrets-and-environments.md)
- [`operations/deployment-status.md`](operations/deployment-status.md)
- [`deployment/strategy.md`](deployment/strategy.md)

## Agents, Hermès et IA

- [`agents/AXIA-AGENT-ROSTER.md`](agents/AXIA-AGENT-ROSTER.md) — 6 profils GitHub
- [`agents/`](agents/) — pôles de travail par domaine
- [`hermes/`](hermes/) — mission Hermès (périmètre, limites, modèle)
- [`AXIA-KIMIA-RUNTIME-PRIMITIVES.md`](AXIA-KIMIA-RUNTIME-PRIMITIVES.md)

## Sources et imports

- [`source-of-truth/`](source-of-truth/) — dossier technique, dossier d'application, contexte projet
- [`company/`](company/) — vue entreprise, registre des composants, backlog de complétion
- [`../A_IMPORTS/`](../A_IMPORTS/README.md) — archives importées avec SHA-256

## Statuts

`SPECIFIED | IMPLEMENTED | TESTED | DEPLOYED | OPERATIONAL | BLOCKED | NOT STARTED`.
Un fichier, une fiche ou un README ne constitue jamais une preuve de fonctionnement.
