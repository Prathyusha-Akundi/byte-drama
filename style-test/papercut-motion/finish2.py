"""Joins the blur pictures, adds the hit flashes and her captions.  python finish2.py in out part parts"""
import sys, os, numpy as np; from PIL import Image, ImageDraw, ImageFont; from timeline import START, TOTAL
I, O, k, m = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); os.makedirs(O, exist_ok=True); H = os.path.dirname(os.path.abspath(__file__)); F = lambda s: ImageFont.truetype(f'{H}/../../everyday-kurukshetra/assets/fonts/anton.ttf', s); g = lambda s, t: START[s - 1] + t
C = [(g(2, 2.56), g(2, 3.88), 'HOME. NOT FREE.'), (g(3, 2.5), g(3, 3.18), 'VERY.'), (g(4, 3.15), g(4, 4.04), 'STILL HAPPY.'), (g(5, 1.16), g(5, 1.69), 'TRY ME.'), (g(6, 3.28), g(6, 4.38), "I DON'T LEND MONEY."), (g(9, 2.50), g(9, 3.22), 'YOU TOO!'), (g(8, 1.85), g(8, 2.58), 'PICK ONE.'), (g(10, 1.62), g(10, 2.62), 'ANYTHING ELSE?')]
HIT = {round(g(s, t) * 24): xy for s, t, xy in ((1, 2.12, (.5, .36)), (2, 1.60, (.80, .42)), (3, 1.72, (.5, .5)), (4, 2.90, (.45, .36)), (5, 2.10, (.45, .42)), (6, 1.70, (.30, .42)), (6, 2.46, (.5, .45)), (7, 1.90, (.3, .4)), (7, 2.70, (.66, .40)), (10, 5.20, (.5, .42)))}      # where the blow lands on screen. Never more than three flashes in a second
def ink(a, xy, flip, seed):                              # one drawn picture: black ink, cream paper, lines bursting from the blow
    y = a.mean(2); w = np.argsort(np.argsort(y[::8, ::8].ravel())).size; lim = np.percentile(y, 52); b = (y > lim); h, w = y.shape; Y, X = np.mgrid[:h, :w]; dx, dy = X - xy[0] * w, Y - xy[1] * h; ang = np.arctan2(dy, dx); r = np.hypot(dx, dy); rng = np.random.default_rng(seed); n = 90; idx = ((ang + np.pi) / (2 * np.pi) * n).astype(int) % n; start = rng.uniform(.42, .95, n) * w; on = rng.random(n) < .55; line = on[idx] & (r > start[idx]) & (np.abs(((ang + np.pi) / (2 * np.pi) * n) % 1 - .5) < (r - start[idx]) / w * .55)
    b = np.where(line, ~b, b); b = ~b if flip else b; return np.where(b[..., None], np.array([246, 238, 219]), np.array([24, 18, 22])).astype(np.uint8)
for n in range(k, round(TOTAL * 24), m):
    p = [f'{I}/{n:04d}{x}.jpg' for x in ('', *(f'_{i}' for i in range(1, 9)))]; a = np.mean([np.asarray(Image.open(x), dtype=np.float32) for x in p if os.path.exists(x)], 0); t = n / 24
    if n in HIT: a = ink(a, HIT[n], False, n)
    elif n - 1 in HIT: a = ink(a, HIT[n - 1], True, n)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); u = im.width / 1080
    for s, e, w in C:
        if s - .01 <= t < e: q = F(int(111 * u)); q = F(int(96 * u)) if q.getlength(w) > 740 * u else q; d.text((468 * u, 1150 * u), w, '#ffd447', q, anchor='mm', stroke_width=int(10 * u), stroke_fill='#1c1418')
    im.save(f'{O}/{n:04d}.jpg', quality=93)
