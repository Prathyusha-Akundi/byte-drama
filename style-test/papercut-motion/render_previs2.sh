#!/bin/bash
# render_previs2.sh outdir : the ten shots in three Blenders at once
cd "$(dirname "$0")"; O=$1; mkdir -p $O; B="/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P previs2.py -- $O shot"
for g in "1 2 9 10" "3 4 5" "6 7 8"; do ($B $g 2>&1 | grep -E "Error|line [0-9]|Trace|DONE") & done; wait
