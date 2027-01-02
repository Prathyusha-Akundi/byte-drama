"""Everyone's face next to the lead's.  blender -b --factory-startup -P faces.py -- OUT.png folder [face] [angle]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import previs as P; from previs import *
out, folder, *rest = sys.argv[sys.argv.index('--') + 1:]; face = rest[0] if rest else 'neutral'; ang = float(rest[1]) if len(rest) > 1 else 0; P.setup(); P.her = P.Lead('lead_standing_v2'); r = bpy.context.scene.render; r.resolution_x = r.resolution_y = 380
for i, n in enumerate(('lead', 'aunty', 'aunty2', 'uncle', 'friend', 'man', 'boy', 'colleague', 'girl')):
    a = P.her if n == 'lead' else P.Lead(f'{folder}/{n}'); P.flatten(a.parts); D = a.solve(P.bake(P.stand(0))); a.swing(D, None); a.put(D, ['rest', 'rest']); a.face(face); a.arm.matrix_world = T((i * 3, 0, 0)); h = V((i * 3, 0, 0)) + D['head'] @ V((0, 0, .735)); rig.camera(h + V((1.15 * sin(R(ang)), -1.15 * cos(R(ang)), .02)), h, 62); bpy.context.scene.camera.data.dof.use_dof = False; r.filepath = f'{out}_{i}.jpg'; bpy.ops.render.render(write_still=True)
