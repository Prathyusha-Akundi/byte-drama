"""Puts papercut people into a scene and poses them. Used by stills and episodes."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import bpy, math
from math import radians as R, sin, cos, pi
from mathutils import Vector as V, Matrix as M
LIB = os.path.normpath(os.path.dirname(os.path.abspath(__file__)) + '/../../assets/papercut')
DESK = .27                                              # desk height above the seat

# name: brows, lids, mouth, gaze (x: -2 her right .. 2 her left; y: -2 down .. 1 up)
FACES = dict(neutral=('neutral', 'open', 'flat', (0, 0)), worried=('worried', 'open', 'worried', (0, 0)), forced=('worried', 'soft', 'forced', (0, 0)), tired=('hurt', 'tired', 'flat', (0, -1)),
             hurt=('hurt', 'hurt', 'sad', (0, -2)), firm=('firm', 'open', 'calm', (0, 0)), smile=('happy', 'soft', 'smile', (0, 0)), blink=('neutral', 'shut', 'flat', (0, 0)),
             startled=('raised', 'wide', 'worried', (0, 0)), glee=('raised', 'soft', 'grin', (0, 0)), sly=('sly', 'soft', 'smile', (1, 0)), plead=('worried', 'wide', 'worried', (0, 0)),
             embarrassed=('hurt', 'wide', 'forced', (2, -1)), angry=('angry', 'glare', 'shout', (0, 0)))
MOUTH = lambda loud: None if loud < .12 else 'talk1' if loud < .38 else 'talk2' if loud < .7 else 'talk3'


def ik(s, t, a, b, pole):
    """Elbow and wrist for a hand at t. pole = where the elbow points."""
    d = t - s; l = min(d.length, (a + b) * .999); u = d.normalized(); x = (a * a - b * b + l * l) / (2 * l)
    return s + u * x + (pole - u * pole.dot(u)).normalized() * math.sqrt(max(0, a * a - x * x)), s + u * l


def frame(x, y, z, at): return M.Translation(at) @ M((x, y, z)).transposed().to_4x4()


class Actor:
    def __init__(s, name, root=M(), bust=False):
        with bpy.data.libraries.load(f'{LIB}/{name}.blend', link=False) as (a, b): b.objects = a.objects
        s.parts = list(b.objects); s.arm = next(o for o in s.parts if o.type == 'ARMATURE'); s.swaps = {}
        for o in s.parts:
            bpy.context.scene.collection.objects.link(o)
            if 'swap' in o: s.swaps.setdefault(o['swap'].split(':')[0], []).append((o['swap'].split(':')[1], o))
        if bust:                                         # head and shoulders for a call card
            for o in s.parts:
                if o.parent_bone[:4] in ('fore', 'hips', 'thig', 'shin') or o.name.startswith('upper arm'): o.hide_render = True
            for g in ('handR', 'handL'): s.swap(g, None)
        s.bust = bust; s.swap('body', 'bust' if bust else 'full'); s.rest = {b.name: b.matrix_local.copy() for b in s.arm.data.bones}
        s.arm.matrix_world = root; s.pose(); s.face('neutral')

    def swap(s, group, name):
        for n, o in s.swaps[group]: o.hide_render = o.hide_viewport = n != name

    def face(s, name, brow=None, lid=None, mouth=None, gaze=None):
        b, l, m, g = FACES[name]; g = gaze or g
        s.swap('brow', brow or b); s.swap('lid', lid or l); s.swap('mouth', mouth or m); s.swap('gaze', f'{g[0]},{g[1]}')

    def pose(s, lean=3, twist=0, tip=0, yaw=0, pitch=2, roll=0, R_=None, L_=None, shrug=0):
        """Degrees; shrug = shoulders up, in metres. lean = forward, twist = turn of the chest, tip = sideways. R_, L_ = (place, aim, back of hand, elbow, shape)."""
        rot = lambda d, ax: M.Rotation(R(d), 4, ax); about = lambda p, m: M.Translation(p) @ m @ M.Translation(-V(p)); D = {'hips': M()}
        D['chest'] = about((0, 0, .03), rot(twist, 'Z') @ rot(lean, 'X') @ rot(tip, 'Y')); k = V((0, -.012, .622))
        turn = lambda f: rot(yaw * f, 'Z') @ rot(pitch * f, 'X') @ rot(roll * f, 'Y')
        D['neck'] = D['chest'] @ about((0, -.006, .555), turn(.4)); D['head'] = D['chest'] @ about(k, turn(1))
        for h in 'RLB':                                  # the hair hangs: it follows the chest more than the head
            p = s.rest['hair' + h].translation; q = D['head'].to_quaternion().slerp(D['chest'].to_quaternion(), .75)
            D['hair' + h] = M.Translation(D['head'] @ p) @ q.to_matrix().to_4x4() @ M.Translation(-p)
        for t, e, spot in (('R', -1, R_), ('L', 1, L_)):
            S0, E0, W0 = (s.rest[b + t].translation for b in ('up', 'fore', 'hand')); S = D['chest'] @ (S0 + V((0, 0, shrug))); c3 = D['chest'].to_3x3()
            at, aim, back, pole, shape = spot or (S + c3 @ V((e * .035, -.02, -.49)), (0, -.1, -1), (0, -1, 0), (e * .3, 1, 0), 'rest')
            E, W = ik(S, V(at), .265, .235, V(pole)); u, f = (E - S).normalized(), (W - E).normalized(); x = -u.cross(f)
            x = x.normalized() if x.length > .02 else c3 @ V((1, 0, 0)); x = -x if x.x < 0 and abs(x.x) > .2 else x
            fr = lambda d: frame(x, (-d).cross(x).normalized(), -d, V())
            D['up' + t] = M.Translation(S) @ fr(u) @ M.Translation(-S0); D['fore' + t] = M.Translation(E) @ fr(f) @ M.Translation(-E0)
            d = V(aim).normalized(); b = (V(back) - d * d.dot(V(back))).normalized(); D['hand' + t] = frame(-d.cross(b), -b, -d, W) @ M.Translation(-W0)
            if not s.bust: s.swap('hand' + t, shape)
        for b in s.arm.data.bones:                       # a bone's own setting = its place seen from its parent
            up = D.get(b.parent.name, M()) if b.parent else M(); r = s.rest[b.name]
            s.arm.pose.bones[b.name].matrix_basis = r.inverted() @ up.inverted() @ D.get(b.name, up) @ r
        s.D = D; return s

    def at(s, bone, p): return s.arm.matrix_world @ s.D[bone] @ V(p)      # a place on the body, in the room


# hands on the desk, in body coordinates
def typing(k=0):
    a, b = ('type_a', 'type_b')[k % 2], ('type_a', 'type_b')[(k + 1) % 2]
    return dict(R_=((-.085, -.345, DESK + .046), (.16, -1, -.16), (0, -.1, 1), (-.75, .35, -1), a), L_=((.105, -.345, DESK + .046), (-.16, -1, -.16), (0, -.1, 1), (.75, .35, -1), b))


def holding(u=1):
    """Her right hand with the cup: 0 = on the desk, 1 = at her lips. The cup goes at cup_at()."""
    p = V((-.205, -.735, DESK + .040)).lerp(V((-.004, -.232, .628)), u) + V((0, 0, .05 * sin(pi * u))); w = p + V((-.066, .046, 0))
    return p, dict(R_=(w, (.25, -1, .05), (-1, -.25, .1), (-.8, .2, -1), 'hold'))


def cup_at(actor, u, tilt=0): return actor.arm.matrix_world @ M.Translation(holding(u)[0]) @ M.Rotation(R(tilt * u), 4, 'X') @ M.Rotation(R(200), 4, 'Z') @ M.Translation((0, 0, -.040))


def render_setup(res=1., samples=192, size=(1080, 1920)):
    sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = size; r.resolution_percentage = round(100 * res)
    c = sc.cycles; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 3; c.device = 'GPU'
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = d.type == 'METAL'
    r.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25; r.image_settings.file_format = 'PNG'
    sc.world = sc.world or bpy.data.worlds.new('world'); sc.world.use_nodes = True


def area(name, at, to, size, power, colour):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = power; l.color = colour
    o = bpy.data.objects.new(name, l); bpy.context.scene.collection.objects.link(o); o.location = at; o.rotation_euler = (V(to) - V(at)).to_track_quat('-Z', 'Y').to_euler(); return o


def camera(at, to, lens=86, fstop=1.5, focus=None, roll=0):
    sc = bpy.context.scene; o = sc.camera
    if not o: o = bpy.data.objects.new('camera', bpy.data.cameras.new('camera')); sc.collection.objects.link(o); sc.camera = o
    c = o.data; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = lens; o.matrix_world = M.Translation(at) @ (V(to) - V(at)).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ M.Rotation(R(roll), 4, 'Z')
    c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = -(o.matrix_world.inverted() @ V(focus or to)).z; return o


class Thing:
    """A room or prop. M() places it; swap() exchanges marked pieces."""
    def __init__(s, name, at=M(), **swaps):
        with bpy.data.libraries.load(f'{LIB}/{name}.blend', link=False) as (a, b): b.objects = a.objects
        s.parts = list(b.objects); s.root = next(o for o in s.parts if o.type == 'EMPTY'); s.root.matrix_world = at
        for o in s.parts: bpy.context.scene.collection.objects.link(o)
        for g, n in swaps.items(): s.swap(g, n)

    def swap(s, group, name):
        for o in s.parts:
            if o.get('swap', '').startswith(group + ':'): o.hide_render = o.hide_viewport = o['swap'] != f'{group}:{name}'

    def done(s, pct):                                    # the report, as far as she has got
        s.swap('pct', max(20, int(pct // 10 * 10)))
        for o in s.parts:
            if 'at' in o: o.hide_render = not o['at'] <= pct < o.get('until', 999)


BODY = M.Rotation(R(38), 4, 'Z')                         # she sits three-quarters to us
# window colour and watts, wall watts, fill colour and strength, sky
LIGHT = dict(morning=((1, .93, .82), 92, 22, (.72, .80, 1), .60), afternoon=((1, .80, .55), 105, 30, (.95, .86, .80), .52), dusk=((1, .66, .54), 62, 12, (.60, .56, .95), .58))


def light(when):
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
    c, watts, wall, fill, much = LIGHT[when]
    area('window', (-1.9, -1.35, 1.65), (.05, 0, .5), (1.2, 1.6), watts, c); area('on the wall', (-1.7, .55, 1.7), (.3, 1.4, .7), (.7, 1.1), wall, c); area('rim', (1.5, 1.0, 1.5), (0, 0, .7), (.5, .9), 12, (.86, .92, 1))
    if when == 'dusk': area('laptop glow', BODY @ V((.02, -.56, .47)), BODY @ V((0, -.05, .78)), (.28, .18), 1.6, (.70, .84, 1))
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*fill, 1); b.inputs[1].default_value = much


def office(when='morning', who='char_lead'):
    """The whole set with her in it. Returns the pieces by name."""
    on = lambda x, y, turn=0: BODY @ M.Translation((x, y, DESK)) @ M.Rotation(R(turn), 4, 'Z')
    s = dict(room=Thing('room_office', sky=when), desk=Thing('prop_desk', BODY), laptop=Thing('prop_laptop', on(.02, -.50, 2)), cup=Thing('prop_cup_tea', on(-.205, -.735, 200), steam='0'),
             phone=Thing('prop_phone', on(-.02, -.755, 200), call='off', time=''), her=Actor(who, BODY))
    light(when); return s
