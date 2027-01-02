"""How closely does the paper figure follow Mixamo?  blender -b --factory-startup -P check.py   No pictures, only angles and distances."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from move import *
import statistics as st
bpy.ops.wm.read_factory_settings(use_empty=True); her = Lead(); r = lambda b: her.rest[b].translation
for name in ('dodging', 'mma_kick'):
    c = Clip(name); err, slide, srcslide, under = {}, [], [], []; was = None
    for f in range(1, c.n + 1):
        p = c.at(f); D = her.solve(p); F = c.f[f - 1]; s = lambda k: V(F[k][:3]); at = lambda b: D[b] @ r(b); now = {}
        for t, n in LONG.items():
            for part, a, b, x, y in (('upper arm', n + 'Arm', n + 'ForeArm', 'up' + t, 'fore' + t), ('forearm', n + 'ForeArm', n + 'Hand', 'fore' + t, 'hand' + t), ('thigh', n + 'UpLeg', n + 'Leg', 'thigh' + t, 'shin' + t), ('shin', n + 'Leg', n + 'Foot', 'shin' + t, 'foot' + t)):
                err.setdefault(part, []).append(math.degrees((s(b) - s(a)).angle(at(y) - at(x))))
            now[t] = (at('foot' + t), s(n + 'Foot')); err.setdefault('ankle, cm from target', []).append((at('foot' + t) - V(p.leg[t]['at'])).length * 100)
            if was and (s(n + 'Foot') - was[t][1]).length < .004 and s(n + 'Foot').z < .13: slide.append((now[t][0] - was[t][0]).length * 1000)
        err.setdefault('spine', []).append(math.degrees((s('Neck') - s('Hips')).angle(at('neck') - at('hips')))); was = now
    print('CHECK', name, {k: f'avg {st.mean(v):.1f} max {max(v):.1f}' for k, v in err.items()}, f'| planted foot moves avg {st.mean(slide):.1f} mm, max {max(slide):.1f} mm a frame' if slide else '')
