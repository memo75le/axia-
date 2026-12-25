# AXIA KIMIA — six open-weight model candidates

This folder stores the model registry and reproducible pull procedure, **not model binaries**. Ollama stores downloaded weights in its own local model store; committing multi-gigabyte weights to Git would make cloning, review, backups and CI unreliable.

All six registry entries currently identify Apache-2.0 model families/variants. Re-check the model card and exact Ollama tag before redistribution, fine-tuning or commercial deployment. Model availability and tags can change.

## Included models

| Ollama tag | Size class | Suggested task | Source |
|---|---:|---|---|
| `qwen3:0.6b` | 0.6B | general assistant / reasoning candidate | [Hugging Face](https://huggingface.co/Qwen/Qwen3-0.6B) · [Ollama](https://ollama.com/library/qwen3:0.6b) |
| `qwen2.5:0.5b` | 0.5B | extraction / classification | [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) · [Ollama](https://ollama.com/library/qwen2.5:0.5b) |
| `smollm2:360m` | 360M | low-resource fallback | [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) · [Ollama](https://ollama.com/library/smollm2:360m) |
| `smollm2:1.7b` | 1.7B | instruction following / summaries | [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) · [Ollama](https://ollama.com/library/smollm2:1.7b) |
| `tinyllama:1.1b-chat` | 1.1B | lightweight conversation fallback | [Hugging Face](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) · [Ollama](https://ollama.com/library/tinyllama:1.1b-chat) |
| `granite3.3:2b` | 2B | structured business text / coding candidate | [Hugging Face](https://huggingface.co/ibm-granite/granite-3.3-2b-instruct) · [Ollama](https://ollama.com/library/granite3.3:2b) |

## Pull models

Prerequisites: Linux/macOS/Windows host with Ollama installed, internet access and enough free disk. Recommended free disk: at least 8 GB for this initial set plus cache overhead. This is a local-host operation; it does not run on GitHub itself.

```bash
bash scripts/models/pull-open-models.sh --list
bash scripts/models/pull-open-models.sh --model qwen3:0.6b
bash scripts/models/pull-open-models.sh --all
ollama list
```

The script does not activate a model, change Hermes settings, or call paid services. Pulling all six may take time and bandwidth. A 2 GB RAM sandbox is not a suitable host for running the whole set concurrently.

## AXIA model policy

- Treat model output as untrusted input.
- No model gets credentials, unrestricted shell access, or financial permissions by default.
- Evaluate French, English, structured JSON, coding, tool-call reliability, latency and memory on AXIA test prompts before assigning roles.
- Hermes should connect through the authenticated KIMIA OpenAI-compatible gateway; do not bypass KIMIA policy.
- Only one model is exposed by the current KIMIA gateway configuration at a time unless a separately tested router is implemented.
- Do not claim any model is downloaded until `ollama list` confirms it on the target machine.
