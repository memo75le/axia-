#!/usr/bin/env bash
set -Eeuo pipefail

# AXIA - vérification et configuration guidée de Hermes vers le gateway KIMIA.
# Ce script ne télécharge aucun modèle, n'installe aucun serveur et n'active pas --yolo.
# Le gateway doit déjà être démarré et le modèle configuré sur la machine cible.

KIMIA_BASE_URL="${KIMIA_BASE_URL:-http://127.0.0.1:8000/v1}"
KIMIA_MODEL="${KIMIA_MODEL:-qwen3.8:27b}"
KIMIA_API_KEY="${KIMIA_API_KEY:-}"
HEALTH_URL="${KIMIA_HEALTH_URL:-http://127.0.0.1:8000/health/ready}"

log() { printf '[AXIA-HERMES] %s\n' "$*"; }
fail() { printf '[AXIA-HERMES][ERREUR] %s\n' "$*" >&2; exit 1; }

[[ "$(uname -s)" == "Linux" ]] || fail "Ce script cible Linux uniquement."
command -v curl >/dev/null 2>&1 || fail "curl est requis."
command -v python3 >/dev/null 2>&1 || fail "Python 3 est requis."
command -v hermes >/dev/null 2>&1 || fail "Hermes Agent n'est pas installé. Consultez la documentation officielle avant installation."
[[ -n "$KIMIA_API_KEY" ]] || fail "Définissez KIMIA_API_KEY dans l'environnement ; ne l'inscrivez pas dans ce script."

log "Vérification du gateway KIMIA (aucune clé n'est affichée)."
READY_RESPONSE="$(curl -fsS --max-time 10 "$HEALTH_URL")" || fail "Le gateway KIMIA n'est pas prêt. Démarrez la pile KIMIA LLM et vérifiez /health/ready."
MODELS_RESPONSE="$(curl -fsS --max-time 15 -H "Authorization: Bearer $KIMIA_API_KEY" "${KIMIA_BASE_URL%/}/models")" || fail "L'authentification du gateway a échoué ou /v1/models est indisponible."

READY_RESPONSE="$READY_RESPONSE" MODELS_RESPONSE="$MODELS_RESPONSE" KIMIA_MODEL="$KIMIA_MODEL" python3 - <<'PY'
import json
import os
ready = json.loads(os.environ["READY_RESPONSE"])
models = json.loads(os.environ["MODELS_RESPONSE"])
expected = os.environ["KIMIA_MODEL"]
if ready.get("status") != "ready":
    raise SystemExit("Gateway joignable mais modèle non prêt.")
ids = {item.get("id") for item in models.get("data", []) if isinstance(item, dict)}
if expected not in ids:
    raise SystemExit(f"Le modèle attendu {expected!r} n'est pas exposé par /v1/models.")
print(f"[AXIA-HERMES] Gateway prêt ; modèle autorisé : {expected}")
PY

log "Ouvrez le sélecteur Hermes et choisissez « Custom endpoint »."
log "Base URL : $KIMIA_BASE_URL"
log "Model : $KIMIA_MODEL"
log "API key : utilisez la valeur de la variable d'environnement KIMIA_API_KEY."
log "Aucune configuration existante ne sera écrasée par ce script."
log "Après configuration, effectuez un appel de conversation puis un test d'appel d'outil."
hermes model
