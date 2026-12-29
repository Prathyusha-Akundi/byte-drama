#!/bin/sh
# Four stills, 60 poses, sound, and the finished clip in out/origami.mp4. ./build.sh mux only joins picture and sound.
# ./build.sh previs makes out/previs.mp4 in about a minute: same poses and sound, half size, rougher light. Review the motion there first.
set -e; cd "$(dirname "$0")"; B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
if [ "$1" = previs ]; then
  "$B" -b --factory-startup -P animate.py -- 0.5 24 "$PWD/out/previs" 0 60 1; ../../everyday-kurukshetra/.venv/bin/python sound.py
  ffmpeg -v error -y -framerate 12 -i out/previs/%03d.png -i out/origami.wav -af volume=8dB -r 24 -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -t 5 -movflags +faststart out/previs.mp4; exit
fi
[ "$1" = mux ] || { "$B" -b --factory-startup -P stills.py; "$B" -b --factory-startup -P animate.py; }
../../everyday-kurukshetra/.venv/bin/python sound.py
N="loudnorm=I=-14:TP=-1.5:LRA=11"
M=$(ffmpeg -hide_banner -i out/origami.wav -af $N:print_format=json -f null - 2>&1 | python3 -c "import sys,re,json;d=json.loads(re.search(r'\{.*\}',sys.stdin.read(),re.S)[0]);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
# each pose is held for two frames, so 12 poses a second play cleanly at 24
ffmpeg -v error -y -framerate 12 -i out/frames/%03d.png -i out/origami.wav -af "$N:$M,aresample=48000" -r 24 -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 192k -t 5 -movflags +faststart out/origami.mp4
