#!/usr/bin/env bash
set -euo pipefail

MODEL_PATH="${1:-models/ai-guru-v10-4-Q8_0.gguf}"
PORT="${PORT:-8080}"
THREADS="${THREADS:-4}"
CTX="${CTX:-2048}"

if [[ -n "${MODEL_API_KEY:-}" ]]; then
  AUTH_ARGS=(--api-key "${MODEL_API_KEY}")
else
  AUTH_ARGS=()
fi

exec llama-server \
  -m "${MODEL_PATH}" \
  --host 0.0.0.0 \
  --port "${PORT}" \
  --ctx-size "${CTX}" \
  --flash-attn \
  --ctk q8_0 \
  --ctv q8_0 \
  -t "${THREADS}" \
  -b 512 \
  -ub 512 \
  "${AUTH_ARGS[@]}"
