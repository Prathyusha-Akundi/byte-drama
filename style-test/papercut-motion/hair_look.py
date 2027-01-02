"""Her hair from behind, old and new, in the real paper look.  blender -b --factory-startup -P hair_look.py -- file out.png angle"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage; from stage import *
f, out, ang = sys.argv[sys.argv.index('--') + 1:]; setup(.42, 48); her = Lead(f); c = Clip('taunt_3'); p = c.at(6); D = her.solve(p); her.swing(D, None); her.put(D); her.face('neutral'); her.arm.matrix_world = M.Rotation(R(float(ang)), 4, 'Z')
rig.camera((0, -2.5, 1.52), (0, 0, 1.40), 84, fstop=8); bpy.context.scene.render.filepath = out; bpy.ops.render.render(write_still=True)
