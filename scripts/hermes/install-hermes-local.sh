#!/usr/bin/env bash
set -Eeuo pipefail

# AXIA - installation locale Hermes Agent + Ollama.
# Exécuter uniquement sur une machine Linux dédiée et suffisamment dimensionnée.
# Ce script n'active PAS le mode --yolo et ne configure aucun accès GitHub/Notion.

MODEL_NAME="${MODEL_NAME:-hf.co/bartowski/NousResearch_Hermes-4-14B-GGUF:Q4_K_M}"
CONTEXT_LENGTH="${CONTEXT_LENGTH:-16384}"
OLLAMA_HOST="${OLLAMA_HOST:-http://127.0.0.1:11434}"

log() { printf '[AXIA-HERMES] %s\n' "$*"; }
fail() { printf '[AXIA-HERMES][ERREUR] %s\n' "$*" >&2; exit 1; }

[[ "$(uname -s)" == "Linux" ]] || fail "Ce script cible Linux uniquement."
command -v curl >/dev/null 2>&1 || fail "curl est requis."
command -v python3 >/dev/null 2>&1 || fail "Python 3 est requis."

log "Modèle prévu : $MODEL_NAME"
log "Contexte demandé : $CONTEXT_LENGTH tokens (à ajuster selon la RAM disponible)."

if ! command -v ollama >/dev/null 2>&1; then
  log "Installation d'Ollama depuis la source officielle."
  curl -fsSL https://ollama.com/install.sh | sh
fi

command -v ollama >/dev/null 2>&1 || fail "Ollama n'est pas disponible après installation."

if ! curl -fsS "$OLLAMA_HOST/api/tags" >/dev/null 2>&1; then
  log "Démarrage du service Ollama."
  (nohup ollama serve >/tmp/axia-ollama.log 2>&1 &)
  for _ in $(seq 1 30); do
    if curl -fsS "$OLLAMA_HOST/api/tags" >/dev/null 2>&1; then break; fi
    sleep 2
  done
fi
curl -fsS "$OLLAMA_HOST/api/tags" >/dev/null 2>&1 || fail "Le service Ollama ne répond pas. Voir /tmp/axia-ollama.log."

log "Téléchargement du modèle (peut être volumineux)."
ollama pull "$MODEL_NAME"

if ! command -v hermes >/dev/null 2>&1; then
  log "Installation de Hermes Agent depuis la source officielle."
  curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
fi

command -v hermes >/dev/null 2>&1 || {
  [[ -f "$HOME/.bashrc" ]] && source "$HOME/.bashrc"
  command -v hermes >/dev/null 2>&1 || fail "Hermes n'est pas dans PATH. Ouvrir un nouveau terminal puis relancer."
}

mkdir -p "$HOME/.hermes"
CONFIG="$HOME/.hermes/config.yaml"
if [[ -e "$CONFIG" ]]; then
  cp "$CONFIG" "$CONFIG.backup.$(date +%Y%m%d%H%M%S)"
  log "Configuration existante sauvegardée."
fi

# Écriture YAML sans dépendance PyYAML.
MODEL_NAME="$MODEL_NAME" CONTEXT_LENGTH="$CONTEXT_LENGTH" python3 - "$CONFIG" <<'PY'
import os, sys
from pathlib import Path
path = Path(sys.argv[1])
model = os.environ["MODEL_NAME"].replace('"', '\\"')
context = int(os.environ["CONTEXT_LENGTH"])
if context < 2048 or context > 131072:
    raise SystemExit("CONTEXT_LENGTH doit être compris entre 2048 et 131072.")
content = f'''# Configuration AXIA locale - vérifier la compatibilité avec la version installée de Hermes.
model:
  provider: custom
  name: "{model}"
  base_url: "http://127.0.0.1:11434/v1"
  api_key: "ollama"
  context_length: {context}
'''
path.write_text(content, encoding="utf-8")
PY

log "Installation terminée. Aucun mode YOLO n'a été activé."
log "Vérifier la configuration avec la documentation de la version Hermes installée."
log "Test manuel : hermes --help"
