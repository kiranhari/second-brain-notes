#!/usr/bin/env bash
# Ch10 BUILD STEP — Tier Two semantic search: obsidian-copilot + Ollama.
# Automates the five install steps the chapter lists (Ollama install, model
# pull, CORS origin + serve, plugin, config). The Obsidian plugin install and
# in-app model configuration are UI-only steps and are printed as manual
# instructions — Obsidian has no CLI for plugin install.
#
# Usage: ./setup.sh [embedding-model]
#   embedding-model defaults to nomic-embed-text (fast). Pass mxbai-embed-large
#   for the slower, more precise alternative the chapter names.
#
# shortcut: assumes macOS/Linux with Ollama already installable via the
# official installer; does not handle Windows. Upgrade this script if a
# reader needs a Windows-native path.

set -euo pipefail

MODEL="${1:-nomic-embed-text}"

echo "== Step 1: checking for Ollama =="
if ! command -v ollama >/dev/null 2>&1; then
  echo "Ollama not found."
  echo "  macOS/Windows: download the installer from https://ollama.com"
  echo "  Linux: curl -fsSL https://ollama.com/install.sh | sh"
  exit 1
fi
echo "Found: $(ollama --version 2>/dev/null || echo 'ollama (version unknown)')"

echo "== Step 2: pulling embedding model ($MODEL) =="
ollama pull "$MODEL"

echo "== Step 3: setting CORS origin and starting server =="
echo "This script cannot keep a background server running in the same shell"
echo "safely across sessions, so run these two lines yourself in a terminal"
echo "you intend to leave open:"
echo
echo '  export OLLAMA_ORIGINS="app://obsidian.md*"'
echo "  ollama serve"
echo
echo "IMPORTANT: the env var must be set BEFORE 'ollama serve' starts, or"
echo "Obsidian's plugin will fail to connect (CORS rejection). If ollama serve"
echo "is already running, quit it, set the variable, then restart it."

echo
echo "== Step 4 (manual, in Obsidian): =="
echo "  Settings -> Community plugins -> Browse -> search 'Copilot for Obsidian'"
echo "  -> Install -> Enable (turn off safe mode if prompted)."

echo
echo "== Step 5 (manual, in Obsidian): =="
echo "  Settings -> Copilot for Obsidian -> Add Custom Model"
echo "  Model name: $MODEL"
echo "  Provider: ollama"
echo "  Save. The plugin will begin indexing the vault."

echo
echo "Reminder: there is no --quantize flag for 'ollama pull'. Quantization is"
echo "a model tag (e.g. ollama pull $MODEL:q4_K_M), not a CLI flag."

echo
echo "Done with the scriptable parts. See CHECKPOINT.md for the two test"
echo "queries that confirm the semantic layer actually works."
