#!/usr/bin/env bash
# Convert the merged HF model to GGUF and quantize it for Ollama.
#
#   f16 GGUF  ~16 GB  (intermediate, deleted at the end unless you keep it)
#   Q4_K_M    ~4.9 GB (what you actually run)
#
# Q4_K_M is the usual default for good reason: on an 8B it costs very little
# measurable quality against f16 while cutting memory by ~70%. If you have
# RAM to spare and want a little more headroom on exact figures, Q5_K_M
# (~5.7 GB) is the next step up -- set QUANT=Q5_K_M.
#
# Usage: bash local/make_gguf.sh [merged_dir]

set -euo pipefail

MERGED="${1:-./qwen3-8b-insurance-merged}"
QUANT="${QUANT:-Q4_K_M}"
OUTNAME="${OUTNAME:-qwen3-8b-insurance}"
LCPP="${LCPP:-./llama.cpp}"
KEEP_F16="${KEEP_F16:-0}"

[ -d "$MERGED" ] || { echo "merged model not found: $MERGED"; exit 1; }

if [ ! -d "$LCPP" ]; then
    echo "==> cloning llama.cpp"
    git clone --depth 1 https://github.com/ggml-org/llama.cpp "$LCPP"
fi

if [ ! -x "$LCPP/build/bin/llama-quantize" ]; then
    echo "==> building llama.cpp (Metal enabled by default on Apple Silicon)"
    cmake -S "$LCPP" -B "$LCPP/build" -DCMAKE_BUILD_TYPE=Release
    cmake --build "$LCPP/build" --config Release -j"$(sysctl -n hw.ncpu)" \
          --target llama-quantize llama-cli
fi

echo "==> installing conversion deps"
python3 -m pip install -q -r "$LCPP/requirements/requirements-convert_hf_to_gguf.txt" \
    || python3 -m pip install -q numpy sentencepiece protobuf transformers gguf

F16="${OUTNAME}-f16.gguf"
Q="${OUTNAME}-${QUANT}.gguf"

if [ ! -f "$F16" ]; then
    echo "==> converting to f16 GGUF (this takes a few minutes)"
    python3 "$LCPP/convert_hf_to_gguf.py" "$MERGED" --outfile "$F16" --outtype f16
fi

echo "==> quantizing to $QUANT"
"$LCPP/build/bin/llama-quantize" "$F16" "$Q" "$QUANT"

if [ "$KEEP_F16" != "1" ]; then
    echo "==> removing the f16 intermediate (KEEP_F16=1 to keep it)"
    rm -f "$F16"
fi

ls -lh "$Q"
echo
echo "next: bash local/install_ollama_model.sh $Q"
