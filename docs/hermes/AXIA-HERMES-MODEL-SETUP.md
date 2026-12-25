# AXIA — Hermes + KIMIA model setup

**Status:** reproducible setup instructions and model catalogue; runtime connection not yet verified by this commit.

## Architecture

```text
Hermes Agent
    |
    | OpenAI-compatible API + KIMIA_API_KEY
    v
AXIA KIMIA Gateway (/v1)
    |
    | configured model only
    v
Ollama local model store (six selectable candidates)
```

The existing KIMIA gateway configuration exposes one selected model through `KIMIA_MODEL`. The six model pulls do not mean six models are simultaneously exposed to Hermes.

## Setup sequence

1. Install Ollama on the actual inference host.
2. Pull models using `bash scripts/models/pull-open-models.sh --all`.
3. Confirm the downloaded tags with `ollama list`.
4. Choose one model after checking available RAM/VRAM. Start with `qwen3:0.6b` for a lightweight smoke test.
5. Set `KIMIA_MODEL=qwen3:0.6b` in the private runtime environment. Never commit `KIMIA_API_KEY`.
6. Start the existing KIMIA gateway using its documented deployment procedure.
7. Verify `GET /health/ready`, authenticated `GET /v1/models`, a chat completion and a harmless tool round trip.
8. Configure Hermes with the KIMIA custom endpoint described in `docs/hermes/README.md`.

## Hermes safety

- Begin without `--yolo`; first validate the model, gateway, tools and permission boundaries.
- Use a dedicated repository branch and least-privilege GitHub credentials.
- Require human approval for merges, deployments, billing, secrets, permissions and sensitive business actions.
- Log model ID, task ID, latency, token counts when available, tool name, authorization decision and outcome. Do not log secrets or private user content unnecessarily.
- A successful model download is not proof of a successful Hermes run. A live run requires a recorded prompt/response, gateway logs and a successful tool round trip.

## Resource warning

These models are small compared with large foundation models but still require RAM beyond their quantized weight size. Do not run all six concurrently on a 2 GB machine. Pulling weights is separate from running inference.
