---
name: axia-ci-diagnosis
description: Diagnose failed AXIA GitHub Actions runs and verify fixes against the exact commit.
---

# AXIA CI diagnosis

- Identify the exact workflow run, event, branch and head SHA.
- Read failed job logs and find the first causal failure, not only the final summary.
- Reproduce locally when the environment permits.
- Distinguish code, dependency, secret/configuration, runner and flaky-test failures.
- Implement a minimal fix with a regression test where applicable.
- Re-run targeted checks and the full affected suite.
- Record exact commands and results; never claim a workflow passed without a successful run.
