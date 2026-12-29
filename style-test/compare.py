"""Labels and tiles all versions: comparison.jpg (stills) and comparison.mp4 (clips in sync, with sound)."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).parent; O = H / "out"; F = str(H.parent / "everyday-kurukshetra/assets/fonts/cg700.ttf"); NAMES = [("threejs", "Current Three.js"), ("impasto", "Impasto"), ("paper-popup", "Paper pop-up"), ("cel-anime-80s", "80s cel anime")]; N = len(NAMES)
def board(rows, w, h, gap=24, top=96, left=0):
    im = Image.new("RGB", (left + N * w + (N + 1) * gap, top + rows * (h + gap)), "#17131c"); d = ImageDraw.Draw(im)
    for i, (_, n) in enumerate(NAMES): d.text((left + gap + i * (w + gap) + w / 2, top / 2), n, font=ImageFont.truetype(F, 50), fill="#fff4e0", anchor="mm")
    return im, lambda i, r: (left + gap + i * (w + gap), top + r * (h + gap))
im, at = board(2, 720, 1280)
for i, (s, _) in enumerate(NAMES):
    for r, k in enumerate(("smile", "gone")): im.paste(Image.open(O / f"{s}_{k}.jpg").resize((720, 1280), Image.LANCZOS), at(i, r))
im.save(O / "comparison.jpg", quality=92)
im, at = board(1, 620, 1102); im.save(O / "board.png"); W = im.width // 2 * 2; HH = im.height // 2 * 2
f = "[0:v]crop=%d:%d:0:0[b0];" % (W, HH) + "".join(f"[{i+1}:v]scale=620:1102[v{i}];" for i in range(N)) + "".join(f"[b{i}][v{i}]overlay={at(i,0)[0]}:{at(i,0)[1]}:shortest=1[b{i+1}];" for i in range(N))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", O / "board.png", *sum([["-i", O / f"{s}.mp4"] for s, _ in NAMES], []), "-filter_complex", f.rstrip(";"), "-map", f"[b{N}]", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-t", "3", "-movflags", "+faststart", O / "comparison.mp4"], check=True)
