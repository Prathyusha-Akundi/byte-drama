"""Draws a test clip.  blender -b --factory-startup -P shoot.py -- clip way outdir size samples [pose numbers]     clip: dodge, kick   way: fbx, hand"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import move
clip, way, out, size, samples, *only = sys.argv[sys.argv.index('--') + 1:]; os.makedirs(out, exist_ok=True)
if way == 'hand': import hand; path = getattr(hand, clip)()
else: path = getattr(move, f'{clip}_{way}')()
setup(float(size), int(samples)); her = Lead(); her.swing(her.solve(path(0)), None); only = set(map(int, only)); SUB = 10
FACE = dict(dodge=lambda t: ('startled', {}) if t < .25 else ('sly', {}) if (t % 2.23) > 1.4 else ('firm', {}), kick=lambda t: ('firm', {}))[clip]
for n in range(SECS * STEP):
    t = n / STEP
    for k in range(SUB): u = t - (SUB - 1 - k) / SUB / STEP; D = her.solve(path(max(0, u))); her.swing(D, 1 / SUB / STEP)
    if only and n not in only: continue
    p = path(t); her.put(D, [p.arm[s]['shape'] for s in 'RL']); f, kw = FACE(t); her.face(f, **kw)
    a, b, lens = look(clip, path, t); rig.camera(a, b, lens, 5.6, focus=D['head'].translation * 0 + D['head'] @ V((0, 0, .74)))
    bpy.context.scene.render.filepath = f'{out}/{n:03d}.png'; bpy.ops.render.render(write_still=True)
print('DONE', clip, way)
