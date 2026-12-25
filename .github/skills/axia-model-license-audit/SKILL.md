---
name: axia-model-license-audit
description: Verify open-weight model identity, license, provenance, redistribution rights and runtime requirements.
---

# AXIA model and license audit

For every model:
- Verify the exact upstream model card and license file.
- Verify the exact Ollama tag maps to the intended model and quantization.
- Record upstream URL, revision/digest where available, license, attribution and restrictions.
- Record approximate disk, RAM/VRAM, context and runtime requirements.
- Keep weights out of Git; use a model registry and explicit downloader.
- Do not call a model open source based only on a marketing label; distinguish open weights from open-source software where relevant.
- Recheck before commercial distribution or fine-tuning.
