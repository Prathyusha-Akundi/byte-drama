"""The audience with faces of their own -> crowd2/*.blend.  blender -b --factory-startup -P crowd2.py -- [name ...]
Everyone in engine/papercut shares one face: the lead's. Here each person gets another head shape, eyes, nose, mouth, age and hair. A test: nothing in engine/ or assets/ is changed.
wide, long = head width, length below the nose. eyes = (wider, taller, outer corner up in degrees, apart). nose = (sticks out, wide, tip lower, bridge). mouth = (wide, full). brows = (up, outer end up, long)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crowd; from crowd import *
OWN = dict(
    aunty=dict(wide=1.13, long=.88, jaw=1.24, eyes=(.80, .84, -3, 0), nose=(.002, 1.55, -.001, 0), mouth=(.88, 1.15), brows=(-.002, -.001, .86), brow=1.55, old=1, stud_nose=1, plain_lash=1),
    aunty2=dict(wide=.93, long=1.16, jaw=.96, hair='grey_hair', eyes=(.84, .74, -7, -.001), nose=(.013, 1.15, -.009, .006), mouth=(1.06, .55), brows=(.004, -.004, 1.0), brow=.6, old=2, plain_lash=1, glasses=1),
    uncle=dict(wide=1.10, long=1.06, jaw=1.26, eyes=(.80, .76, -2, .001), nose=(.012, 1.75, -.004, .004), mouth=(1.05, .8), brows=(-.004, .000, 1.10), brow=2.3, old=1, plain_lash=1),
    friend=dict(wide=1.06, long=.84, jaw=1.10, eyes=(.92, .80, 11, .002), nose=(-.007, 1.10, .006, -.003), mouth=(.78, 1.25), brows=(.000, .005, .92), brow=1.25, fringe=1),
    man=dict(wide=.92, long=1.30, jaw=1.10, eyes=(.82, .72, -5, -.002), nose=(.010, 1.20, -.010, .002), mouth=(1.18, .6), brows=(.002, -.003, 1.05), brow=.9, plain_lash=1),
    boy=dict(wide=1.02, long=.90, jaw=1.06, eyes=(.86, .90, 0, 0), nose=(-.003, 1.45, .002, 0), mouth=(1.10, .75), brows=(.003, .000, .95), brow=1.9, plain_lash=1, glasses=1),
    colleague=dict(wide=.97, long=1.10, jaw=1.02, style='ponytail', eyes=(.84, .78, 4, -.002), nose=(.006, 1.50, -.002, .002), mouth=(1.28, .85), brows=(-.003, .003, 1.02), brow=.8, mole=1),
    girl=dict(wide=1.12, long=.92, jaw=1.18, style='topknot', eyes=(.82, .92, -9, .002), nose=(-.006, 1.35, .003, -.003), mouth=(.90, 1.0), brows=(.005, -.005, .80), brow=1.1, freckles=1))
EYES, HAIR_ = ('eye', 'iris', 'pupil', 'glint', 'lid', 'lash'), ('cap', 'crown', 'front', 'swept', 'side', 'bun', 'fringe', 'tie')


class Own(Extra):
    def __init__(s, name, look): super().__init__(name, look); s.shape()
    def face(s):
        flat = s.k.get('flat')
        if s.k.get('plain_lash'): s.k['flat'] = 1          # short lashes, no flick
        super().face(); s.k['flat'] = flat; old = s.k.get('old', 0)
        def lines():                                       # cheek folds beside the nose, and a line under each eye
            for e in (-1, 1):
                a = [(e * .0225, .0300), (e * .0300, .0190), (e * .0365, .0050)]; s.bent('fold', a, [(x + e * .0004, y - .0026 - .0010 * (i == 1)) for i, (x, y) in enumerate(a)], .0016, s.lid, .0008)
                o, rt, up, nn = s.eye_frame(e); w = .0235; q = [(-w * .8, -.0155), (0, -.0195), (w * .9, -.0145)]; cutout('bag', q + [(x, y - .0016) for x, y in q[::-1]], (o, rt, up, nn), .0008, s.lid, .0008)
                if old > 1: a = [(e * .040, .0230), (e * .0455, .0120), (e * .0470, .0010)]; s.bent('fold', a, [(x + e * .0004, y - .0024) for x, y in a], .0030, s.lid, .0008)
        dot = lambda c, r, m, n=6: hull('dot', [HEAD_() @ (V(c) + V((r * cos(2 * pi * i / n), y, r * sin(2 * pi * i / n)))) for i in range(n) for y in (0, -.0016)], m)
        if old: s.on('head', lines)
        if s.k.get('mole'): s.on('head', lambda: dot(s.at(.031, -.083, .0010), .0030, 'black'))
        if s.k.get('stud_nose'): s.on('head', lambda: dot((.0215, -.0905, -.0300), .0036, 'mustard'))
        if s.k.get('freckles'): s.on('head', lambda: [dot(s.at(e * x, z, .0010), .0016, s.lid, 5) for e in (-1, 1) for x, z in ((.026, -.034), (.033, -.041), (.040, -.035), (.036, -.049))])
    def mouth(s, line, up, lo, gap): w, h = s.k['mouth']; super().mouth([(x * w, y * (1 if w > 1 else w)) for x, y in line], up * h, lo * h, gap)
    def eye_frame(s, e):
        a, b, c = V((.0085, -.088, .052)), V((.076, -.054, .050)), V((.0150, -.0870, -.036)); n = (b - a).cross(c - a).normalized(); y = a.y - (n.x * (.0425 - a.x) + n.z * (.003 - a.z)) / n.y
        nn = V((e * n.x, n.y, n.z)); nn = nn if nn.y < 0 else -nn; up = (V((0, 0, 1)) - nn * nn.z).normalized(); rt = up.cross(nn); rt = rt if rt.x * e > 0 else -rt; return HEAD_() @ V((e * .0425, y, .003)), rt, up, nn
    def shape(s):
        bpy.context.view_layer.update(); H = HEAD_(); Hi = H.inverted(); fr = {e: s.eye_frame(e) for e in (-1, 1)}; ew, eh, et, ea = s.k['eyes']; nl, nw, nd, nb = s.k['nose']; bz, bs, bl = s.k['brows']; k = H.to_scale().x
        a, b, c = V((.0085, -.088, .052)), V((.076, -.054, .050)), V((.0150, -.0870, -.036)); n = (b - a).cross(c - a).normalized(); on = lambda x, z: a.y - (n.x * (x - a.x) + n.z * (z - a.z)) / n.y
        for o in [o for o in bpy.data.objects if o.type == 'MESH' and o.parent == s.arm and o.parent_bone in ('head', 'hairR', 'hairL', 'hairB')]:
            m = o.matrix_world.copy(); mi = m.inverted(); base = o.name.split('.')[0]
            for v in o.data.vertices:
                w = m @ v.co; e = 1 if w.x > 0 else -1
                if base in EYES + ('brow', 'rim'):
                    O, rt, up, nn = fr[e]; d = w - O; x, y, z = d.dot(rt), d.dot(up), d.dot(nn)
                    if base in EYES: x, y = x * ew, y * eh; t = R(et); x, y = x * cos(t) - y * sin(t), x * sin(t) + y * cos(t)
                    elif base == 'brow': y += (bz + bs * x / (.025 * k)) * k; x *= bl
                    w = O + rt * (x + ea * k) + up * y + nn * z
                q = Hi @ w
                if base == 'face':
                    for p, to in ((V((0, -.1110, -.0285)), V((0, -.1110 - nl, -.0285 + nd))), (V((0, -.0925, .050)), V((0, -.0925 - nb, .050))), (V((e * .0150, -.0870, -.036)), V((e * .0150 * nw, on(.0150 * nw, -.036), -.036)))):
                        if (q - p).length < .0045: q = q + (to - p); break
                if base not in HAIR_ and o.parent_bone == 'head' and q.z < -.036: q.z = -.036 + (q.z + .036) * s.k['long']
                q.x *= s.k['wide']; v.co = mi @ (H @ q)
            o.data.update()
    def bob(s):
        super().bob()
        if s.k.get('fringe'): s.on('head', lambda: [strip('fringe', [HEAD_() @ V(p) for p in ((x * .55, -.052, .137), (x * .92, -.090 + abs(x) * .42, .104), (x, -.1020 + abs(x) * .50, .046 + .004 * (i % 2)))], [V((x * 6, -1, .9)), V((x * 7, -1, .3)), V((x * 8, -1, 0))], [.018, .027, .024], s.k['hair'], .14, .0024) for i, x in enumerate((-.060, -.040, -.020, 0, .020, .040, .060))])
    def topknot(s):
        """Combed up into a round knot on top."""
        s.ponytail(tail=False)
        s.on('head', lambda: hull('bun', [HEAD_() @ V((.047 * cos(a * pi / 4) * k, .030 + .047 * sin(a * pi / 4) * k, z)) for z, k in ((.140, .7), (.172, 1), (.206, .62)) for a in range(8)], s.k['hair']))
    def ponytail(s, tail=True):
        """Combed straight back into one high tail: the whole face is open."""
        s.cap([(-.03, -.064, .124), (.03, -.064, .124)] + list(HAIRLINE), nape=-.06)
        def combed():
            for i in range(9):
                u = (i - 4) / 4; x = u * .078; q = [(x, -.0655 + abs(x) * .42, .121 - abs(x) * .55), (x * .98, -.010, .149 - abs(u) ** 2 * .045), (x * .66, .075, .139 - abs(u) ** 2 * .030), (x * .18, .122, .098)]
                strip('crown', [HEAD_() @ V(p) for p in q], [V((x * 9, -.9, .7)), V((x * 9, 0, 1)), V((x * 8, .6, 1)), V((x * 3, 1, .5))], [.022, .030, .027, .014], s.k['hair'], .16, .0026)
            if tail: hull('tie', [HEAD_() @ V((.021 * cos(a * pi / 4), y, .092 + .021 * sin(a * pi / 4))) for y in (.118, .140) for a in range(8)], 'mustard_collar')
        s.on('head', combed)
        if tail: s.on('hairB', lambda: [s.lock([(x * .3, .128, .842), (x * .9, .190, .800), (x * 1.2, .195, .690), (x, .165, .560 + .015 * (i % 2))], .046, .010, 3, .4, i * 1.7) for i, x in enumerate((-.030, -.012, .012, .030))])


def HEAD_(): return people.HEAD


if __name__ == '__main__':
    os.makedirs(f'{TEST}/crowd2', exist_ok=True)
    for name in sys.argv[sys.argv.index('--') + 1:] or OWN if '--' in sys.argv else OWN: path = f'{TEST}/crowd2/{name}.blend'; start(path); Own(name, {**WHO[name], **OWN[name]}); save(path)
