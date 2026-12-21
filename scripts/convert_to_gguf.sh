#!/usr/bin/env bash
set -euo pipefail

HF_MODEL_DIR="${1:-outputs/gemma4_ai_guru/merged}"
OUT_DIR="${2:-models}"
LLAMA_CPP_DIR="${LLAMA_CPP_DIR:-llama.cpp}"

mkdir -p "${OUT_DIR}"

python "${LLAMA_CPP_DIR}/convert_hf_to_gguf.py" "${HF_MODEL_DIR}" \
  --outfile "${OUT_DIR}/ai-guru-v10-4-f16.gguf" \
  --outtype f16

"${LLAMA_CPP_DIR}/build/bin/llama-quantize" \
  "${OUT_DIR}/ai-guru-v10-4-f16.gguf" \
  "${OUT_DIR}/ai-guru-v10-4-Q8_0.gguf" Q8_0

"${LLAMA_CPP_DIR}/build/bin/llama-quantize" \
  "${OUT_DIR}/ai-guru-v10-4-f16.gguf" \
  "${OUT_DIR}/ai-guru-v10-4-Q4_K_M.gguf" Q4_K_M

echo "Done: ${OUT_DIR}/ai-guru-v10-4-Q8_0.gguf and Q4_K_M.gguf"
