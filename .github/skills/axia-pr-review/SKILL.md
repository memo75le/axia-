---
name: axia-pr-review
description: Review AXIA pull requests for correctness, scope, security, tests and traceability.
---

# AXIA pull request review

Review in this order:
1. Compare base/head and inspect every changed file.
2. Check source provenance and architecture invariants.
3. Look for secrets, unsafe permissions, prompt injection and fabricated integrations.
4. Inspect tests; verify they assert real behavior and include failure cases.
5. Check CI results on the exact head SHA.
6. Check docs, rollback and known limitations.
7. Return blocking findings first with file and line references.
Do not merge. A merge requires explicit owner approval.
