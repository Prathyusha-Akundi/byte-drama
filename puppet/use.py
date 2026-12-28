"""How an episode uses the puppet. Directions are in the scene: she faces -Y, +X is her left, Z is up.

    from use import *
    open_puppet(); look('worried'); turn('head', 'X', 15); reach('L', (.05, -.27, 1.10), fingers=(0, -.3, 1), palm=(-1, 0, 0))
"""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from puppet import *
from mathutils import Matrix, Quaternion
LOOKS = {   # face sliders; anything left out is 0
    'neutral': {}, 'blink': dict(lid_upper=1, lid_lower=1), 'speaking': dict(mouth_open=.8, brow_raise=.2),
    'worried': dict(brow_inner=1, brow_raise=.35, brow_squeeze=.6, brow_outer=-.25, lid_upper=.05, lid_lower=.25, lid_tilt=.5, mouth_smile=-.5, mouth_width=-.5),
    'lonely': dict(brow_inner=.40, brow_raise=-.35, brow_outer=-.5, lid_upper=.56, lid_tilt=.6, mouth_smile=-.22, mouth_width=-.1),
    'steady': dict(brow_inner=-.25, brow_raise=-.2, brow_outer=.1, lid_upper=.30, lid_lower=.35, mouth_smile=.12, mouth_width=.2),
    'smiling': dict(brow_raise=.45, brow_inner=.15, lid_upper=.12, lid_lower=.8, mouth_smile=.85, mouth_width=.6)}
rig = lambda: bpy.data.objects['Rig']
def open_puppet():
    bpy.ops.wm.open_mainfile(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'puppet.blend')); studio_device()
def rest():
    for b in rig().pose.bones: b.matrix_basis = Matrix()
    for k in ('ik_arm.L', 'ik_arm.R', 'ik_leg.L', 'ik_leg.R'): rig()[k] = 0.0
    look('neutral')
def look(name='neutral', **more):
    f = bpy.data.objects['Face']; v = {**LOOKS[name], **more}
    for k in [k for k in f.keys() if k.startswith(('brow_', 'lid_', 'mouth_'))]: f[k] = float(v.get(k, 0))
    f.update_tag(); bpy.context.view_layer.update()
def turn(name, axis, deg):
    """Turn a bone around a scene axis through its own joint."""
    bpy.context.view_layer.update(); b = rig().pose.bones[name]; h = Matrix.Translation(b.matrix.translation)
    b.matrix = h @ Matrix.Rotation(np.radians(deg), 4, axis) @ h.inverted() @ b.matrix; bpy.context.view_layer.update()
def curl(side, amount, thumb=None, fingers=('index', 'middle', 'ring', 'pinky')):
    """0 = open hand, 1 = fist."""
    for f in fingers + ('thumb',):
        a = (amount * .5 if thumb is None else thumb) if f == 'thumb' else amount
        for i, d in ((1, 70), (2, 85), (3, 60)):
            b = rig().pose.bones[f'{f}{i}.{side}']; b.rotation_quaternion = Matrix.Rotation(np.radians(d * a), 3, 'X').to_quaternion()
def reach(side, wrist, fingers, palm, limb='hand'):
    """Put a wrist at a point, with the fingers and the palm facing the given ways."""
    y = Vector(fingers).normalized(); z = Vector(palm); z = (z - z.dot(y) * y).normalized(); m = Matrix((y.cross(z), y, z)).transposed().to_4x4(); m.translation = wrist
    rig()[f'ik_arm.{side}'] = 1.0; rig().update_tag(); rig().pose.bones[f'hand_ik.{side}'].matrix = m; bpy.context.view_layer.update()
def hold(phone, out=.092, down=-.068, back=-.024, slope=.95, bend=.05, lean=-.28, under=.014):
    """Two-handed grip on a phone about 8 cm wide: fingers cross behind it (right under left), thumbs free for the screen.
    The phone's own axes: X = width, Z = up, Y = out of the screen, towards her."""
    bpy.context.view_layer.update(); m = phone.matrix_world.normalized(); a = m.to_3x3()
    for s, k in (('L', 1), ('R', -1)):
        reach(s, m @ Vector(((out - .006 * (k < 0)) * k, back - under * (k < 0), down)), a @ Vector((-k, lean, slope)), a @ Vector((-.25 * k, 1, 0))); curl(s, bend, 0)
def press(side, phone, x, z, lift=.0):
    """Put a thumb on the screen, x across and z up from its middle, in metres. lift raises it off the glass."""
    m = phone.matrix_world.normalized(); goal = m @ Vector((x, phone.dimensions.y / 2 + .0115 + lift, z)); bones = [rig().pose.bones[f'thumb{i}.{side}'] for i in (1, 2, 3)]
    q = [Quaternion() for _ in bones]; joint = [b.bone.parent.matrix_local.inverted() @ b.bone.matrix_local for b in bones]; tip = Vector((0, bones[2].length, 0))
    bpy.context.view_layer.update(); hand = bones[0].parent.matrix.copy()
    def chain():
        out, a = [], hand
        for r, k in zip(joint, q): a = a @ r @ k.to_matrix().to_4x4(); out.append(a)
        return out
    for _ in range(60):                                                # turn each joint a little towards the goal, tip first
        for i in (2, 1, 0):
            c = chain(); back = c[i].inverted(); q[i] = q[i] @ Quaternion().slerp((back @ c[2] @ tip).rotation_difference(back @ goal), .5)
    for b, k in zip(bones, q): b.matrix_basis = k.to_matrix().to_4x4()
    return (chain()[2] @ tip - goal).length                             # how far short it fell
def key(frame):
    """Remember the whole pose and face at this frame."""
    for b in rig().pose.bones:
        b.keyframe_insert('location', frame=frame); b.keyframe_insert('rotation_quaternion', frame=frame)
    for o in (rig(), bpy.data.objects['Face']):
        for k in o.keys():
            if k.startswith(('ik_', 'brow_', 'lid_', 'mouth_')): o.keyframe_insert(f'["{k}"]', frame=frame)
