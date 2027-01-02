"""The plain Mixamo figure with the same timing and camera, for comparison.  blender -b --factory-startup -P dummy.py -- clip fbxfolder outdir size"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
import move
clip, src, out, size = sys.argv[sys.argv.index('--') + 1:]; os.makedirs(out, exist_ok=True); path = getattr(move, f'{clip}_fbx')()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def load(f):
    was = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f'{src}/{f}'); new = [o for o in bpy.data.objects if o not in was]; root = bpy.data.objects.new(f, None); sc.collection.objects.link(root)
    for o in new:
        if not o.parent: o.parent = root
    root.scale = (K, K, K); return root, new
def show(x, on):
    for o in x[1]: o.hide_render = not on
if clip == 'dodge': a = load('Dodging.fbx'); c = Clip('dodging'); step = c.at(c.n).P - c.at(1).P; step.z = 0
else: idle, a = load('Mma Idle.fbx'), load('Mma Kick.fbx')
bpy.ops.mesh.primitive_plane_add(size=12); r = sc.render; r.engine = 'BLENDER_WORKBENCH'; r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = round(100 * float(size)); d = sc.display; d.shading.light = 'STUDIO'; d.shading.show_shadows = True; d.shading.color_type = 'MATERIAL'
sc.world = bpy.data.worlds.new('w'); sc.world.color = (.25, .27, .25)
for n in range(SECS * STEP):
    t = n / STEP
    if clip == 'dodge': f = t * 30; k = int(f // (c.n - 1)); f = 1 + f % (c.n - 1); a[0].location = step * k
    elif t < .5: f = 1 + t * 30
    else: f = 1 + (t - .5) * 30 if t < .5 + 50 / 30 else 1 + (t - .5 - 50 / 30) * 18
    if clip == 'kick': show(idle, t < .5); show(a, t >= .5)
    sc.frame_set(int(f), subframe=f % 1); p, q, lens = look(clip, path, t); rig.camera(p, q, lens, 16); r.filepath = f'{out}/{n:03d}.png'; bpy.ops.render.render(write_still=True)
print('DONE dummy', clip)
