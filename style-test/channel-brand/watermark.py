# The small mark YouTube puts in the corner of videos (150 x 150, clear background), drawn flat so it still reads at about 40 pixels.
import math, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter
OUT, BIG = 'options/watermark/', 1200
GREEN, GREEN2, SUN, SUN2, IVORY, DARK, STEEL, STEEL2 = '#0b6b41', '#08502f', '#fbb41a', '#f08c0a', '#fff6e2', '#14201a', '#e9f0ee', '#a9b9b5'
P = lambda q: (BIG / 2 + q[0] * BIG / 2, BIG / 2 - q[1] * BIG / 2)
new = lambda: Image.new('RGBA', (BIG, BIG), (0, 0, 0, 0))
ring = lambda r, n=40, c=(0, 0): [(c[0] + r * math.cos(2 * math.pi * (i + .5) / n), c[1] + r * math.sin(2 * math.pi * (i + .5) / n)) for i in range(n)]
def put(im, pts, colour, shadow=0, inside=None):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon([P(q) for q in pts], fill=255)
    if inside: m = ImageChops.multiply(m, inside)
    if shadow:
        s = ImageChops.offset(m, 10, 16).filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * shadow)); im.paste(Image.composite(Image.new('RGBA', im.size, (0, 0, 0, 255)), im, s), (0, 0), im.getchannel('A'))      # the shadow falls only on the paper below
    im.paste(Image.new('RGBA', im.size, colour), (0, 0), m)
def turn(pts, deg, at=(0, 0)):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); return [(at[0] + x * c - y * s, at[1] + x * s + y * c) for x, y in pts]
def badge():
    im = new(); put(im, ring(.985, 72), IVORY); put(im, ring(.915, 72), GREEN); return im
def piece(im, r, keep, move, tone):      # part of the sun: the side of each cut line that is kept, moved a little away from the cut
    poly = ring(r, 36)
    for a, side, gap in keep:
        n = (-math.sin(math.radians(a)) * side, math.cos(math.radians(a)) * side); out = []
        for p, q in zip(poly, poly[1:] + poly[:1]):
            u, v = (p[0] * n[0] + p[1] * n[1] - gap, q[0] * n[0] + q[1] * n[1] - gap)
            if u >= 0: out.append(p)
            if u * v < 0: k = u / (u - v); out.append((p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k))
        poly = out
    put(im, [(x + move[0], y + move[1]) for x, y in poly], tone, .45)
def slash(im, deg, long, wide, shadow=.35):
    n = 24; e = [(long * (2 * i / n - 1), wide * max(0, 1 - abs(2 * i / n - 1) ** 2.2)) for i in range(n + 1)]; put(im, turn([(x, w) for x, w in e] + [(x, -w) for x, w in e[::-1]], deg), IVORY, shadow)
def halves(im, a, gap, move, r=.74):
    d = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    for side, tone in ((1, SUN), (-1, SUN2)): piece(im, r, [(a, side, gap)], (d[0] * move * side, d[1] * move * side), tone)
def sliced():
    im = badge(); halves(im, 34, .10, .09); slash(im, 34, .93, .070, 0); return im
def katana(im, deg, at, k=1.0, edge=0):
    bend = lambda x: .055 * ((x - .35) / .9) ** 2; T = lambda pts: turn([(x * k, y * k) for x, y in pts], deg, at); xs = [-.18 + 1.10 * i / 14 for i in range(15)]; g = edge
    up, mid, low = [(x, bend(x) + .095) for x in xs], [(x, bend(x) + .020) for x in xs], [(x, bend(x) - .095) for x in xs]; tip = (1.10, bend(1.10) + .085)
    grip = lambda h, a=-.92, b=-.20: [(a, -h), (b, -h), (b, h), (a, h)]
    if g: [put(im, T(q), DARK) for q in ([(x, y + g) for x, y in up] + [(tip[0] + g * 1.6, tip[1] + g * .6)] + [(x, y - g) for x, y in low[::-1]], grip(.110 + g, -1.0 - g, -.14), [(-.28 - g, -.25 - g), (-.12 + g, -.25 - g), (-.12 + g, .25 + g), (-.28 - g, .25 + g)])]
    put(im, T(up + [tip] + low[::-1]), STEEL, .5); put(im, T(up + [tip] + mid[::-1]), STEEL2)
    put(im, T(grip(.110)), GREEN2, .5)
    for i in range(4): x = -.80 + .165 * i; put(im, T([(x - .060, 0), (x, .086), (x + .060, 0), (x, -.086)]), IVORY)
    put(im, T([(-1.0, -.125), (-.89, -.125), (-.89, .125), (-1.0, .125)]), SUN, .3); put(im, T([(-.28, -.25), (-.12, -.25), (-.12, .25), (-.28, .25)]), SUN, .5); return im
def sword():
    im = badge(); halves(im, 40, .05, .07); return katana(im, 40, (-.035, -.065), .90, .026)
def face():
    src = Image.open('options/final/display_picture_3A.png').convert('RGBA'); x, y, r = 482, 572, 272; pic = src.crop((x - r, y - r, x + r, y + r)).resize((BIG, BIG), Image.LANCZOS); im = new(); put(im, ring(.985, 72), IVORY)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon([P(q) for q in ring(.915, 72)], fill=255); im.paste(pic, (0, 0), m); return im
MARKS = dict(A_sliced_sun=sliced, B_katana=sword, C_her_face=face)      # an X cut was tried too: in a video's corner it looks like a close button
if __name__ == '__main__':
    for n, f in MARKS.items(): f().resize((150, 150), Image.LANCZOS).save(OUT + n + '.png', optimize=True)
