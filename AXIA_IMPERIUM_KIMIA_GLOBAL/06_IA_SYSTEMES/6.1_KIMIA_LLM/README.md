# AXIA KIMIA LLM — Hermes inference provider

**Status: implementation candidate / not yet runtime-verified.** This component provides an AXIA-owned inference gateway and a local Ollama deployment profile. It does not train a foundation model and does not include model weights.

## Architecture

```text
Hermes Agent
    │ OpenAI-compatible API (/v1/chat/completions)
    ▼
AXIA KIMIA LLM Gateway :8000
    │ authenticated, model allowlist, health checks
    ▼
Ollama :11434
    │
    ▼
Qwen3.8-27B (open weights, Apache 2.0)
```

The gateway is placed between Hermes and Ollama so AXIA can later add model routing, quotas, evaluations, audit metadata and alternative inference backends without changing the Hermes integration.

## Selected model

Initial candidate: **Qwen3.8-27B**, distributed through Ollama as `qwen3.8:27b`.

- Apache-2.0 model licence (verify the exact model card and licence again before commercial redistribution).
- Ollama lists the quantized model at approximately 18–19 GB with a 256K model context.
- Strong target for coding, multilingual work and agentic tasks.
- The 27B model is not suitable for every computer. The downloaded weights alone require substantial disk and memory; inference needs additional RAM/VRAM for context and runtime.

References:
- [Qwen3.8-27B model card](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Ollama Qwen3.8 library and tags](https://ollama.com/library/qwen3.8)
- [Hermes custom/self-hosted provider documentation](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/integrations/providers.md)

## Local deployment

Requirements: Docker Compose, Ollama container access, sufficient free disk/RAM or GPU memory, and a machine that can remain online while Hermes is working.

1. Copy `inference/.env.example` to `inference/.env` and replace `KIMIA_API_KEY` with a random secret.
2. Start the services:

   ```bash
   cd AXIA_IMPERIUM_KIMIA_GLOBAL/06_IA_SYSTEMES/6.1_KIMIA_LLM/inference
   docker compose --env-file .env up -d --build
   ```

3. Pull the model:

   ```bash
   docker compose --env-file .env exec ollama ollama pull qwen3.8:27b
   ```

4. Check readiness:

   ```bash
   curl http://127.0.0.1:8000/health/ready
   ```

5. Merge `inference/hermes.config.yaml.example` into `~/.hermes/config.yaml`. Export the same `KIMIA_API_KEY` in the environment where Hermes runs, then select the custom provider.

The model pull is deliberately separate from container startup: it avoids silently downloading ~18–19 GB when the stack is first launched.

## Hermes connection

Hermes supports custom OpenAI-compatible endpoints. The example configuration points it to:

- Base URL: `http://127.0.0.1:8000/v1`
- Model: `qwen3.8:27b`
- API key: environment variable `KIMIA_API_KEY`
- Context: 65,536 tokens

Hermes requires a large context window for tool schemas and multi-step work. This profile starts at 64K to reduce memory pressure even though the model advertises a larger native context. Do not increase it without measuring memory use.

If Hermes runs on another machine, `127.0.0.1` will not reach this host. Use a private network plus TLS and firewall rules; do not expose Ollama or the gateway publicly without an authenticated reverse proxy.

## API contract

- `GET /health/live`: process liveness.
- `GET /health/ready`: verifies Ollama is reachable and the configured model is pulled.
- `GET /v1/models`: exposes only the configured model.
- `POST /v1/chat/completions`: forwards OpenAI-compatible chat requests, including streaming, to Ollama.

The gateway:
- requires a bearer key by default;
- pins requests to the configured model and rejects unapproved model names;
- does not log prompts or completions;
- keeps Ollama bound to localhost in the supplied Compose profile;
- returns explicit readiness errors if the model is absent.

## Tests and acceptance gates

Run from the repository root after installing the API requirements and pytest:

```bash
python -m pip install -r AXIA_IMPERIUM_KIMIA_GLOBAL/06_IA_SYSTEMES/6.1_KIMIA_LLM/api/requirements.txt pytest
python -m pytest AXIA_IMPERIUM_KIMIA_GLOBAL/06_IA_SYSTEMES/6.1_KIMIA_LLM/tests
```

Before calling the integration operational, verify on the actual target host:
1. model download and checksum/source;
2. Hermes tool-calling round trip (read, write, multi-step tool use);
3. 64K context stability and peak RAM/VRAM;
4. latency, timeout and restart behavior;
5. API key enforcement and network exposure;
6. French-language quality and AXIA task evaluation.

No cloud server, paid API, deployment, or external account is created by these files. Local inference still requires suitable hardware, electricity and disk capacity.
