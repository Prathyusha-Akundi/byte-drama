#!/bin/bash
# cut2.sh pictures finished film.mp4 : finish the pictures in four parts at once, make the sound, join
cd "$(dirname "$0")"; P=../../everyday-kurukshetra/.venv/bin/python
for i in 0 1 2 3; do $P finish2.py $1 $2 $i 4 & done; $P previs2_sound.py $2.wav & wait
ffmpeg -v error -y -framerate 24 -i $2/%04d.jpg -i $2.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest $3; ffprobe -v error -show_entries format=duration,size -of csv=p=0 $3
