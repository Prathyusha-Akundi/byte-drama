"""The standing lead with a full head of hair at the back -> lead_standing_v2.blend.  blender -b --factory-startup -P hair.py
lead_standing.blend and the episodes' own leads stay as they are."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from body import *

class Fuller(Standing):
    def lock(s, path, width, amp, turns, round_, phase=0, flat=0):
        """Like the old curl, but: two in five wind the other way, widths differ, and the tip ends in a folded point instead of a thread. flat = 1 starts it narrow and close to the head."""
        r_ = s.__dict__.setdefault('rnd', random.Random(33)); turn = -1 if r_.random() < .4 else 1; width *= r_.uniform(.82, 1.22)
        pts = [V(p) for p in path]; n = turns * 4 + 1; P, O, W = [], [], []
        for i in range(n):
            u = i / (n - 1); q = u * (len(pts) - 1); k = min(int(q), len(pts) - 2); c = pts[k].lerp(pts[k + 1], q - k); d = (pts[k + 1] - pts[k]).normalized()
            out = V((c.x, c.y - .01, 0)).normalized(); side = d.cross(out).normalized(); a = (i * pi / 2 + phase) * turn; g = amp * min(1, (0 if flat else .35) + u * 1.6) * (1 - .45 * max(0, u - .8) / .2)
            r = side * cos(a) + out * sin(a) * round_; P.append(c + r * g); O.append((out + r * .9 * (min(1, u * 2.4) if flat else 1)).normalized()); W.append(width * (min(1, (.75 if flat else .6) + u * 2) if u < .9 else .36 if i == n - 1 else .8))
        strip('lock', P, O, W, s.k['hair'], .16, .0022)

    def curls(s):
        super().curls(); rnd = random.Random(21); j = lambda k: rnd.uniform(-k, k); z0 = .745
        def under():                                     # a pleated sheet of hair paper close to her back, so nothing shows between the curls
            rows = ((.800, .060, .098), (.720, .080, .110), (.640, .092, .116), (.565, .092, .118), (.505, .078, .116)); n = 13
            vs = [V((hw * (2 * i / (n - 1) - 1), y - abs(2 * i / (n - 1) - 1) ** 2 * .052 + .006 * (i % 2), z - (.022 * (i % 2) + j(.008)) * (k == len(rows) - 1))) for k, (z, hw, y) in enumerate(rows) for i in range(n)]
            sheet('under hair', vs, [f for k in range(len(rows) - 1) for i in range(n - 1) for a, b, c, d in [(k * n + i, k * n + i + 1, k * n + n + i + 1, k * n + n + i)] for f in ([(a, b, c), (a, c, d)] if (i + k) % 2 else [(a, b, d), (b, c, d)])], s.k['hair'], thick=.003)
        s.on('hairB', under)
        def more():                                      # two more rows of curls: one in the gaps of the old row, one shorter on top
            for i in range(12): x = (i - 5.5) * .0245; s.lock([(x * .75, .092 - abs(x) * .3, z0 + .035), (x * 1.08, .138 - abs(x) * .28, .64), (x * 1.28, .164 - abs(x) * .25, .52), (x * 1.34, .150 - abs(x) * .22, .365 + j(.03))], .030 + .005 * rnd.random(), .0185 + .004 * rnd.random(), 5, 1, i * 1.7)
            for i in range(9): x = (i - 4) * .027; s.lock([(x * .7, .096 - abs(x) * .3, z0 + .055), (x * 1.05, .150 - abs(x) * .3, .665), (x * 1.20, .176 - abs(x) * .28, .575), (x * 1.22, .168 - abs(x) * .25, .470 + j(.025))], .030 + .005 * rnd.random(), .0175 + .004 * rnd.random(), 4, 1, i * 2.9)
        s.on('hairB', more)
        def over():                                      # curls that start up on the head at different heights, so the cap has no straight hem
            for i in range(11):
                a = R((i - 5) * 15.5); zl = (.052, .088, .034, .074, .060)[i % 5]; on = lambda z, k: HEAD @ V((sin(a) * .100 * k, .014 + cos(a) * .121 * k, z)); q0, qm, q1 = on(zl, .95), on(zl * .5, 1.035), on(-.01, 1.07); x = q1.x
                s.lock([q0, qm, q1, (x * 1.16, q1.y + .030, .615), (x * 1.26, q1.y + .036, .50 + j(.02)), (x * 1.24, q1.y + .020, .395 + .05 * abs(i - 5) / 5 + j(.025))], .034, .0165, 6, 1, i * 2.3, flat=1)
        s.on('hairB', over)
        for t, e in (('R', -1), ('L', 1)):               # behind the ear down to the shoulder
            s.on('hair' + t, lambda: [s.lock([(e * .098, y * .7 + .006, z0 + .045), (e * (.122 + .004 * (i % 2)), y, .665), (e * (.140 + .006 * (i % 2)), y + .006, .575), (e * (.136 + .006 * (i % 2)), y + .004, .485 - .02 * (i % 2) + j(.015))], .032, .0175, 4, 1, i * 2.6 + e) for i, y in enumerate((-.004, .022, .046, .070))])
        for t, e in (('R', -1), ('L', 1)):               # the corner between side and back
            s.on('hair' + t, lambda: [s.lock([(e * (.094 - .012 * i), .052 + .018 * i, z0 + .04), (e * (.126 - .012 * i), .078 + .02 * i, .66), (e * (.146 - .010 * i), .092 + .02 * i, .55), (e * (.138 - .010 * i), .094 + .02 * i, .39 + j(.02))], .030, .019, 5, 1, i * 2.1 + e) for i in range(3)])

if __name__ == '__main__': path = f'{TEST}/lead_standing_v2.blend'; start(path); Fuller('lead_standing_v2', PEOPLE['char_lead_red']); save(path)
