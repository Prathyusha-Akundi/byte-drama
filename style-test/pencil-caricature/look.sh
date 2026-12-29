#!/bin/bash
# look.sh 0.5 3 7.5 : stills at those seconds plus a contact sheet, in out/
HERE=$(cd "$(dirname "$0")" && pwd); LIB=${LIB:-$HOME/lemo-opuscar}; mkdir -p "$HERE/out/stills"; rm -f "$HERE"/out/stills/*.jpg
(cd "$LIB" && node core/render/still.mjs "$HERE" "$@" --size 1080x1920 --out "$HERE/out/stills")
"$HERE/../../everyday-kurukshetra/.venv/bin/python" - "$HERE/out" "$@" <<'P'
import sys; from PIL import Image
o, *ts = sys.argv[1:]; n = len(ts); c = min(n, 5); r = -(-n // c); s = Image.new("RGB", (400 * c, 711 * r))
for i, t in enumerate(ts): s.paste(Image.open(f"{o}/stills/t_{t}.jpg").resize((400, 711), 3), (i % c * 400, i // c * 711))
s.save(f"{o}/sheet.jpg", quality=92)
P
