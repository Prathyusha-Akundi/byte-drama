#!/bin/sh
# Rebuild "Why they say it" + Divya: sh build_divya.sh   -> out/02-divya.mp4 and .srt
set -e
LIB="$HOME/lemo-opuscar"; P="$(cd "$(dirname "$0")" && pwd)"; cd "$P"; mkdir -p check out
node -e "
const fs=require('fs');const s=['engine.js','people.js','scenes.js','vine.js','hook.js','divya.js'].map(f=>fs.readFileSync(f,'utf8')).join('\n');
const H=new Function('document','window',s+';return DIVYA')({createElement:()=>({getContext:()=>({})})},{});
fs.writeFileSync('check/divya.json',JSON.stringify({dur:H.dur,V:H.V,srt:H.SRT,warp:H.WARP,flt:H.FLT,rw:[33.95,36.6,32.9,20.75]}))"
"$LIB/.venv/bin/python" divya_mix.py
[ "$1" = sound ] && exit
cd "$LIB"
node core/render/video.mjs "$P" --fps 24 --workers 6 --q part=divya --out "$P/out/divya-video.mp4" | tail -1
sh core/render/mux.sh "$P/out/divya-video.mp4" "$P/out/divya.wav" "$P/out/02-divya.mp4" 24 1 2>&1 | tail -5
.venv/bin/python core/render/srt.py "$P/check/divya-caps.json" "$P/out/02-divya.srt"
