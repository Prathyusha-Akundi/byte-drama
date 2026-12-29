#!/bin/sh
# Rebuild the hook: sh build_hook.sh   -> out/01-hook.mp4 and .srt
set -e
LIB="$HOME/lemo-opuscar"; P="$(cd "$(dirname "$0")" && pwd)"; cd "$P"; mkdir -p check out
node -e "
const fs=require('fs');const s=['engine.js','people.js','hook.js'].map(f=>fs.readFileSync(f,'utf8')).join('\n');
const H=new Function('document','window',s+';return HOOK')({createElement:()=>({getContext:()=>({})})},{});
fs.writeFileSync('check/hook.json',JSON.stringify({dur:H.dur,cues:H.CUES,narr:H.NARR,caps:H.CAPS}))"
"$LIB/.venv/bin/python" hook_mix.py
cd "$LIB"
node core/render/video.mjs "$P" --fps 24 --workers 5 --q part=hook --out "$P/out/hook-video.mp4" | tail -1
sh core/render/mux.sh "$P/out/hook-video.mp4" "$P/out/hook.wav" "$P/out/01-hook.mp4" 24 1 2>&1 | tail -5
.venv/bin/python core/render/srt.py "$P/check/caps.json" "$P/out/01-hook.srt"
