---
name: axia-security-review
description: Perform a bounded security review of AXIA code, agents, model tools and GitHub workflows.
---

# AXIA security review

Check:
- Secret leakage in code, logs, artifacts, workflow output and model prompts.
- Least privilege for GitHub tokens, agents and tool registries.
- Prompt injection from issues, PR descriptions, model cards and external documents.
- Shell injection, unsafe downloads, unpinned dependencies and artifact provenance.
- Authentication, authorization, tenant isolation, rate limits and audit trails.
- Financial or sensitive actions protected by explicit human approval.
Deliver severity, evidence, exploitability, remediation and regression tests. Do not claim compliance certification.
