# AXIA Cloud Runtime — foundation v1

## Purpose
Prepare a low-cost, provider-neutral foundation for background work without creating or deploying paid infrastructure. This increment is code and documentation only.

## Implemented in this increment
- Safe runtime configuration with local defaults.
- Explicit flags for external AI providers, billing and deployment.
- Local mode rejects provider, billing and deployment activation.
- In-memory task queue with queued, running, completed and failed states.
- Tests for configuration validation and task lifecycle.

## Important limitations
- The queue is in memory: tasks disappear when the process exits.
- There is no HTTP server, worker process, database, Redis, authentication, scheduler, monitoring, or cloud deployment in this increment.
- No Gemini, OpenAI or other provider is connected.
- No API key, secret, payment, billing action or external network request is used.
- This is not a 24/7 server and does not yet run background agents.

## Target architecture
1. API gateway and authentication.
2. Persistent task queue (Redis or equivalent).
3. PostgreSQL task and audit records.
4. Worker pool with explicit concurrency and retry policies.
5. Provider adapters (Gemini, OpenAI and future providers).
6. Usage budgets, rate limits and operator approvals.
7. Monitoring, logs and alerting.

## Free-first rollout
1. Run local tests and inspect the code.
2. Add a minimal HTTP API and local worker.
3. Add persistent storage only after selecting a genuinely free or approved plan.
4. Connect AI providers only after keys are stored as server-side secrets and usage limits are understood.
5. Deploy only after explicit owner approval and cost review.

## Safety defaults
- AXIA_CLOUD_MODE=local
- AXIA_AI_PROVIDER_ENABLED=false
- AXIA_BILLING_ENABLED=false
- AXIA_DEPLOYMENT_ENABLED=false
- AXIA_MAX_CONCURRENT_TASKS=1

Never commit API keys or credentials. Do not put secrets in logs or test fixtures.
