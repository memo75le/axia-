---
name: axia-hermes-runtime
description: Verify Hermes-to-KIMIA runtime connectivity, model readiness and safe tool routing.
---

# Hermes runtime verification

1. Confirm the inference host and Ollama process.
2. Confirm the selected model appears in `ollama list`.
3. Confirm KIMIA readiness and authenticated `/v1/models`.
4. Confirm Hermes uses the KIMIA custom endpoint, not a bypass endpoint.
5. Run a harmless chat request and capture the result.
6. Run one non-sensitive test tool call and verify the returned result and audit trace.
7. Test denial of an unauthorized tool.
8. Record model, host resources, timestamps, logs and limitations.
A config file or successful download alone is not proof of runtime connectivity.
