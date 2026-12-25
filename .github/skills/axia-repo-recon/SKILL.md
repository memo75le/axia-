---
name: axia-repo-recon
description: Inventory the AXIA repository, map source provenance and identify dependencies before implementation.
---

# AXIA repository reconnaissance

1. Read `AGENTS.md`, README, delivery roadmap, API integration and security baseline.
2. Inspect open issues, PRs, branches and changed-file overlaps.
3. Inventory target directories and identify empty files, generated files and source archives.
4. Separate source truth, implementation, tests, prototypes and deployment evidence.
5. Produce a table: item, path/source, state, dependency, evidence, next action.
6. Do not change canonical architecture or delete/move imports during reconnaissance.
7. Report missing inputs exactly; do not fabricate replacements.
