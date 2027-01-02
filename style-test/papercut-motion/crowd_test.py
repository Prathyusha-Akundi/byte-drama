import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import previs as P; from previs import *
P.WORDS = sys.argv[-1]; P.setup(); P.her = P.Lead(); P.flatten(P.her.parts); X = []
for i, n in enumerate(('aunty', 'aunty2', 'uncle', 'friend', 'man', 'boy', 'colleague', 'girl')):
    a = P.Lead(f'crowd/{n}'); P.flatten(a.parts); g = (i - 3.5) * .62; p = P.stand(i); p.P.x -= 0; D = a.solve(P.bake(p)); a.swing(D, None); a.put(D, ['rest', 'rest']); a.arm.matrix_world = T((g, 0, 0)); a.face('sly', mouth='talk3')
D = P.her.solve(P.bake(P.stand(0))); P.her.swing(D, None); P.her.put(D); P.her.arm.matrix_world = T((0, 1, 0))
r = bpy.context.scene.render; r.resolution_x, r.resolution_y = 1400, 640; rig.camera((0, -5.2, 1.3), (0, 0, 1.0), 62); bpy.context.scene.camera.data.sensor_fit = 'HORIZONTAL'; bpy.context.scene.camera.data.sensor_width = 36; bpy.context.scene.camera.data.lens = 32
bpy.context.scene.camera.data.dof.use_dof = False; r.filepath = sys.argv[-2]; bpy.ops.render.render(write_still=True)
