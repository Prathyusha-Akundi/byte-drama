#!/usr/bin/env bash
# Full render: ./build.sh episodes/02-dont-hit-send
# Existing 2-second chunks (c000.mp4 ...) are reused. After changing a scene, move its chunks away first.
set -e; cd "$1"
[ -f vo.wav ] || python3 voice.py
python3 snd.py
N=$(python3 -c "import json,math;print(math.ceil(round(json.load(open('t.json'))['dur']*30)/60)-1)")
python3 film.py seg $(seq 0 2 $N) & A=$!; python3 film.py seg $(seq 1 2 $N) & B=$!; wait $A; wait $B
for i in $(seq 0 $N); do printf "file c%03d.mp4\n" $i; done > l.txt
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -shortest -movflags +faststart final.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
