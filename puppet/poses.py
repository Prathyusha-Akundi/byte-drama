"""Checks the saved puppet in real poses. Run: ./run.sh poses   (PART picks some of them)"""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from use import *
open_puppet(); cam, lights = bpy.data.objects['cam'], bpy.data.objects['lights']; bpy.context.scene.cycles.samples = 64
def rest_(): shoot(cam, lights, 'rest', 0, .80, 1.90, 600, 900)
def phone():
    look('worried'); turn('head', 'X', 16); turn('neck', 'X', 6)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -.262, 1.095)); p = bpy.context.object; p.scale = (.080, .008, .155); p.rotation_euler.x = np.radians(22)
    b = p.modifiers.new('b', 'BEVEL'); b.width = .003; b.segments = 3; m = bpy.data.materials.new('p'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.02, .02, .025, 1); p.data.materials.append(m)
    hold(p); press('L', p, .022, 0); press('R', p, -.022, 0)
    shoot(cam, lights, 'phone', -28, 1.2, 1.05, 700, 900); shoot(cam, lights, 'grip_front', -20, 1.08, .34, 600, 600, (0, -.25))
    body_ = [o for o in bpy.data.collections['Puppet'].objects if o.name not in ('Body', 'ArmFuzz') and not o.name.startswith('Bangle')]
    for o in body_: o.hide_render = True                                 # her own view of the phone
    shoot(cam, lights, 'grip_her', 180, 1.08, .34, 600, 600, (0, -.25))
    for o in body_: o.hide_render = False
    bpy.data.objects.remove(p)
def wave():
    look('smiling'); turn('upper_arm.L', 'Y', -75); turn('forearm.L', 'Y', -75); turn('head', 'Y', 8); turn('upper_arm.R', 'Y', -32)
    shoot(cam, lights, 'wave', 0, .95, 1.75, 700, 900)
def sad():
    look('lonely'); turn('head', 'Z', -35); turn('head', 'X', 10); turn('spine', 'X', 8); turn('upper_arm.L', 'Y', 32); turn('upper_arm.R', 'Y', -32)
    shoot(cam, lights, 'sad', 0, 1.2, 1.15, 700, 900)
def walk():
    look('steady'); turn('thigh.L', 'X', -26); turn('shin.L', 'X', 14); turn('thigh.R', 'X', 20); turn('shin.R', 'X', 24); turn('upper_arm.L', 'Y', 34); turn('upper_arm.R', 'Y', -34); turn('upper_arm.L', 'X', 22); turn('upper_arm.R', 'X', -22)
    shoot(cam, lights, 'walk', -40, .80, 1.90, 600, 900)
def sit():
    look('neutral'); rig().pose.bones['hips'].location.y = -.30
    for s in 'LR': turn('thigh.' + s, 'X', -84); turn('shin.' + s, 'X', 84)
    for s, m in (('L', 1), ('R', -1)): turn('upper_arm.' + s, 'Y', 30 * m); turn('upper_arm.' + s, 'X', -25)
    shoot(cam, lights, 'sit', -40, .62, 1.6, 600, 900)
for n in os.environ.get('PART', 'rest_ phone wave sad walk sit').split(): rest(); globals()[n]()
