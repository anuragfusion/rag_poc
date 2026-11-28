#!/usr/bin/env bash
# Register the quantized model with Ollama.
#
# The TEMPLATE below is the important part. It reproduces the exact prompt
# shape the model was trained on: ChatML, with Qwen3's empty <think></think>
# block pre-filled before the assistant's turn. That block is what
# enable_thinking=False produced during training, so matching it here keeps
# inference and training aligned. Get this wrong and the model starts
# emitting stray thinking tags into its answers.
#
# Usage: bash local/install_ollama_model.sh [gguf] [model_name]

set -euo pipefail

GGUF="${1:-qwen3-8b-insurance-Q4_K_M.gguf}"
NAME="${2:-insurance-qwen3}"

[ -f "$GGUF" ] || { echo "gguf not found: $GGUF"; exit 1; }
command -v ollama >/dev/null || { echo "install Ollama: https://ollama.com/download"; exit 1; }

ABS=$(cd "$(dirname "$GGUF")" && pwd)/$(basename "$GGUF")

cat > Modelfile <<EOF
FROM ${ABS}

TEMPLATE """{{ if .System }}<|im_start|>system
{{ .System }}<|im_end|>
{{ end }}<|im_start|>user
{{ .Prompt }}<|im_end|>
<|im_start|>assistant
<think>

</think>

"""

PARAMETER stop "<|im_end|>"
PARAMETER stop "<|im_start|>"

# Low temperature: this model's job is to report figures from sources, not
# to be interesting. Sampling creativity here shows up as wrong limits.
PARAMETER temperature 0.1
PARAMETER top_p 0.9
PARAMETER repeat_penalty 1.05

# Grounded prompts carry 2-5 retrieved chunks and run ~2,500 tokens, so the
# 2048 default would silently truncate the sources out of the window.
PARAMETER num_ctx 8192
EOF

echo "==> creating Ollama model '$NAME'"
ollama create "$NAME" -f Modelfile

echo
echo "==> smoke test"
ollama run "$NAME" "In one sentence: what does coverage Symbol 7 mean?" || true

echo
echo "Model registered as '$NAME'."
echo "next: streamlit run local/app.py"
