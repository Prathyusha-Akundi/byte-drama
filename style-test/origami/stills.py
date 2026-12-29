"""blender -b --factory-startup -P stills.py -- [scale] [samples] [pose ...]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from scene import *
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
res, spp = float(a[0]) if a else 1, int(a[1]) if len(a) > 1 else 192
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(out, exist_ok=True)
for name in a[2:] or POSES:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import paper; paper._img = None; paper.MATS.clear()
    materials(); set_dressing(); light_and_camera(build(POSES[name]), res, spp)
    bpy.context.scene.render.filepath = f'{out}/{name}.png' if res == 1 else f'{out}/draft_{name}.png'
    t = time.time(); bpy.ops.render.render(write_still=True); print(f'RENDERED {name} {time.time() - t:.1f}s', flush=True)
