#!/bin/bash
# get_film.sh : how far the final render of The Hand is; brings the film home once it is ready. Starts nothing and costs nothing.
cd "$(dirname "$0")"; E=../../everyday-kurukshetra/episodes/the-hand; PY=~/.local/share/uv/tools/modal/bin/python
$PY modal_film.py look final1
for f in final final_no_captions; do [ -s $E/$f.mp4 ] || ~/.local/bin/modal volume get the-hand-film /final1_film/$f.mp4 $E/$f.mp4 2>&1 | tail -1; done
ls -la $E/final*.mp4 2>/dev/null
