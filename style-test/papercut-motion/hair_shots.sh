#!/bin/bash
# old and new hair from behind, side by side -> $1/compare.png
B="/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P hair_look.py --"; O=$1
(for a in 180 145; do $B lead_standing $O/old_$a.png $a; done 2>&1 | grep -E "Error|line [0-9]") &
(for a in 180 145; do $B lead_standing_v2 $O/new_$a.png $a; done 2>&1 | grep -E "Error|line [0-9]") &
($B lead_standing_v2 $O/new_90.png 90 2>&1 | grep -E "Error|line [0-9]") & wait
../../everyday-kurukshetra/.venv/bin/python - $O <<'PY'
import sys; from PIL import Image,ImageDraw
S=sys.argv[1]+'/'; f=['old_180','new_180','old_145','new_145','new_90']; a=[Image.open(S+x+'.png').convert('RGB') for x in f]; w,h=a[0].size; im=Image.new('RGB',(w*5,h))
for i,x in enumerate(a): ImageDraw.Draw(x).text((8,8),f[i],fill='red'); im.paste(x,(w*i,0))
im.save(S+'compare.png'); print(im.size)
PY
