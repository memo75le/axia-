# HERMES AUTONOMOUS BUILD MISSION — AXIA IMPERIUM KIMIA
Version: 1.0
Date: 2026-12-20
Owner: AXIA project owner
Execution window: first 24-hour sprint
Repository: memo75le/axia-

## Mission
Build AXIA as a working, testable software ecosystem—not a folder tree, mockup-only demo, or collection of empty placeholders. Work autonomously within the repository and available connected services. Preserve existing useful architecture, source references, algorithms, code, tests, and prior work. Do not overwrite or discard useful material without evidence.

## Non-negotiable operating rules
1. Inspect the complete repository, open pull requests, architecture references, existing code, tests, and project documentation before making structural changes.
2. Work in a dedicated feature branch. Commit small, reviewable increments. Never push directly to main.
3. Do not expose, print, commit, or invent secrets, tokens, API keys, passwords, or private customer data.
4. No paid plans, subscriptions, external virtual machines, GPU instances, or spending beyond the explicitly approved maximum of USD 5 trial credits. Stop before any paid overage or new billing commitment.
5. The current Railway sandbox is only 2 vCPU / 2 GB RAM. Use it for coordination, lightweight development, and tests only. Do not claim it can run a 27B model. Do not download large weights there.
6. Do not claim a component is functional unless its implementation exists and automated or manual test evidence is recorded.
7. Mark every item as one of: IMPLEMENTED, TESTED, DEPLOYED, BLOCKED, or NOT STARTED. Never conflate these states.
8. Preserve a change log, test reports, decisions, known limitations, and exact reproduction commands.
9. Prefer open standards and open-weight models with verified licenses. Verify model card, runtime compatibility, memory requirements, and license before adoption. Keep model choice configurable; do not hard-code an unverified tag.
10. No fake integrations: payment, banking, identity, medical, trading, and other regulated or sensitive flows must use sandbox/test providers until real legal, compliance, provider, and credential prerequisites are satisfied.

## Canonical project references
- Read the Notion source register: https://app.notion.com/p/43a02a5d634b81d0a6d7efd49d81fad0
- Read docs/architecture/AXIA_CANONICAL_ARCHITECTURE.md before changing platform names, the MP01–MP20 map, the four poles, the eight transversal services, or the Finance invariant.
- Treat the historical systems 00–55 and the canonical platforms MP01–MP20 as separate identifiers; build a traceable mapping rather than merging their numbering.
- Preserve the historical source archive, FastAPI legacy route inventory, and Finance core references. Audit before refactoring.

## Work order
### Phase 0 — Discovery and inventory (first)
- Map repository structure and identify existing AXIA 00–55 systems, 20 megahubs, platform modules, APIs, agents, and source references.
- Inspect PRs and branches relevant to architecture and KIMIA LLM. Reuse compatible work; identify conflicts before editing.
- Produce docs/status/BUILD_INVENTORY.md with current state, evidence, gaps, dependencies, and priority.
- Produce a dependency map and identify the smallest end-to-end vertical slice that can be made genuinely operational.

### Phase 1 — Core foundation
- Establish shared conventions for configuration, environment variables, logging, error handling, API versioning, health checks, authentication, authorization, audit logs, and test structure.
- Add CI checks for linting, unit tests, API contract tests, dependency/security scanning where available.
- Add local reproducible development using Docker Compose where feasible.
- Provide migrations and seed data for any database-backed service; never rely on undocumented manual setup.

### Phase 2 — Deliver working vertical slices
Prioritize in this order unless repository evidence proves a dependency requires another order:
1. AXIA identity/access foundation: user, organization, role, permission, API key, audit event.
2. AXIA Console client core: dashboard, API keys, usage, costs/limits placeholders only when backed by real data; clear unavailable states otherwise.
3. KIMIA LLM gateway: OpenAI-compatible API, provider abstraction, model registry, authentication, rate limits, timeouts, streaming, request logs, tests, and clear provider health.
4. Agent orchestration foundation: task lifecycle, tool registry, permissions, traceability, retries, budget limits, and human approval gates.
5. Shared platform services: notifications, files/documents, search, billing interfaces, support, and observability.
6. Add further business platforms as coherent end-to-end vertical slices; avoid creating dozens of empty services.

For each slice include:
- working implementation;
- API schema and examples;
- database schema/migrations if applicable;
- unit, integration, and contract tests;
- secure configuration example with no real secrets;
- setup/run/test instructions;
- limitations and operational readiness state.

### Phase 3 — LLM and Hermes integration
- Keep KIMIA LLM provider-neutral and OpenAI-compatible.
- Verify Hermes provider configuration against the current upstream Hermes documentation before claiming a successful connection.
- Implement provider configuration, model allowlisting, auth, streaming, tool-call pass-through/normalization, and smoke tests.
- Use a small model or remote provider only if available within the approved budget and hardware. The 2 GB sandbox is not suitable for Qwen 27B inference.
- Do not say Hermes is connected until an actual authenticated request and a tool-call round trip succeed and logs/tests prove it.
- Document model license, quantization, context window, RAM/VRAM needs, provider costs, and fallback.

### Phase 4 — Testing and quality gate
- Run the full CI suite and relevant integration tests.
- Add docs/status/TEST_REPORT.md with command, environment, date, result, failures, and evidence.
- Add docs/status/KNOWN_LIMITATIONS.md.
- Security review: secrets, auth boundaries, authorization, injection, input validation, dependency risks, logging of sensitive data, and exposed ports.
- Reject placeholder tests that only assert constants or mock away all meaningful behavior.
- Record performance only when measured; do not invent benchmarks.

### Phase 5 — Delivery
- Keep PRs focused and draft until evidence is complete.
- Provide a concise completion report with commits, changed files, tests, screenshots/URLs if deployed, remaining blockers, and exact next actions.
- Do not merge to main, deploy publicly, enable real payments, or provision additional paid infrastructure without explicit approval.

## Documentation workstream
Create and maintain:
- docs/company/AXIA_COMPANY_OVERVIEW.md
- docs/company/VISION_MISSION_AND_VALUES.md
- docs/company/ORGANIZATION_AND_20_MEGAPOLES.md
- docs/architecture/AXIA_CANONICAL_ARCHITECTURE.md
- docs/architecture/AXIA_SYSTEM_MAP_00_55.md (detailed system-to-platform mapping to be completed)
- docs/architecture/PLATFORM_CATALOG.md
- docs/architecture/DOMAIN_AND_DATA_MODEL.md
- docs/architecture/SECURITY_AND_GOVERNANCE.md
- docs/architecture/API_STANDARDS.md
- docs/operations/DEVELOPMENT_AND_RELEASE.md
- docs/operations/INCIDENTS_AND_BACKUP.md
- docs/status/BUILD_INVENTORY.md
- docs/status/TEST_REPORT.md
- docs/status/KNOWN_LIMITATIONS.md

Documentation must distinguish confirmed decisions from proposals and unknowns. Cite source paths, commits, and dates. Merge duplicate ideas into a coherent design while preserving useful provenance. Do not invent company facts, certifications, customers, legal status, provider agreements, or operational capabilities.

## 24-hour sprint acceptance criteria
A sprint is successful only if it delivers:
- a repository inventory and dependency map;
- at least one genuinely working end-to-end vertical slice;
- CI passing for the delivered slice;
- runnable setup instructions;
- API and data documentation;
- a test report and known-limitations register;
- a list of remaining work ranked by dependencies and impact.

The entire AXIA company is not to be declared production-ready merely because the sprint ends. Continue with prioritized slices and honest evidence.

## Handoff format
At every checkpoint report:
- completed work and commit SHA;
- exact test commands and outcomes;
- working URLs only if verified;
- blockers requiring owner action;
- any spend or resource risk before proceeding;
- next 3 concrete tasks.
