"""Step 1: plain grey model."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from puppet import *

for o in list(bpy.data.objects): bpy.data.objects.remove(o)
b, co, idx, J = body(); J = reshape(b, co, idx, J)
print('JOINTS', {k: np.round(v, 3).tolist() for k, v in J.items() if k.startswith('l-') and k[2:] in ('shoulder', 'elbow', 'hand', 'upper-leg', 'knee', 'ankle')})
t0 = time.time()
head = mesh('Head', head_field, (-.14, -.15, 1.13), (.14, .14, 1.66), .0016)
kurta = mesh('Kurta', kurta_field(J), (-.52, -.16, .47), (.52, .18, 1.26), .0024)
trousers = mesh('Trousers', trousers_field(J), (-.2, -.13, .06), (.2, .15, .86), .0028)
shoes = mesh('Shoes', shoe_field(J), (-.24, -.24, -.004), (.24, .13, .09), .002)
print(f'SCULPT {time.time() - t0:.1f}s')
skin, cloth, dark = clay('skin', .42), clay('cloth', .30, .9), clay('bead', .012, .12)
for o in (b, head): o.data.materials.clear(); o.data.materials.append(skin)
for o in (kurta, trousers, shoes): o.data.materials.append(cloth)
ey = eye_y()
for s in (1, -1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=BEAD, segments=64, ring_count=32, location=(s * EYE[0], ey + BEAD * .35, HZ + EYE[2]))
    e = bpy.context.object; e.name = 'Eye.' + ('L' if s > 0 else 'R'); bpy.ops.object.shade_smooth(); e.data.materials.append(dark)
cam, rig = studio()
for n, d in (('front', 0), ('threequarter', 38), ('side', 90)):
    shoot(cam, rig, 'full_' + n, d, .83, 1.86, 800, 1200)
    shoot(cam, rig, 'face_' + n, d, 1.44, .56, 800, 900)
shoot(cam, rig, 'hand', 60, .80, .34, 800, 800, (.40, -.16))
bpy.ops.wm.save_as_mainfile(filepath=OUT + '/puppet_step1.blend')
