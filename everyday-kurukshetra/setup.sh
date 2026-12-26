#!/usr/bin/env bash
# One-time setup. macOS: needs Homebrew. Downloads the voice model (about 350 MB).
set -e; cd "$(dirname "$0")"
if [ "$(uname)" = Darwin ]; then brew install ffmpeg node fribidi; fi
python3 -m venv .venv
# lets Pillow find fribidi, which Sanskrit letters need to join correctly
if [ "$(uname)" = Darwin ]; then echo 'export DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib"' >> .venv/bin/activate; fi
. .venv/bin/activate; pip install -r requirements.txt; playwright install chromium; npm install
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -f assets/voice/$f ] || { curl -fL -o assets/voice/$f.part $B/$f && mv assets/voice/$f.part assets/voice/$f; }; done
python -c "from PIL import features; print('Sanskrit text shaping (raqm):', features.check('raqm'))"
