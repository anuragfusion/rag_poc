#!/usr/bin/env bash
# One-time local setup: virtualenv + dependencies.
# Usage: bash local/setup.sh
set -euo pipefail

cd "$(dirname "$0")/.."
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -q --upgrade pip

# torch on Apple Silicon ships with Metal (MPS) support in the default wheel.
pip install -q \
    "torch>=2.4" \
    "transformers>=4.57" \
    "peft>=0.17" \
    "accelerate>=1.0" \
    "sentence-transformers>=3.0" \
    "streamlit>=1.40" \
    "openai>=1.50"

python - <<'PY'
import torch, platform
print(f"python  {platform.python_version()}")
print(f"torch   {torch.__version__}")
print(f"MPS     {'available' if torch.backends.mps.is_available() else 'NOT available'}")
PY

echo
echo "Done. Activate with:  source .venv/bin/activate"
