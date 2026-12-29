#!/bin/sh
# Build one story chapter: sh build_part.sh sameer 03 [sound]   -> out/03-sameer.mp4 and .srt
set -e
N=$1; LIB="$HOME/lemo-opuscar"; P="$(cd "$(dirname "$0")" && pwd)"; cd "$P"; mkdir -p check out
node -e "
const fs=require('fs');const s=['engine','people','scenes','vine','hook','divya','sameer','anu','nikita','kavita','tanvi','night','$N'].filter((x,i,a)=>a.indexOf(x)===i).map(f=>fs.readFileSync(f+'.js','utf8')).join('\n');
const H=new Function('document','window',s+';return '+'$N'.toUpperCase())({createElement:()=>({getContext:()=>({})})},{});
fs.writeFileSync('check/$N.json',JSON.stringify({dur:H.dur,V:H.V,srt:H.SRT,flt:H.FLT,rw:H.RW,dots:H.DOTS}))"
"$LIB/.venv/bin/python" "${N}_mix.py"
[ "$3" = sound ] && exit
cd "$LIB"
node core/render/video.mjs "$P" --fps 24 --workers 6 --q "part=$N" --out "$P/out/$N-video.mp4" | tail -1
sh core/render/mux.sh "$P/out/$N-video.mp4" "$P/out/$N.wav" "$P/out/$2-$N.mp4" 24 1 2>&1 | tail -5
.venv/bin/python core/render/srt.py "$P/check/$N-caps.json" "$P/out/$2-$N.srt"
