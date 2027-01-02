"""python strip.py PICTURES OUT.mp4 [loops]   a rough loop as YouTube would show it: the computer strip on top, the phone strip below, at 24 a second."""
import glob, subprocess, sys; from PIL import Image, ImageDraw, ImageFont
fs = sorted(glob.glob(sys.argv[1] + '/anim_*.jpg')); F = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 24); out = []
for f in fs:
    a = Image.open(f).convert('RGB'); w, h = a.size; y0, y1 = h * 508 / 1440, h * 932 / 1440; m = Image.new('RGB', (1600, 640), '#0f0f0f'); d = ImageDraw.Draw(m)
    d.text((20, 10), 'computer', font=F, fill='#aaa'); m.paste(a.resize((1560, 258), Image.LANCZOS, box=(0, y0, w, y1)), (20, 44))
    d.text((20, 326), 'phone', font=F, fill='#aaa'); m.paste(a.resize((940, 258), Image.LANCZOS, box=(w * 507 / 2560, y0, w * 2053 / 2560, y1)), (20, 360)); out.append(m.tobytes())
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1600x640', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-threads', '4', '-movflags', '+faststart', sys.argv[2]], stdin=subprocess.PIPE)
for _ in range(int((sys.argv[3:] or [2])[0])):
    for b in out: p.stdin.write(b)
p.stdin.close(); print(len(out), 'pictures', 'ok' if p.wait() == 0 else 'ffmpeg failed')
