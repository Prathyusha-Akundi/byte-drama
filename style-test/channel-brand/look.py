"""python look.py PICTURES OUT.jpg [full]   the computer strip of every loop picture, with the phone part marked; full = the whole 16:9 picture."""
import glob, sys; from PIL import Image, ImageDraw, ImageEnhance
fs = sorted(glob.glob(sys.argv[1] + '/anim_*.jpg')); full = len(sys.argv) > 3; W = 900; H = 506 if full else 149; cols = 2; m = Image.new('RGB', (W * cols + 10, (H + 6) * -(-len(fs) // cols)))
for i, f in enumerate(fs):
    a = Image.open(f); w, h = a.size; a = a if full else a.crop((0, round(h * 508 / 1440), w, round(h * 932 / 1440))); a = a.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(a); d.text((6, 4), f[-8:-4], fill='white')
    if not full: d.line((178, H - 8, 178, H), fill='red', width=2); d.line((722, H - 8, 722, H), fill='red', width=2)
    m.paste(a, ((W + 10) * (i % cols), (H + 6) * (i // cols)))
m.save(sys.argv[2], quality=92)
