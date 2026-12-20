#!/usr/bin/env sh
set -eu

SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
COMPOSE_FILE="$SCRIPT_DIR/docker-compose.yml"
ENV_FILE="$SCRIPT_DIR/.env"
MODEL="${KIMIA_MODEL:-qwen3.8:27b}"

if [ -f "$ENV_FILE" ]; then
  docker compose --env-file "$ENV_FILE" -f "$COMPOSE_FILE" exec ollama ollama pull "$MODEL"
else
  docker compose -f "$COMPOSE_FILE" exec ollama ollama pull "$MODEL"
fi

echo "Model download complete. Check readiness at http://127.0.0.1:8000/health/ready"
