#!/usr/bin/env sh
set -eu

MODEL="${KIMIA_MODEL:-qwen3.8:27b}"
echo "Pulling ${MODEL} into the local Ollama model volume..."
docker compose -f "$(dirname "$0")/docker-compose.yml" exec ollama ollama pull "$MODEL"
echo "Model download complete. Check readiness at http://127.0.0.1:8000/health/ready"
