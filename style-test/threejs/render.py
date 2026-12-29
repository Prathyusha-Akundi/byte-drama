"""The Three.js version, drawn by the episodes' own engine, which is only read, never changed.
  python threejs/render.py stills | video      (with everyday-kurukshetra/.venv)"""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; TEST = HERE.parent; EK = TEST.parent / "everyday-kurukshetra"
sys.dont_write_bytecode = True; sys.path.insert(0, str(EK / "engine"))
import cv2, film, numpy as np
from playwright.sync_api import sync_playwright

class Serve(film.Quiet):  # /@test/... comes from this folder, everything else from everyday-kurukshetra
    def translate_path(self, path):
        clean = path.split("?")[0]
        return str(TEST / clean[7:]) if clean.startswith("/@test/") and ".." not in clean else super().translate_path(path)
film.Quiet = Serve
W, H, FPS = 1080, 1920, 30
grain = np.random.default_rng(5).integers(0, 7, (6, H, W, 1), "u1").repeat(3, 3)
y, x = np.mgrid[0:H, 0:W]
vignette = np.clip(255 * (1 - .3 * (((x - W / 2) / (W * .78)) ** 2 + ((y - H / 2) / (H * .7)) ** 2) ** 1.5), 0, 255).astype("u1")[..., None].repeat(3, 2)
out = TEST / "out"; out.mkdir(exist_ok=True)
with sync_playwright() as p:
    js = film.open_page(p, film.ROOT / "@test/threejs")
    frame = lambda n: cv2.add(cv2.multiply(film.grab(js, f"draw({n / FPS})"), vignette, scale=1 / 255), grain[n % 6])
    if sys.argv[1] == "stills":
        for name, t in (("smile", .5), ("gone", 2.8)): cv2.imwrite(str(out / f"threejs_{name}.jpg"), frame(round(t * FPS))[..., ::-1], [1, 95])
    else:
        enc = subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709 -c:v libx264 -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709".split() + [out / "threejs_silent.mp4"], stdin=subprocess.PIPE)
        for n in range(90): enc.stdin.write(frame(n).tobytes())
        enc.stdin.close(); assert enc.wait() == 0
