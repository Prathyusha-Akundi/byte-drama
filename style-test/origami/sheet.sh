#!/bin/sh
# Puts the four stills side by side. sheet.sh [prefix] [height]
cd "$(dirname "$0")/out"; P=$1; H=${2:-960}
ffmpeg -v error -y -i ${P}neutral.png -i ${P}smile.png -i ${P}folded.png -i ${P}sad.png -filter_complex "[0]scale=-2:$H[a];[1]scale=-2:$H[b];[2]scale=-2:$H[c];[3]scale=-2:$H[d];[a][b][c][d]hstack=4" -frames:v 1 -q:v 2 ${P}four.jpg
