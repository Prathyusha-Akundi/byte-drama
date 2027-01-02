"""Blur, hit flashes, captions, sound, film.  python finish_film.py PICTURES plan.json sound.mp4 OUTDIR [frame ...]
Writes final.mp4 and final_no_captions.mp4, or just those frames as still pictures."""
import sys, os, json, subprocess; import numpy as np; from multiprocessing import Pool; from PIL import Image, ImageDraw, ImageFilter
I, PLAN, SOUND, O, *only = sys.argv[1:]; plan = {int(k): v for k, v in json.load(open(PLAN)).items()}; N = len(plan)
sys.argv = ['finish2.py', I, '/tmp/unused', '999999', '1']; import finish2 as F      # its captions, flashes and ink drawing; its own loop finds nothing to do
def picture(n):
    while plan[n] == 0: n -= 1
    return np.mean([np.asarray(Image.open(f'{I}/{n:04d}' + (f'_{k}' if k else '') + '.jpg').convert('RGB'), dtype=np.float32) for k in range(plan[n])], 0)
class dark:                                              # the drawn hit: one sharp picture, and a line between black and white that keeps her face readable on real paper skin
    def __getattr__(s, k): return getattr(np, k)
    def percentile(s, y, q): return np.percentile(y, 26)
F.np = dark()
def drawn(n, h, flip):
    while plan[n] == 0: n -= 1
    return F.ink(np.asarray(Image.open(f'{I}/{n:04d}.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(2)), dtype=np.float32), F.HIT[h], flip, h + flip)
def make(n):
    t = n / 24; a = drawn(n, n, False) if n in F.HIT else drawn(n, n - 1, True) if n - 1 in F.HIT else picture(n)
    im = Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8)); clean = im.tobytes(); d = ImageDraw.Draw(im); u = im.width / 1080
    for s, e, w in F.C:
        if s - .01 <= t < e: q = F.F(int(111 * u)); q = F.F(int(96 * u)) if q.getlength(w) > 740 * u else q; d.text((468 * u, 1150 * u), w, '#ffd447', q, anchor='mm', stroke_width=int(10 * u), stroke_fill='#1c1418')
    return im.tobytes(), clean, im.size
if __name__ == '__main__':
    os.makedirs(O, exist_ok=True)
    if only: [Image.frombytes('RGB', s, b).save(f'{O}/{n:04d}.jpg', quality=93) for n in map(int, only) for b, _, s in [make(n)]]; sys.exit()
    gone = [f'{n}_{k}' for n in plan for k in range(plan[n]) if not os.path.exists(f'{I}/{n:04d}' + (f'_{k}' if k else '') + '.jpg')]
    if gone: print('MISSING', len(gone), gone[:20]); sys.exit(2)
    def film(name): return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '24', '-i', '-', '-i', SOUND, '-map', '0:v', '-map', '1:a', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'copy', '-movflags', '+faststart', f'{O}/{name}.mp4'], stdin=subprocess.PIPE)
    a, b = film('final'), film('final_no_captions')
    with Pool(os.cpu_count()) as p:
        for x, y, _ in p.imap(make, range(N), chunksize=4): a.stdin.write(x); b.stdin.write(y)
    for f in (a, b): f.stdin.close(); assert f.wait() == 0
    print('FILM', N)
