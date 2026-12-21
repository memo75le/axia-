# AXIA — Gates de finalisation de l'entreprise

Date de référence: 22 décembre 2026
Repository: `memo75le/axia-`
Purpose: define what must be true before AXIA can be called a finished, customer-serving company.

> This is a completion control document, not a claim of legal incorporation, regulatory authorization, production deployment, paying customers, or operational readiness.

## 1. Definition of finished

AXIA is finished for its first commercial release only when all mandatory gates below have named evidence, an owner, and an acceptance decision. The 20-platform vision is not a prerequisite for the first release; one narrow, useful, lawful product slice must work end to end.

## 2. Company and governance gate

Status: BLOCKED / OWNER EVIDENCE REQUIRED.

- [ ] Confirm the legal entity name, legal form, country of incorporation, registered address, registration number, tax identifiers, directors, and ownership from official documents.
- [ ] Confirm whether the twelve commercial names are brands, internal business units, subsidiaries, or separately incorporated entities.
- [ ] Confirm ownership and permitted use of the AXIA, KIMIA, SANDRA, and product brands.
- [ ] Approve founder/management responsibilities, decision rights, signing authority, and records retention.
- [ ] Obtain legal review for the first operating country and first product activity.

Evidence: official registration extracts, signed statutes, ownership/management records, IP assignments or licenses, and counsel review. Do not create or infer these facts from project documentation.

## 3. Commercial gate

Status: NOT VALIDATED.

- [ ] Select one initial customer segment and one problem.
- [ ] Select one first product slice; do not launch twenty platforms simultaneously.
- [ ] Define customer journey, pricing hypothesis, support channel, refund/complaint process, and service boundaries.
- [ ] Validate the offer with real customer interviews or pilots and record evidence.
- [ ] Model operating costs, infrastructure limits, support load, and unit economics.

Acceptance: a documented offer with evidence of demand, transparent pricing, and a support owner.

## 4. Product and technical gate

Status: FOUNDATION PRESENT; PRODUCT READINESS NOT PROVEN.

Known repository evidence at the time of this document:
- `backend/` contains a FastAPI core, KIMIA lifecycle, explicit agent catalogue, platform registry and local event bus.
- `backend/README.md` explicitly says SANDRA has local state only and no LLM or autonomous actions.
- MP01 wallet, MP14 delivery and MP16 commerce are in-memory development sandboxes; no real payment, GPS dispatch, shipping, or durable persistence is claimed.
- `apps/` contains several interfaces and prototypes; the catalogue, client console and developer console still need end-to-end backend and access-control verification.
- KIMIA LLM gateway code exists; live model inference and a Hermes round trip have not been proven by the evidence reviewed.
- The 54-agent Notion register is a functional specification; the backend catalogue does not mean 54 agents are executable.

Required work:
- [ ] Select one end-to-end product slice and define its API/data contracts.
- [ ] Complete identity, organization isolation, roles, permissions, sessions, API keys and audit trail for that slice.
- [ ] Add durable persistence, migrations, backups and restore tests where needed.
- [ ] Connect the chosen frontend to real backend endpoints; remove misleading controls and unavailable-state ambiguity.
- [ ] Add unit, integration, contract, security and user-journey tests.
- [ ] Record exact commit SHA and CI results for every accepted capability.
- [ ] Complete dependency and duplicate reconciliation before physical repository moves.

## 5. Security, legal and provider gate

Status: BLOCKED FOR REAL REGULATED OPERATIONS.

- [ ] Threat model, secrets management, key rotation, access reviews and incident response.
- [ ] Data classification, privacy notice, retention/deletion policy and data-processing agreements where applicable.
- [ ] Confirm local legal and regulatory obligations for the first country and product.
- [ ] Confirm provider contracts and test credentials for any payment, identity, messaging, cloud or other external integration.
- [ ] Run provider sandbox tests and reconciliation before requesting real access.
- [ ] Obtain owner and competent authority approvals before real money movement or regulated activity.

## 6. Operations and release gate

Status: NOT VERIFIED IN PRODUCTION.

- [ ] Reproducible build and deployment procedure with a named environment.
- [ ] Monitoring, logs, alerts, incident response, backup and restore rehearsal.
- [ ] Load and security testing with measured results.
- [ ] Rollback plan and release approval.
- [ ] Public URL, TLS, DNS and access-control checks where a public release is approved.
- [ ] Customer support and service ownership ready.

## 7. Canonical architecture invariants

- 20 canonical platforms MP01–MP20.
- Four functional poles A–D.
- Twelve commercial entities/spaces are a separate registry; legal entity status must be verified.
- Historical systems 00–55 remain a separate nomenclature and require an explicit mapping.
- AXIA Catalogue, AXIA Console and AXIA Console-Dev are the three main spaces; AXIA Lab belongs to Console-Dev.
- MP01 AXIA Finance remains the single authority for ledger, payments, transfers, refunds and settlements.
- No directory, README, prototype or mock API is evidence of a production capability.

## 8. Execution order

1. Establish one verified repository baseline and reconcile open PRs without merging blindly.
2. Finish the repository dependency map and canonical file ownership.
3. Choose the first lawful product slice and complete it end to end.
4. Run security, integration and user-journey tests.
5. Verify business, legal and provider prerequisites.
6. Prepare production deployment and operational runbooks.
7. Obtain explicit owner approval for merge, deployment and external activation.

## 9. Evidence ledger

| Evidence | Current observation | Status |
|---|---|---|
| Repository inventory | 3,145 Git tree entries, 1,790 files, 1,355 directories at base commit `6a253de8e95f37af8091a28a6af91f5c4f0ca777` | OBSERVED |
| Classification PR | PR #50, branch `reorg/axia-classification-audit-v1`, open and mergeable at last check | OPEN |
| Latest structure and quality CI for PR #50 | Both succeeded on head `ff84605ee354c4e2ada60da8a64de1207b741f50` | TESTED |
| Live Hermes runtime | No verified registration, routing and returned agent message | NOT VERIFIED |
| Production deployment | No verified public production URL and end-to-end journey | NOT VERIFIED |
| Legal incorporation and authorizations | Official documents not present in the evidence reviewed | OWNER EVIDENCE REQUIRED |

## 10. Promethee-6K checkpoint

Every delivery uses R.E.S.I.S.T. and records at least two HERETIC failure modes. YOLO is restricted to reversible branches and test environments. No secrets, paid resources, merges, production deployments, permission changes or real regulated operations without explicit owner approval.

STOP_REQUESTER means stop, preserve state and report the checkpoint.

Confidence in the repository facts above: high for the cited GitHub observations; low or not applicable for legal, commercial and production readiness because those external facts have not been supplied or verified.