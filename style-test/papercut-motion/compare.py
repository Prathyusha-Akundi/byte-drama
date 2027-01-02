"""Panels side by side with labels, 12 poses a second in a 24 fps video.  python compare.py out.mp4 folder=LABEL [folder=LABEL ...]"""
import subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFont
font = ImageFont.truetype(os.path.dirname(os.path.abspath(__file__)) + '/../../everyday-kurukshetra/assets/fonts/anton.ttf', 34)
out, *p = sys.argv[1:]; p = [x.rsplit('=', 1) for x in p]; W, H = 432, 768; im = Image.new('RGBA', (W * len(p), H)); d = ImageDraw.Draw(im)
for i, (_, t) in enumerate(p): d.text((W * i + W / 2, 40), t, font=font, fill='#fff6e0', stroke_width=4, stroke_fill='#1b1b1b', anchor='mm')
png = tempfile.mktemp('.png'); im.save(png); n = len(p); ins = sum((['-framerate', '12', '-i', f'{f}/%03d.png'] for f, _ in p), [])
g = ''.join(f'[{i}]scale={W}:{H},setsar=1[v{i}];' for i in range(n)) + ''.join(f'[v{i}]' for i in range(n)) + (f'hstack={n}[s];' if n > 1 else 'null[s];') + f'[s][{n}]overlay,fps=24,format=yuv420p'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-i', png, '-filter_complex', g, '-c:v', 'libx264', '-crf', '17', out], check=True); os.remove(png); print('SAVED', out)
