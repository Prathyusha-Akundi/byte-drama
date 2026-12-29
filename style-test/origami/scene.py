"""The origami woman at her desk. build(pose) folds her afresh for every pose, like stop motion."""
import bpy, math, random
from math import radians as R, sin, cos
from mathutils import Vector as V, Matrix as M
from paper import *

BODY = M.Rotation(R(38), 4, 'Z')       # she sits three-quarters to us; her right shoulder is nearest
DESK = .27
HEAD = 1.14

NEUTRAL = dict(lean=3, slump=0, yaw=-20, pitch=6, roll=0, fold=0, far=0, near='type', off='type',
               brow=(0, 0, 0), lid=.30, droop=0, look=(.10, -.20), mouth='flat')
SMILE = dict(NEUTRAL, lean=1, pitch=-2, roll=4, yaw=-25, off='phone', brow=(.008, .001, .002), lid=.16,
             look=(.0, .0), mouth='smile')
FOLDED = dict(SMILE, lean=7, slump=.6, pitch=5, roll=7, fold=1, far=.35, near='rest', brow=(.0075, -.001, .001),
              lid=.28, droop=.35, look=(.1, -.25))
SAD = dict(FOLDED, lean=11, slump=1, pitch=13, roll=9, far=.6, off='down', brow=(.013, -.006, .001), lid=.42, droop=1,
           look=(.15, -.5), mouth='sad')
POSES = dict(neutral=NEUTRAL, smile=SMILE, folded=FOLDED, sad=SAD)


def materials():
    paper('skin', '#a26f4d', worn='#dcb18d', wear=.6, fibre=.26)
    paper('hair', '#17141a', worn='#8a7d84', wear=.75, fibre=.13)
    paper('top', '#1f4f9e', worn='#a9c3e6', wear=.8, fibre=.15)
    paper('collar', '#2d62b4', worn='#c3d6ef', wear=.8, fibre=.15)
    paper('jeans', '#4e6680', worn='#c2cedb', wear=.95, fibre=.22)
    paper('stitch', '#c98a3c')
    paper('white', '#f1ebdf', wear=.2, fibre=.12, crease=.001)
    paper('iris', '#3a2015', wear=.1, fibre=.2, crease=.001)
    paper('black', '#120f12', wear=.12, fibre=.2, crease=.001)
    paper('lip', '#7d2f2b', worn='#b5655a', wear=.4, fibre=.2, crease=.0012)
    paper('lid', '#8c5a3a', worn='#c4936f', wear=.4, fibre=.2, crease=.0012)
    paper('phone', '#24262c', worn='#8a8d96')
    paper('laptop', '#b9bcc0', worn='#f4f4f2'); paper('screen', '#dfe9ee', fibre=.15); paper('keys', '#6f757d')
    paper('desk', '#a8784c', worn='#e0bd94', fibre=.5); paper('stool', '#8a5f41', worn='#cda67f')
    paper('wall', '#d9c7a8', worn='#f3e8d2', wear=.5, fibre=.3, crease=.012)
    paper('floor', '#a98c6c', wear=.3); paper('leaf', '#5c7a4e', worn='#b9cba4', thin=.25)
    paper('pot', '#b4583a', worn='#e5a284'); paper('cup', '#efe2c8'); paper('note', '#e8b84a')
    paper('crease', '#8fb0dc', worn='#e6eefa', wear=.9)
    paper('chai', '#9a5f35')


def set_dressing():
    n = 15                                             # a pleated paper wall
    vs = [(-2.1 + i * .3, 1.45 + (.07 if i % 2 else 0), z) for i in range(n) for z in (-.6, 2.4)]
    sheet('wall', vs, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'wall')
    sheet('floor', [(-3, -3, -.47), (3, -3, -.47), (3, 3, -.47), (-3, 3, -.47)], [(0, 1, 2, 3)], 'floor')
    box('desktop', (-.27, -.86, DESK - .028), (.95, -.27, DESK), 'desk', BODY)
    for x, y in ((-.22, -.80), (.88, -.80), (.88, -.33)):
        box(f'leg{x}{y}', (x - .02, y - .02, -.47), (x + .02, y + .02, DESK - .028), 'desk', BODY)
    hull('stool', [(x * s, y * s, z) for x in (-.21, .21) for y in (-.19, .19) for z, s in ((-.035, 1), (-.47, .82))], 'stool', BODY)
    # laptop
    L = BODY @ M.Translation((.02, -.50, DESK)) @ M.Rotation(R(2), 4, 'Z')
    box('base', (-.165, -.115, .001), (.165, .115, .014), 'laptop', L)
    sheet('keys', [(-.145, -.075, .0155), (.145, -.075, .0155), (.145, .035, .0155), (-.145, .035, .0155)], [(0, 1, 2, 3)], 'keys', L, .002)
    S = L @ M.Translation((0, -.115, .012)) @ M.Rotation(R(17), 4, 'X')
    box('lidback', (-.165, -.008, 0), (.165, 0, .215), 'laptop', S)
    sheet('screen', [(-.152, .002, .012), (.152, .002, .012), (.152, .002, .203), (-.152, .002, .203)], [(0, 1, 2, 3)], 'screen', S, .002)
    # paper cup of chai, a leaning stack of notes
    C = BODY @ M.Translation((-.215, -.735, DESK))
    ring = lambda r, z: [(r * cos(a * math.pi / 3), r * sin(a * math.pi / 3), z) for a in range(6)]
    hull('cup', ring(.026, 0) + ring(.036, .082), 'cup', C)
    sheet('chai', ring(.031, .0835), [tuple(range(6))], 'chai', C, .001)
    for i, (m, a) in enumerate((('white', 4), ('note', -7), ('white', 10))):
        box(f'note{i}', (-.06, -.08, i * .008), (.06, .08, i * .008 + .006), m, BODY @ M.Translation((.36, -.44, DESK)) @ M.Rotation(R(a), 4, 'Z'))
    # plant far behind, out of focus
    P = M.Translation((-.40, .95, -.36))
    hull('pot', [(r * cos(a), r * sin(a), z) for r, z in ((.13, .55), (.17, .86)) for a in [i * math.pi / 3 for i in range(6)]], 'pot', P)
    rnd = random.Random(3)
    for i in range(13):
        a = i * 2.4; l = rnd.uniform(.38, .62); t = rnd.uniform(.25, .85); d = V((cos(a), sin(a), 0))
        pts = [V((0, 0, .84)) + d * l * t * s ** 1.5 + V((0, 0, l * (s - .35 * t * s * s))) for s in (0, .3, .65, 1)]
        strip(f'leaf{i}', [P @ p for p in pts], [V((0, 0, 1)) - d * .4] * 4, (.02, .10, .11, .004), 'leaf', -.22)
    for i, (x, z, w, h, m) in enumerate(((.50, .80, .30, .38, 'note'),)):
        box(f'frame{i}', (x - w/2, 1.36, z - h/2), (x + w/2, 1.40, z + h/2), 'white')
        box(f'art{i}', (x - w/2 + .035, 1.345, z - h/2 + .035), (x + w/2 - .035, 1.37, z + h/2 - .035), m)


def light_and_camera(focus, res=1.0, samples=192):
    sc = bpy.context.scene
    def area(name, at, to, size, power, colour):
        l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = power; l.color = colour
        o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = at
        o.rotation_euler = (V(to) - V(at)).to_track_quat('-Z', 'Y').to_euler(); return o
    area('window', (-1.9, -1.35, 1.65), (.05, 0, .5), (1.2, 1.6), 92, (1, .93, .82))
    area('back window', (-1.7, .55, 1.7), (.3, 1.4, .7), (.7, 1.1), 22, (1, .90, .76))
    area('rim', (1.5, 1.0, 1.5), (0, 0, .7), (.5, .9), 12, (.86, .92, 1))
    w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.72, .80, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .13
    cam = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', cam); sc.collection.objects.link(o); sc.camera = o
    o.location = (-.05, -2.75, .80); o.rotation_euler = (V((.10, 0, .455)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36; cam.lens = 86
    cam.dof.use_dof = True; cam.dof.aperture_fstop = 1.5
    f = o.matrix_basis.inverted() @ V(focus); cam.dof.focus_distance = -f.z
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 1080, 1920; r.resolution_percentage = int(100 * res)
    c = sc.cycles; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True
    c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 3; c.device = 'GPU'
    p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices()
    for d in p.devices: d.use = d.type == 'METAL'
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25
    r.image_settings.file_format = 'PNG'


def ik(s, t, a, b, pole):
    d = t - s; l = min(d.length, (a + b) * .999); t = s + d.normalized() * l
    x = (a * a - b * b + l * l) / (2 * l); h = math.sqrt(max(0, a * a - x * x)); u = d.normalized()
    return s + u * x + (pole - u * pole.dot(u)).normalized() * h, t


def hand(name, wrist, aim, back, curl=0.4, size=1.0, spread=.10, thumb=1, tap=None):
    """Palm and fingers folded from one sheet. aim = where the fingers point, back = back of the hand."""
    d = aim.normalized(); b = (back - d * d.dot(back)).normalized(); s = d.cross(b); k = size
    at = lambda x, y, z=0: wrist + (s * x + d * y + b * z) * k
    hull(name + 'palm', [at(-.020, 0), at(.020, 0), at(-.032, .066), at(.032, .066), at(0, .03, .015), at(0, .064, .013), at(0, .02, -.010), at(0, .06, -.010)], 'skin')
    for i in range(4):
        x = -.0245 + i * .0163; l = (.052, .064, .068, .058)[i]; a = (i - 1.5) * spread; c1, c2 = curl - (.34 if tap == i else 0), curl * 2.1
        e = V((sin(a), cos(a)))
        p0 = at(x, .062, .002); p1 = p0 + (s * e.x + d * e.y) * l * .52 * k * cos(c1) - b * l * .52 * k * sin(c1)
        p2 = p1 + (s * e.x + d * e.y) * l * .5 * k * cos(c2) - b * l * .5 * k * sin(c2)
        strip(f'{name}f{i}', [p0, p1, p2], [b] * 3, [.0165 * k, .0152 * k, .008 * k], 'skin', .30, .005)
    q = [at(thumb * .020, .012, -.002), at(thumb * .042, .042, -.012), at(thumb * .040, .070, -.020)]
    strip(name + 'th', q, [b] * 3, [.021 * k, .017 * k, .008 * k], 'skin', .30, .005)


def arm(name, S, T, pole, sgn):
    E, W = ik(S, T, .265, .235, pole); side = V((0, 0, 1)) if abs((E - S).normalized().z) < .8 else BODY.to_3x3() @ V((0, -1, 0))
    tube(name + 'up', S.lerp(E, .4), S.lerp(E, .96), .036, .030, 'skin', side)
    tube(name + 'sleeve', S + (S - E).normalized() * .012, S.lerp(E, .66), .046, .055, 'top', side, (.3, .056), .9)
    tube(name + 'fore', E - (W - E).normalized() * .012, W, .036, .020, 'skin', side, (.25, .037))
    return E, W


def body(p):
    sl = p['slump']; T = BODY @ M.Rotation(R(p['lean']), 4, 'X')
    H = T @ M.Translation((0, -.012 - .012 * sl, .622 - .035 * sl)) @ M.Rotation(R(p['yaw']), 4, 'Z') @ M.Rotation(R(p['pitch']), 4, 'X') \
        @ M.Rotation(R(p['roll']), 4, 'Y') @ M.Translation((0, -.022, .118)) @ M.Scale(HEAD, 4)
    q = lambda z: z - sl * .035 * max(0, min(1, (z - .05) / .3))         # the waist closes like a pleat
    base = dict(NS=(.066, -.030, .588), B=(.080, -.142, .375), W=(.066, -.092 + .02 * sl, .215), Hm=(.092, -.128, .045), S=(.188, .004, .553),
                P=(.142, -.022, .395), Ws=(.118, 0, .215), Hs=(.172, .0, .045), NB=(.052, .045, .602), BB=(.085, .092, .42), Bw=(.06, .066, .21), Bh=(.09, .118, .045))
    mid = dict(Vn=(0, -.108, .478), Cb=(0, -.126, .36), Cw=(0, -.108 + .02 * sl, .212), Ch=(0, -.134, .045), Kt=(0, .056, .597), K1=(0, .080, .42), K2=(0, .056, .21), K3=(0, .108, .045))
    vs = {k: V((x, y, q(z))) for k, (x, y, z) in mid.items()}; tip = {}
    for sgn, f in ((-1, p['fold']), (1, p['far'])):
        pts = {k: V((sgn * x, y, q(z))) for k, (x, y, z) in base.items()}
        a, b = pts['NS'], pts['P']                                         # the crease runs neck to armpit
        turn = M.Translation(a) @ M.Rotation(R(112 * f) * sgn * -1, 4, (b - a).normalized()) @ M.Translation(-a)
        new = turn @ pts['S']; alt = M.Translation(a) @ M.Rotation(R(112 * f) * sgn, 4, (b - a).normalized()) @ M.Translation(-a) @ pts['S']
        pts['S'] = min(new, alt, key=lambda v: v.y)                        # whichever way is forward
        tip[sgn] = pts['S']
        vs.update({k + ('r' if sgn < 0 else 'l'): v for k, v in pts.items()})
    half = 'Vn NS B|Vn B Cb|NS S P|NS P B|Cb B W|Cb W Cw|B P Ws|B Ws W|Cw W Hm|Cw Hm Ch|W Ws Hs|W Hs Hm|' \
           'Kt K1 NB|K1 BB NB|NB BB P|NB P S|K1 K2 Bw|K1 Bw BB|BB Bw Ws|BB Ws P|K2 K3 Bh|K2 Bh Bw|Bw Bh Hs|Bw Hs Ws|NS NB S'
    names = list(vs); fs = [[names.index(n if n in vs else n + s) for n in t.split()] for t in half.split('|') for s in 'rl']
    sheet('torso', list(vs.values()), fs, 'top', T, .004, -1)
    ns, vn = vs['NSl'], vs['Vn']; mir = lambda v: V((-v.x, v.y, v.z)); up = V((0, .012, 0))
    sheet('chest', [ns + up, mir(ns) + up, vn + up * 1.5, V((.03, .03, ns.z + .01)), V((-.03, .03, ns.z + .01))], [(0, 2, 1), (0, 1, 4, 3)], 'skin', T)
    for sgn, s in ((-1, 'r'), (1, 'l')):                                   # a turned-back collar
        n = vs['NS' + s]; b = vs['NB' + s]; f = V((0, -.007, .002)); o = V((sgn * .034, -.004, -.026))
        sheet('collar' + s, [b + f * .2 + V((0, 0, .012)), n + f + V((0, 0, .010)), vn + f, vn + f + V((sgn * .022, -.004, .012)), n + f + o, b + o + V((0, .01, 0))],
              [(0, 1, 5), (1, 4, 5), (1, 2, 3), (1, 3, 4)], 'collar', T, .003)
    cr = p.get('crease', 1 if p['fold'] > .02 else 0)
    if cr > .02:                                                    # the crease itself, rubbed pale
        a, b = vs['NSr'], vs['Pr']; o = V((-.3, -1, .2)).normalized()
        strip('crease', [T @ (a.lerp(b, t) + o * .0012) for t in (.05, .05 + .25 * cr, .05 + .55 * cr, .05 + .92 * cr)], [T.to_3x3() @ o] * 4, [.002, .006, .0045, .002], 'crease', .12, .0006)
    neck = [T @ V((x * 1.1, y - .006, ns.z - .035)) for x, y in ((-.045, 0), (.045, 0), (-.026, -.036), (.026, -.036), (-.025, .045), (.025, .045))]
    neck += [H @ V(v) for v in ((-.038, .015, -.075), (.038, .015, -.075), (-.020, -.030, -.088), (.020, -.030, -.088), (-.02, .06, -.06), (.02, .06, -.06))]
    hull('neck', neck, 'skin')
    # jeans
    J = BODY
    hull('hips', [(-.165, .0, .02), (.165, .0, .02), (-.10, -.12, .07), (.10, -.12, .07), (-.10, .115, .06), (.10, .115, .06), (-.15, -.05, -.03), (.15, -.05, -.03),
                  (-.12, .10, -.03), (.12, .10, -.03), (0, -.13, .06), (-.13, 0, .10), (.13, 0, .10)], 'jeans', J)
    for sgn in (-1, 1):
        a = J @ V((sgn * .088, -.02, .045)); k = J @ V((sgn * .105, -.455, .058)); f = J @ V((sgn * .105, -.40, -.45))
        tube(f'thigh{sgn}', a, k, .098, .064, 'jeans', J.to_3x3() @ V((0, 0, 1)), (.45, .086), .95)
        tube(f'shin{sgn}', k, f, .061, .050, 'jeans', J.to_3x3() @ V((0, -1, 0)), (.3, .066), .9)
        o = J.to_3x3() @ V((sgn, 0, .0))
        for i in range(17):                                                # side seam, one stitch at a time
            t = .16 + i * .048; c = a.lerp(k, t); r = (.098 + (.086 - .098) * t / .45 if t < .45 else .086 + (.064 - .086) * (t - .45) / .55) * .95
            d = (k - a).normalized() * .0065; c = c + o * (r + .0005)
            strip(f'st{sgn}{i}', [c - d, c + d], [o, o], [.0036, .0036], 'stitch', .1, .0015)
    # arms
    L = lambda x, y, z: BODY @ V((x, y, z)); D = lambda x, y, z: BODY.to_3x3() @ V((x, y, z))
    Sr, Sl = (T @ (tip[s] + V((-s * .022, 0, -.022))) for s in (-1, 1))
    h3 = H.to_3x3().normalized()
    near = dict(type=(L(-.085, -.345, DESK + .050), D(-.75, .35, -1), D(.16, -1, -.16), D(0, -.1, 1), .30, 1),
                rest=(L(-.075, -.300, DESK + .040), D(-1, .4, -.9), D(.45, -1, -.22), D(0, -.1, 1), .26, 1))
    c = H @ V((.108, -.036, -.030)); ax = (h3 @ V((-.10, -.42, -1))).normalized(); out = h3 @ V((1, .12, -.05))
    off = dict(type=(L(.105, -.345, DESK + .050), D(.75, .35, -1), D(-.16, -1, -.16), D(0, -.1, 1), .30, 1),
               down=(L(.150, -.285, DESK + .038), D(.8, .3, -1), D(.10, -1, -.20), D(0, -.1, 1), .30, 1),
               phone=(c + ax * .083 + out * .030, D(.5, -.55, -1), -ax + h3 @ V((0, -.10, 0)), out + h3 @ V((0, .25, 0)), .30, .95))
    def blend(table, key):
        """key = a named place, or (from, to, how far)."""
        if isinstance(key, str): return table[key]
        a, b, t = key; arc = V((0, 0, .02 * sin(math.pi * t)))
        return [x.normalized().lerp(y.normalized(), t) if k in (1, 2, 3) else x.lerp(y, t) + arc if k == 0 else x + (y - x) * t
                for k, (x, y) in enumerate(zip(table[a], table[b]))]
    # the phone lies by her hand until the hand carries it
    k = p['off']; k = {'type': 0, 'down': 0, 'phone': 1}[k] if isinstance(k, str) else k[2] if k[1] == 'phone' else 1 - k[2] if k[0] == 'phone' else 0
    Fd = BODY @ M.Translation((.13, -.36, DESK + .008)) @ M.Rotation(R(-24), 4, 'Z') @ M.Translation((.05, .02, 0))
    Fe = M.Translation(c) @ M((ax.cross(out).normalized(), out.normalized(), -ax)).transposed().to_4x4()
    Fd = Fd @ M.Rotation(R(90), 4, 'X')                                    # same slab, lying down, back up
    buzz = V((p.get('buzz', 0) * .003, 0, .001 * abs(p.get('buzz', 0))))
    F = M.Translation(Fd.translation.lerp(Fe.translation, k) + V((0, 0, .02 * sin(math.pi * k))) + buzz) @ Fd.to_quaternion().slerp(Fe.to_quaternion(), k).to_matrix().to_4x4()
    box('phone', (-.034, -.005, -.072), (.034, .005, .072), 'phone', F)
    if 0 < k < 1:                                                          # once she has it, the grip travels with the phone
        g = F.to_3x3() @ Fe.to_3x3().inverted(); P = off['phone']; hold = [F.translation + g @ (P[0] - c), P[1], g @ P[2], g @ P[3], P[4], P[5]]
        off['carry'] = hold; p = dict(p, off=('down', 'carry', min(1, k / .12)))
    for name, S, table, key, th in (('r', Sr, near, p['near'], 1), ('l', Sl, off, p['off'], -1)):
        at, pole, aim, back, curl, size = blend(table, key)
        _, W = arm(name, S, at, pole, th); hand(name, W, aim, back, curl, size, thumb=th, tap=p.get('tap', {}).get(name))
    return T, H


def head(H, T, p):
    # --- face: a mask of flat planes. The eye planes and the mouth plane are truly flat so cut pieces can lie on them.
    a, b, c = V((.0085, -.088, .052)), V((.076, -.054, .050)), V((.0150, -.0870, -.036))
    n = (b - a).cross(c - a).normalized(); on = lambda x, z: V((x, a.y - (n.x * (x - a.x) + n.z * (z - a.z)) / n.y, z))
    s = dict(NI=a, T=b, NS=c, K=on(.073, -.026), Bh=V((.052, -.058, .100)), MS=V((.043, -.0740, -.062)), J=V((.057, -.040, -.074)), Ch=V((.0190, -.0850, -.108)),
             Tb=V((.074, .008, .050)), Kb=V((.078, .010, -.03)), Jb=V((.052, .015, -.070)))
    m = dict(F0=V((0, -.072, .108)), F1=V((0, -.0925, .050)), N2=V((0, -.1110, -.0285)), Cu=V((0, -.050, -.102)))
    names = list(m) + [k + e for k in s for e in 'rl']; pts = list(m.values()) + [V((e * v.x, v.y, v.z)) for v in s.values() for e in (-1, 1)]
    half = 'F0 Bh NI|F0 NI F1|Bh T NI|F1 NI N2|NI NS N2|NI T K NS|NS K MS|K J MS|J Ch MS|T Tb Kb K|K Kb Jb J|Bh Tb T|J Cu Ch|J Jb Cu'
    fs = [[names.index(x if x in m else x + e) for x in t.split()] for t in half.split('|') for e in 'rl']
    ix = names.index; fs += [[ix('NSr'), ix('NSl'), ix('N2')], [ix('NSr'), ix('Chr'), ix('Chl'), ix('NSl')], [ix('NSr'), ix('MSr'), ix('Chr')], [ix('NSl'), ix('MSl'), ix('Chl')], [ix('Chr'), ix('Chl'), ix('Cu')]]
    sheet('face', pts, fs, 'skin', H)
    h3 = H.to_3x3(); k = HEAD
    # --- cut-paper features, swapped per pose
    inner, outer, tilt = p['brow']; dr = p['droop']
    for e in (-1, 1):
        nn = V((e * n.x, n.y, n.z)); nn = nn if nn.y < 0 else -nn
        up = (V((0, 0, 1)) - nn * nn.z).normalized(); rt = up.cross(nn) * e; rt = rt if rt.x * e > 0 else -rt
        o = on(.0425, .003); fr = (H @ V((e * o.x, o.y, o.z)), h3 @ rt, h3 @ up, (h3 @ nn).normalized())
        w = .0225; top = .0118
        almond = [(-w, -.003), (-w * .55, top * .72), (0, top), (w * .55, top * .82), (w, .0025 - .004 * dr), (w * .55, -.0078), (0, -.0098), (-w * .6, -.0078)]
        cutout(f'white{e}', almond, fr, .0004, 'white', .0014)
        lx, ly = p['look']; cx, cy = lx * .010 * e + (.001 if e > 0 else -.001), .001 + ly * .008
        disc = lambda r, x, y, n=10: [(x + r * cos(i * 6.2832 / n + .3), y + r * sin(i * 6.2832 / n + .3)) for i in range(n)]
        cutout(f'iris{e}', clip(disc(.0099, cx, cy), almond), fr, .0019, 'iris', .0008)
        cutout(f'pupil{e}', clip(disc(.0052, cx, cy), almond), fr, .0028, 'black', .0007)
        cutout(f'glint{e}', clip(disc(.0021, cx - .0035 * e * 1, cy + .0040, 5), almond), fr, .0036, 'white', .0005)
        # upper lid: skin paper that comes down over the eye, with a black lash strip on its edge
        cut = top - p['lid'] * .0205
        ein, eout = cut + .0035 * dr, cut - .0070 * dr
        ein, eout = min(ein, top), min(eout, top)
        low = [(-w * 1.06, min(-.0015, ein)), (-w * .5, ein * .92), (0, (ein + eout) / 2 + .0012), (w * .55, eout * .94), (w * 1.10, min(.002, eout) - .0045 * dr)]
        cutout(f'lid{e}', low + [(w * .98, .0085 - .003 * dr), (w * .5, .0150), (0, .0168), (-w * .6, .0125)], fr, .0036, 'lid', .0015)
        lash = low + [(w * 1.30, low[4][1] + .0020 - .0045 * dr)] + [(x, y + t) for (x, y), t in list(zip(low, (.0012, .0028, .0036, .0040, .0044)))[::-1]]
        cutout(f'lash{e}', lash, fr, .0051, 'black', .0012)
        bz = .0265
        bi, bo = (-.021, bz - .001 + inner), (.026, bz - .0035 + outer); mx, my = .006, bz + .0045 + tilt + (inner + outer) * .35
        cutout(f'brow{e}', [(bi[0], bi[1] - .0035), (mx, my - .0036), bo, (mx + .001, my + .0026), (bi[0] + .001, bi[1] + .0040)], fr, .0008, 'black', .0024)
    # --- mouth
    def skin_at(x, z, lift):                                               # the middle is flat, the sides fold back into the cheeks
        return V((x, -.0870 + (-.036 - z) * (.0020 / .072) + max(0, abs(x) - .0165) * .47 - lift, z))
    def lips(line, upper, lower):
        """line = where the lips meet; upper and lower = how full each lip is, from corner to corner."""
        def piece(name, a, b, lift, mat, thick):
            n = len(a); pts = [skin_at(x, y - .069, lift) for x, y in a + b]
            sheet(name, pts, [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)], mat, H, thick)
        off = lambda t, sign: [(x, y + sign * max(d, .0004)) for (x, y), d in zip(line, t)]
        piece('lower', line, off(lower, -1), .0022, 'lip', .0020)
        piece('upper', off(upper, 1), line, .0030, 'lip', .0024)
        piece('line', line, off([.0014] * len(line), -1), .0047, 'black', .0006)
    def parted(line, upper, lower, gap):
        """Speaking: a dark opening and one plain white shape for the upper teeth."""
        def piece(name, a, b, lift, mat, thick):
            n = len(a); sheet(name, [skin_at(x, y - .069, lift) for x, y in a + b], [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)], mat, H, thick)
        dn = lambda ds, base: [(x, y - max(d, .0003)) for (x, y), d in zip(base, ds)]
        top = [(x, y + .0012 * w) for (x, y), w in zip(line, (0, 1, 1, 1, 0))]; low = dn([gap * .0135 * w for w in (0, .82, 1, .82, 0)], line)
        piece('dark', top, low, .0010, 'black', .0008)
        piece('teeth', top, dn([min(.0046, gap * .0085) * w for w in (0, .9, 1, .9, 0)], top), .0020, 'white', .0008)
        piece('lower', low, dn(lower, low), .0026, 'lip', .0020); piece('upper', [(x, y + max(u, .0004)) for (x, y), u in zip(top, upper)], top, .0032, 'lip', .0024)
    cuts = dict(
        flat=([(-.0245, 0), (-.011, .0010), (0, -.0004), (.011, .0010), (.0245, 0)], (0, .0056, .0046, .0056, 0), (0, .0064, .0084, .0064, 0)),
        smile=([(-.0330, .0110), (-.017, .0008), (0, -.0022), (.017, .0008), (.0330, .0110)], (0, .0050, .0042, .0050, 0), (0, .0058, .0076, .0058, 0)),
        round=([(-.0190, .0010), (-.010, .0022), (0, .0012), (.010, .0022), (.0190, .0010)], (0, .0056, .0048, .0056, 0), (0, .0062, .0082, .0062, 0)),
        sad=([(-.0265, -.0110), (-.013, -.0004), (0, .0026), (.013, -.0004), (.0265, -.0110)], (0, .0048, .0044, .0048, 0), (0, .0066, .0092, .0066, 0)))
    m = p['mouth']; a, b, t = (m, m, 0) if isinstance(m, str) else m; (la, ua, da), (lb, ub, db) = cuts[a], cuts[b]; mixd = lambda x, y: x + (y - x) * t
    line = [(mixd(x, u), mixd(y, v)) for (x, y), (u, v) in zip(la, lb)]; upper, lower = [mixd(x, y) for x, y in zip(ua, ub)], [mixd(x, y) for x, y in zip(da, db)]
    if p.get('open', 0) > .02: parted(line, upper, lower, p['open'])
    else: lips(line, upper, lower)
    for e in (-1,):                                                        # the ear on our side, with a small blue stud
        E = [V((e * .0815, -.008, .012)), V((e * .100, .016, .016)), V((e * .097, .018, -.008)), V((e * .083, -.002, -.034)), V((e * .087, .004, -.006))]
        sheet('ear', E, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'skin', H, .003)
        hull('stud', [V((e * .088, -.004, -.032)) + V(d) * .0075 for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))], 'collar', H)
    hair(H, T)


def clip(poly, by):
    """Trim one cut piece to the outline of another."""
    area = sum(by[i - 1][0] * by[i][1] - by[i][0] * by[i - 1][1] for i in range(len(by))); by = by if area > 0 else by[::-1]
    for i in range(len(by)):
        a, b = by[i - 1], by[i]; side = lambda q: (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]); out = []
        for j in range(len(poly)):
            c, d = poly[j - 1], poly[j]; sc, sd = side(c), side(d)
            if (sc >= 0) != (sd >= 0): t = sc / (sc - sd); out.append((c[0] + (d[0] - c[0]) * t, c[1] + (d[1] - c[1]) * t))
            if sd >= 0: out.append(d)
        poly = out
    return poly


def hair(H, T):
    cap = [(0, -.064, .116), (-.05, -.050, .110), (.05, -.050, .110)] + [(e * x, y, z) for e in (-1, 1) for x, y, z in
          ((.083, -.030, .062), (.087, .018, .03), (.078, .045, -.05), (.05, .098, -.09), (.062, .098, .07), (.046, .02, .134))]
    hull('cap', cap + [(0, .124, .0), (0, .122, .06), (0, .02, .143), (0, .09, .118)], 'hair', H)
    rnd = random.Random(11); h3, t3 = H.to_3x3(), T.to_3x3()
    def lock(name, up, down, w):
        """up = points on the head, down = points hanging over the body, each (place, facing)."""
        pts = [H @ V(p) for p, _ in up] + [T @ V(p) for p, _ in down]; outs = [h3 @ V(o) for _, o in up] + [t3 @ V(o) for _, o in down]
        strip(name, pts, outs, w, 'hair', .20, .0024)
    for e in (-1, 1):
        n = 9
        for i in range(n):                                                 # the long loose hair, side to back
            f = R((18 if e < 0 else 2) + i * (88 - 10) / (n - 1)); j = lambda s=.006: rnd.uniform(-s, s)
            cx, cy = cos(f) * e, sin(f); o = (cx, cy, .15); lift = .004 * (i % 2)
            up = [((e * .003, -.045 + .135 * i / (n - 1), .139 - .018 * (i / (n - 1)) ** 2 + lift), (e * .2, .1, 1)),
                  ((cx * .062, .012 + cy * .078, .122 + lift), (cx * .6, cy * .6, 1)),
                  ((cx * (.094 + lift), .012 + cy * (.112 + lift), .045), o),
                  ((cx * (.093 + lift) + j(), .014 + cy * (.118 + lift), -.045), o)]
            x = e * (.030 + .105 * cos(f)); b = .105 + .030 * sin(f) + lift; tip = .27 + .06 * rnd.random() + .05 * (1 - i / n)
            down = [((x + j(), b, .565), (cx * .5, 1, 0)), ((x * 1.12 + j(.010), b + .018, .455), (cx * .5, 1, 0)), ((x * 1.05 + j(.014), b + .004, tip), (cx * .5, 1, 0))]
            lock(f'lock{e}{i}', up, down, [.020, .036, .044, .044, .042, .038, .006])
        # a curtain that frames the face
        lock(f'curtain{e}', [((e * .001, -.074, .122), (0, -.7, .7)), ((e * .040, -.074, .104), (e * .3, -.8, .5)), ((e * .078, -.050, .048), (e * .75, -.6, .1)),
                             ((e * .090, -.014, .002), (e, -.3, 0))] + ([((e * .092, .020, -.05), (e, .1, 0))] if e < 0 else [((e * .092, -.012, -.055), (e, -.3, 0))]),
             [((e * .10, .085, .555), (e * .5, 1, 0)), ((e * .115, .110, .44), (e * .4, 1, 0)), ((e * .10, .100, .33), (e * .4, 1, 0))] if e < 0 else
             [((.098, -.085, .565), (.5, -1, .3)), ((.108, -.148, .45), (.3, -1, .1)), ((.095, -.158, .345), (.3, -1, 0)), ((.103, -.140, .265), (.3, -1, 0))],
             [.014, .034, .042, .036, .036, .040, .036, .006] if e < 0 else [.014, .034, .042, .038, .040, .046, .044, .038, .006])
    lock('front2', [((.004, -.040, .136), (.2, -.2, 1)), ((.058, -.045, .112), (.6, -.4, .7)), ((.094, -.022, .045), (1, -.2, .1)), ((.103, -.002, -.05), (1, -.1, 0))],
         [((.130, -.055, .575), (.6, -.8, .4)), ((.140, -.120, .47), (.5, -1, .1)), ((.128, -.140, .37), (.5, -1, 0)), ((.135, -.125, .30), (.5, -1, 0))],
         [.016, .036, .044, .044, .044, .042, .036, .006])
    lock('baby', [((-.003, -.078, .121), (0, -.8, .5)), ((-.034, -.084, .092), (-.3, -1, .3)), ((-.060, -.071, .066), (-.6, -.8, 0))], [], [.008, .013, .004])


def build(p):
    T, H = body(p); head(H, T, p)
    return H @ V((-.03, -.085, .0))
