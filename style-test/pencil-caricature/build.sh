#!/bin/bash
# Renders pencil-caricature.mp4 into out/. LIB = the Lemo-Opuscar library (only its render tools are used).
set -e; LIB=${LIB:-$HOME/lemo-opuscar}; HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$HERE/out"
"$LIB/.venv/bin/python" "$HERE/sound.py"
cd "$LIB"; node core/render/video.mjs "$HERE" --fps 30 --size 1080x1920 --out "$HERE/out/silent.mp4"
LEMO_COLOR=bt709 sh core/render/mux.sh "$HERE/out/silent.mp4" "$HERE/out/mix.wav" "$HERE/out/pencil-caricature.mp4" 30 0
