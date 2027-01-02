"""A judgment sheet: printed paper that bends, folds into a sharp plane, wraps round a shoe and crushes into a ball.
The sheet is W x H, its words face +z, y is up. The plane's nose is +x and its keel +z, so the words end up outside, under the wings.
crush() works out every step of the crumple once; Sheet draws any step.
Words: python judge.py words.png "LINE ONE" "LINE TWO"  (run with the project's own Python, it needs Pillow)"""
import os, sys
W, H, KEEL = .98, .60, .075; HERE = os.path.dirname(os.path.abspath(__file__)); FONT = f'{HERE}/../../everyday-kurukshetra/assets/fonts/anton.ttf'


def print_words(path, lines, px=1700):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('L', (px, round(px * H / W)), 0); d = ImageDraw.Draw(im); room = im.height * .80 / len(lines); size = 40
    while True:
        f = ImageFont.truetype(FONT, size + 4); wide = max(d.textlength(l, f) for l in lines)
        if wide > px * .88 or (size + 4) * 1.16 > room: break
        size += 4
    f = ImageFont.truetype(FONT, size); step = size * 1.16; y = im.height / 2 - step * (len(lines) - 1) / 2
    for i, l in enumerate(lines): d.text((px / 2, y + i * step), l, 255, f, anchor='mm')
    im.save(path)


if __name__ == '__main__' and not any('blender' in a.lower() for a in sys.argv[:1]): print_words(sys.argv[1], sys.argv[2:]); sys.exit()

import bpy, numpy as np
from mathutils import Vector as V, Matrix as M, geometry
import materials
sheets = materials.sheets


def grid(seed, nx=17, ny=11):
    """Uneven triangles, so the folds never line up."""
    rnd = np.random.default_rng(seed); p = []
    for j in range(ny):
        for i in range(nx):
            x, y = (i / (nx - 1) - .5) * W, (j / (ny - 1) - .5) * H
            if 0 < i < nx - 1: x += rnd.uniform(-.34, .34) * W / nx
            if 0 < j < ny - 1: y += rnd.uniform(-.34, .34) * H / ny
            p.append((x, y))
    edge = lambda deg: (W / 2 - H / 2 / np.tan(np.radians(deg)), H / 2); lines = [((W / 2, 0), (-W / 2, 0))] + [((W / 2, 0), (edge(d)[0], e * H / 2)) for d in (22.5, 45, 67.5) for e in (1, -1)] + [((W / 2 - KEEL / np.tan(np.radians(22.5)), e * KEEL), (-W / 2, e * KEEL)) for e in (1, -1)]
    k = len(p); p += [q for l in lines for q in l]; r = geometry.delaunay_2d_cdt([V(q) for q in p], [(k + 2 * i, k + 2 * i + 1) for i in range(len(lines))], [], 0, 1e-5); v = np.array([(q.x, q.y, 0) for q in r[0]]); f = [tuple(t) for t in r[2]]
    return v, [t if np.cross(v[t[1]] - v[t[0]], v[t[2]] - v[t[0]])[2] > 0 else t[::-1] for t in f]


def plane(v, f):
    """The flat sheet folded as far as f: 1 = corners in, 2 = corners in again, 3 = in half, 4 = wings down."""
    up = np.where(v[:, 1] < 0, -1, 1); x, y, z = v[:, 0].copy(), np.abs(v[:, 1]), v[:, 2].copy(); part = lambda i: min(1, max(0, f - i)) ** .8; ang = np.degrees(np.arctan2(y, W / 2 - x))
    def over(on, deg, turn):                              # fold everything beyond a line from the nose
        nonlocal x, y, z
        d, n = np.array((-np.cos(np.radians(deg)), np.sin(np.radians(deg)))), np.array((np.sin(np.radians(deg)), np.cos(np.radians(deg)))); a = (x - W / 2) * d[0] + y * d[1]; b = (x - W / 2) * n[0] + y * n[1]; c, s = np.cos(np.radians(turn)), np.sin(np.radians(turn))
        b2, z2 = b * c + z * s, z * c - b * s; x = np.where(on, W / 2 + a * d[0] + b2 * n[0], x); y = np.where(on, a * d[1] + b2 * n[1], y); z = np.where(on, z2, z)
    over(ang > 45.01, 45, 176 * part(0)); now = np.where(ang > 45.01, 90 - ang, ang); over(now > 22.51, 22.5, 175 * part(1))
    A, B = np.radians(80 * part(2)), np.radians(75 * part(3)); k = np.minimum(y, KEEL); w = np.maximum(y - KEEL, 0) * (1 - .45 * part(2));      # as narrow as one more fold would make it: sharper
    t = np.where(y > KEEL, A - B, A)
    return np.c_[x, (k * np.cos(A) + w * np.cos(A - B) + z * np.sin(t)) * up, -k * np.sin(A) - w * np.sin(A - B) + z * np.cos(t)]


def crush(seed=1, ball=.115, wrap=26, squeeze=46, nose=False):
    """All steps to a ball. A flat sheet flies on round the shoe or palm that stops it; a plane (nose) folds up against what it hits."""
    v, f = grid(seed); rnd = np.random.default_rng(seed + 50); e = np.array(sorted({tuple(sorted((t[i], t[(i + 1) % 3]))) for t in f for i in range(3)})); a, b = e.T; rest = np.linalg.norm(v[a] - v[b], axis=1)
    n = len(v); rest = np.minimum(rest, np.linalg.norm(plane(v, 4)[a] - plane(v, 4)[b], axis=1)) if nose else rest; count = np.bincount(e.ravel(), minlength=n)[:, None]; x = (plane(v, 4) if nose else v) + np.c_[np.zeros((n, 2)), rnd.normal(0, .004 * (not nose), n)]; vel = np.zeros((n, 3)); vel[:, 0 if nose else 2] = 3.6 if nose else -3.6; dt = 1 / 240; out = [x.copy()]
    half, mid, heart = np.array((.058, .135, .11)), np.array((0, 0, -.112)), np.array((W / 2 - ball, 0, -.05) if nose else (0, .02, ball - .005)); squash = rnd.uniform(.86, 1.12, 3)
    for k in range(wrap + squeeze + 8):
        p = x + vel * dt; u = min(1, max(0, (k - wrap) / squeeze)); R = .62 + (ball - .62) * (1 - (1 - u) ** 1.6)
        for _ in range(14):
            d = p[b] - p[a]; l = np.linalg.norm(d, axis=1); g = ((l - rest) / np.maximum(l, 1e-6) * np.where(l > rest, .5, .32))[:, None] * d; m = np.zeros((n, 3)); np.add.at(m, a, g); np.add.at(m, b, -g); p += m / count * 1.7
            if nose: p[:, 0] = np.minimum(p[:, 0], W / 2)
            elif u < .55:
                q = (p - mid) / half; r = np.linalg.norm(q, axis=1); i = r < 1; p[i] = mid + half * q[i] / np.maximum(r[i], 1e-6)[:, None]
            if k > wrap:
                q = (p - heart) / squash; r = np.linalg.norm(q, axis=1); i = r > R; p[i] = heart + squash * q[i] * (R / r[i])[:, None]
                d = p[:, None] - p[None]; l = np.linalg.norm(d, axis=2) + np.eye(n); s = np.clip(.024 - l, 0, None) / l; p += (d * s[..., None]).sum(1) * .25
        vel = (p - x) / dt * (.96 if k < wrap else .55); x = p; out.append(x.copy())
    return np.array(out), f, v, heart


def mats():
    if 'judge' in sheets.MATS: return
    sheets._img = next(i for i in bpy.data.images if i.name.startswith('fibre'))
    for k in ('judge', 'judge_back'): sheets.paper(k, '#efe3cb', worn='#fffaf0', wear=.5, fibre=.24, crease=.0035, thin=.12)


def inked(name, picture):
    """The judge paper with words printed on it."""
    m = sheets.MATS['judge'].copy(); m.name = name; N, L = m.node_tree.nodes, m.node_tree.links; sheets.MATS[name] = m
    t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(picture); t.image.colorspace_settings.name = 'Non-Color'; t.extension = 'CLIP'; u = N.new('ShaderNodeUVMap'); u.uv_map = 'words'; L.new(u.outputs[0], t.inputs[0])
    for to in [l.to_socket for l in L if l.to_node.type in ('BSDF_PRINCIPLED', 'BSDF_TRANSLUCENT') and l.to_socket.type == 'RGBA']:
        was = to.links[0].from_socket; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(t.outputs[0], x.inputs[0]); L.new(was, x.inputs[6]); x.inputs[7].default_value = (.030, .018, .020, 1); L.new(x.outputs[2], to)
    return name


DONE = {}
class Sheet:
    def __init__(s, name, picture=None, seed=1, **k):
        mats(); key = (seed, *sorted(k.items())); DONE[key] = DONE.get(key) or crush(seed, **k); s.steps, f, flat, s.heart = DONE[key]; s.flat = flat; s.heart = V(s.heart); s.ob = sheets.sheet(name, [tuple(p) for p in flat], f, inked(name + ' ink', picture) if picture else 'judge'); me = s.ob.data
        if me.polygons[0].normal.z < 0: me.flip_normals()     # the printed side faces the reader
        uv = me.uv_layers.new(name='words'); [uv.data.__getitem__(l.index).uv.__setitem__(slice(None), (flat[l.vertex_index][0] / W + .5, flat[l.vertex_index][1] / H + .5)) for l in me.loops]
        me.materials.append(sheets.MATS['judge_back']); t = s.ob.modifiers.new('two sides', 'SOLIDIFY'); t.thickness = .0026; t.offset = -1; t.material_offset = 1; s.last = len(s.steps) - 1

    def draw(s, place, step=0., curl=0., wave=0., fold=0., bend=0.):
        """step = how far crushed. curl bends the sides towards the reader, bend does the same to top and bottom, wave = a ripple, fold = how far it is a plane (0 to 4)."""
        i = min(int(step), s.last); j = min(i + 1, s.last); p = s.steps[i] * (1 - step + i) + s.steps[j] * (step - i) if step < s.last else s.steps[-1].copy(); k = max(0, 1 - step / 4)
        if step <= 0: p = plane(s.flat, fold) if fold > 0 else s.flat.copy(); k = max(0, 1 - fold)
        p[:, 2] += k * (curl * (p[:, 0] ** 2) + bend * (p[:, 1] ** 2) + wave * np.sin(p[:, 0] * 7 + 1))
        s.ob.data.vertices.foreach_set('co', p.astype(np.float32).ravel()); s.ob.data.update(); s.ob.matrix_world = place
