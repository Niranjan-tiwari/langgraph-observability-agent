#!/usr/bin/env bash
# One-shot: create .venv with uv, install deps, run agent (Ollama must be running)
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v uv &>/dev/null; then
  echo "Install uv: https://docs.astral.sh/uv/  (or use: python3 -m venv .venv && pip install -r requirements.txt)"
  exit 1
fi

if [ ! -d .venv ]; then
  uv venv .venv
fi
# shellcheck source=/dev/null
source .venv/bin/activate
uv pip install -r requirements.txt

echo "Using OLLAMA_MODEL=${OLLAMA_MODEL:-codellama:latest} (set in env or .env to change)"
exec python agent.py
