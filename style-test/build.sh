#!/bin/bash
# Renders everything into out/ (ONLY=cel-anime-80s ./build.sh renders just that one) and prints how long each version took. LIB = the Lemo-Opuscar library.
set -e; LIB=${LIB:-$HOME/lemo-opuscar}; HERE=$(cd "$(dirname "$0")" && pwd); O="$HERE/out"; PY="$HERE/../everyday-kurukshetra/.venv/bin/python"; mkdir -p "$O/stills"; [ -n "$ONLY" ] || : > "$O/times.txt"
now() { python3 -c 'import time;print(time.time())'; }
took() { python3 -c "print(f'$1 {$3-$2:.1f}s')" | tee -a "$O/times.txt"; }
for s in ${ONLY:-impasto paper-popup cel-anime-80s}; do
  a=$(now); (cd "$LIB"; node core/render/still.mjs "$HERE" 0.5 2.8 --size 1080x1920 --q style=$s --prefix ${s}_ --out "$O/stills" >/dev/null); b=$(now); took "$s two stills" $a $b
  (cd "$LIB"; node core/render/video.mjs "$HERE" --fps 30 --size 1080x1920 --q style=$s --out "$O/${s}_silent.mp4" >/dev/null); took "$s clip" $b $(now)
  mv "$O/stills/${s}_0.5.jpg" "$O/${s}_smile.jpg"; mv "$O/stills/${s}_2.8.jpg" "$O/${s}_gone.jpg"
done
[ -n "$ONLY" ] || { a=$(now); "$PY" "$HERE/threejs/render.py" stills; b=$(now); took "threejs two stills" $a $b; "$PY" "$HERE/threejs/render.py" video; took "threejs clip" $b $(now); }
"$LIB/.venv/bin/python" "$HERE/sound.py"
for s in threejs impasto paper-popup cel-anime-80s; do (cd "$LIB"; sh core/render/mux.sh "$O/${s}_silent.mp4" "$O/$s.wav" "$O/$s.mp4" 30 0); done
"$PY" "$HERE/compare.py"
# her character images, in three outfits
for l in traditional modern blue; do (cd "$LIB"; node core/render/still.mjs "$HERE" 0 --size 1080x1920 --q "style=character&look=$l" --prefix her_${l}_ --out "$O/stills" >/dev/null); mv "$O/stills/her_${l}_0.jpg" "$O/her_$l.jpg"; done
