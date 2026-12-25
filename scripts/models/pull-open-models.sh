#!/usr/bin/env bash
set -Eeuo pipefail

# Pull six small Apache-2.0 model variants into the local Ollama model store.
# Model weights are intentionally NOT committed to Git; see models/README.md.

MODELS=(
  "qwen3:0.6b"
  "qwen2.5:0.5b"
  "smollm2:360m"
  "smollm2:1.7b"
  "tinyllama:1.1b-chat"
  "granite3.3:2b"
)

usage() {
  cat <<'EOF'
Usage:
  bash scripts/models/pull-open-models.sh --list
  bash scripts/models/pull-open-models.sh --all
  bash scripts/models/pull-open-models.sh --model qwen3:0.6b

Downloads are stored by Ollama outside the Git working tree.
The full set may require several GB of free disk space and network data.
EOF
}

command -v ollama >/dev/null 2>&1 || {
  echo "[AXIA-MODELS] Ollama is not installed. Install it from https://ollama.com/download" >&2
  exit 1
}

case "${1:---list}" in
  --list)
    printf '%s\n' "${MODELS[@]}"
    ;;
  --all)
    for model in "${MODELS[@]}"; do
      echo "[AXIA-MODELS] Pulling $model"
      ollama pull "$model"
    done
    echo "[AXIA-MODELS] All six pull commands completed. Run ollama list to verify local availability."
    ;;
  --model)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    selected="$2"
    allowed=false
    for model in "${MODELS[@]}"; do
      [[ "$model" == "$selected" ]] && allowed=true
    done
    [[ "$allowed" == true ]] || { echo "Model not in AXIA allowlist: $selected" >&2; exit 2; }
    ollama pull "$selected"
    ;;
  -h|--help)
    usage
    ;;
  *)
    usage >&2
    exit 2
    ;;
esac
