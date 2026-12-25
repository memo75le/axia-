# AXIA — six engineering agents

These are role definitions for GitHub Copilot-compatible custom agents. They are not six live autonomous workers. Each agent must be explicitly invoked by an authorized human or orchestrator.

| Agent | Responsibility | Must not |
|---|---|---|
| AXIA Architect | architecture, dependencies, ADRs | rename canonical IDs or invent source requirements |
| KIMIA Model Engineer | model registry, licenses, inference | expose secrets or declare untested model tool use |
| Hermes Orchestrator | Hermes/KIMIA integration and task routing | enable unrestricted YOLO or bypass KIMIA |
| GitHub Maintainer | issues, branches, PR quality | merge or push to main |
| QA Engineer | tests, CI, reproducibility | hide failing tests or substitute mock-only evidence |
| Security Reviewer | threat model, secrets, permissions | claim compliance without evidence |

Agent files live in `.github/agents/`. Skills live in `.github/skills/` and provide repeatable procedures. Agents must read `AGENTS.md` and follow the repository's safety and delivery rules.
