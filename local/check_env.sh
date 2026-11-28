#!/usr/bin/env bash
# Reports what this Mac can do, and which setup path to take.
# Run first:  bash local/check_env.sh

set -uo pipefail

echo "=============================================="
echo " Environment check"
echo "=============================================="

CHIP=$(sysctl -n machdep.cpu.brand_string 2>/dev/null || echo "unknown")
RAM_GB=$(( $(sysctl -n hw.memsize 2>/dev/null || echo 0) / 1073741824 ))
DISK_FREE=$(df -g / 2>/dev/null | awk 'NR==2{print $4}')
OSVER=$(sw_vers -productVersion 2>/dev/null || echo "not macOS")
ARCH=$(uname -m)

echo "chip        : $CHIP"
echo "arch        : $ARCH"
echo "macOS       : $OSVER"
echo "memory      : ${RAM_GB} GB unified"
echo "disk free   : ${DISK_FREE} GB"

for tool in python3 ollama git cmake; do
    if command -v "$tool" >/dev/null 2>&1; then
        printf "%-12s: %s\n" "$tool" "$(command -v $tool)"
    else
        printf "%-12s: NOT INSTALLED\n" "$tool"
    fi
done

echo
echo "=============================================="
echo " Recommended path"
echo "=============================================="

# Merging LoRA into Qwen3-8B holds the full fp16 model in memory: ~16.4 GB
# of weights plus overhead. That, not inference, is the step that decides
# whether this can be done on-device.
if [ "$RAM_GB" -ge 32 ]; then
    echo "MERGE LOCALLY. ${RAM_GB} GB is enough to hold Qwen3-8B in fp16"
    echo "(~16.4 GB) while merging the adapter."
    echo
    echo "  1. bash local/setup.sh"
    echo "  2. python local/merge_adapter.py --adapter <path-to-unzipped-adapter>"
    echo "  3. bash local/make_gguf.sh"
    echo "  4. bash local/install_ollama_model.sh"
    echo "  5. streamlit run local/app.py"
elif [ "$RAM_GB" -ge 16 ]; then
    echo "BORDERLINE at ${RAM_GB} GB. The merge needs ~16.4 GB resident and"
    echo "macOS will swap hard. It usually completes, slowly."
    echo
    echo "  Try locally : as above, but close everything else first."
    echo "  If it stalls: run local/merge_on_kaggle.py in a Kaggle session"
    echo "                (30 GB RAM) and download only the 4.9 GB .gguf."
else
    echo "MERGE ELSEWHERE. ${RAM_GB} GB cannot hold the fp16 model."
    echo
    echo "  Run local/merge_on_kaggle.py in a Kaggle notebook, download the"
    echo "  Q4_K_M .gguf (~4.9 GB), then run steps 4 and 5 here."
    echo "  Inference at 4-bit needs only ~6 GB, so serving is fine."
fi

echo
NEED=45
if [ -n "${DISK_FREE:-}" ] && [ "${DISK_FREE:-0}" -lt "$NEED" ] 2>/dev/null; then
    echo "WARNING: the local merge path needs roughly ${NEED} GB free at peak"
    echo "         (16 base + 16 merged + 16 f16 gguf, before cleanup)."
    echo "         You have ${DISK_FREE} GB. Use the Kaggle path, or free space."
fi

if ! command -v ollama >/dev/null 2>&1; then
    echo "Install Ollama first: https://ollama.com/download"
fi
