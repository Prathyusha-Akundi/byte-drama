"""The Hand, low-poly previs: the whole fight in flat colours, to settle the camera and the timing.
blender -b --factory-startup -P previs.py -- outdir words_dir [all | shot number ... | seconds ...]     poses 12 a second, every picture during the fast moments"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from move import *
import rig, materials, judge
from judge import Sheet, W, H, plane, crush
from math import exp
sheets = materials.sheets; FPS = 24; SC = None
ease = lambda a, b, t: min(1, max(0, (t - a) / (b - a)))
ss = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(ease(a, b, t))
out = lambda a, b, t: 1 - (1 - ease(a, b, t)) ** 3
inn = lambda a, b, t: ease(a, b, t) ** 2.4
mix = lambda a, b, u: a + (b - a) * u
HOW = dict(io=lambda x: x * x * (3 - 2 * x), inn=lambda x: x ** 2.4, out=lambda x: 1 - (1 - x) ** 3, lin=lambda x: x, cut=lambda x: 0 if x < 1 else 1)


# ---------- flat colours
def simple(name, colour):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); c = sheets.lin(colour) if isinstance(colour, str) else colour; m.diffuse_color = c; m.roughness = .9; return m

def colour_of(name):
    n = name.split('.')[0]; P, K = materials.PAPERS, materials.SKINS
    return P[n][0] if n in P else K[n[5:]][0] if n[:5] == 'skin_' else K[n[4:]][2] if n[:4] == 'lid_' else '#cccccc'

def flatten(obs):
    for o in obs:
        if o.type == 'MESH':
            for s in o.material_slots:
                if s.material and not s.material.name.startswith('flat '): s.material = simple('flat ' + s.material.name.split('.')[0], colour_of(s.material.name))

def setup():
    global SC
    bpy.ops.wm.read_factory_settings(use_empty=True); SC = bpy.context.scene; r = SC.render; r.engine = 'BLENDER_WORKBENCH'; r.resolution_x, r.resolution_y = 720, 1280; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 92
    d = SC.display; d.render_aa = '8'; h = d.shading; h.light = 'STUDIO'; h.color_type = 'TEXTURE'; h.show_shadows = True; h.shadow_intensity = .38; h.show_cavity = True; h.cavity_type = 'BOTH'; h.cavity_ridge_factor = .5; h.cavity_valley_factor = .35; d.light_direction = (-.45, .55, .70)
    SC.view_settings.view_transform = 'Standard'; SC.view_settings.exposure = 1.05
    for n, c in (('floor', '#cfc3aa'), ('wall', '#b9cbb2')): sheets.MATS[n] = simple('flat ' + n, c)
    n = 28; ring = [(8.2 * cos(2 * pi * i / n), 8.2 * sin(2 * pi * i / n)) for i in range(n)]; sheets.sheet('floor', [(x, y, 0) for x, y in ring], [tuple(range(n))], 'floor'); o = sheets.sheet('wall', [(x, y, z) for z in (0, 20) for x, y in ring], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'wall'); o.display.show_shadows = False


# ---------- her
HAND = dict(cup=((-.11, -.31, .40), (.35, -1, .1), (-1, -.3, .1), (-.8, .2, -1), 'hold'), sip=((-.125, -.175, .590), (.8, -.35, .5), (-1, -.5, .1), (-1, 0, -.6), 'hold'),
    side=((-.215, -.33, .67), (-.1, -.15, 1), (0, 1, .1), (-1, .3, -1), 'open'), ear=((-.27, .05, .72), (-.15, .1, 1), (.2, -1, 0), (-1, -.3, -.5), 'open'), stop=((-.085, -.47, .47), (0, -.22, 1), (0, 1, .2), (-.8, .2, -1), 'open'),
    low=((-.17, -.22, .08), (.1, -.5, -.9), (-.6, .6, 0), (-.9, .6, -.3), 'rest'), out=((-.37, -.24, .68), (-.5, -.2, .8), (.7, .6, .2), (-.3, .8, -1), 'open'), across=((.05, -.36, .56), (.8, -.2, .5), (0, -1, .3), (-.8, -.3, -.8), 'open'),
    cross=((.085, -.225, .405), (.80, .55, .22), (.5, -1, .1), (-1, -.35, -.7), 'rest'), under=((.085, -.170, .335), (.75, .70, .05), (.6, -1, .1), (-1, -.3, -.8), 'rest'), fists=((-.045, -.30, .56), (.7, -.5, .5), (-.5, -.7, .5), (-1, .2, -1), 'fist'), give=((-.10, -.36, .40), (.2, -1, .2), (0, .2, -1), (-.8, .3, -1), 'open'),
    flick=((-.06, -.36, .86), (.1, -.8, .7), (-.3, .6, .6), (-1, .1, -.6), 'open'))

def arm(p, **k):
    for s, n in k.items():
        m = V((1, 1, 1)) if s == 'R' else V((-1, 1, 1)); a = HAND[n]; p.arm[s] = dict(at=V([x * y for x, y in zip(a[0], m)]), aim=V([x * y for x, y in zip(a[1], m)]), back=V([x * y for x, y in zip(a[2], m)]), pole=V([x * y for x, y in zip(a[3], m)]), shape=a[4])
    return p

def bake(p):                                             # arms that reach for a place become plain turns, so poses can be mixed
    if any('at' in p.arm[s] for s in 'RL'):
        D = her.solve(p)
        for s in 'RL':
            if 'at' in p.arm[s]: p.arm[s] = dict(S=p.chest.copy(), up=D['up' + s].to_3x3(), fore=D['fore' + s].to_3x3(), hand=D['hand' + s].to_3x3(), shape=p.arm[s]['shape'])
    return p

def head(p, yaw=0, pitch=0, roll=0):
    r = rot(yaw, 'Z') @ rot(pitch, 'X') @ rot(roll, 'Y'); half = Q().slerp(r.to_quaternion(), .45).to_matrix(); p.neck = half @ p.neck; p.head = r @ p.head; return p

def lean(p, turn=0, fwd=0, tip_=0):                      # the upper body only
    r = rot(turn, 'Z') @ rot(fwd, 'X') @ rot(tip_, 'Y'); p.waist = Q().slerp(r.to_quaternion(), .5).to_matrix() @ p.waist; p.chest = r @ p.chest; p.neck = r @ p.neck; p.head = r @ p.head
    for s in 'RL':
        for k in ('S', 'up', 'fore', 'hand'):
            if k in p.arm[s]: p.arm[s][k] = r @ p.arm[s][k]
    return p

def plank(p, d):                                         # the whole body back, about the feet
    r = rot(-d, 'X'); f = (p.leg['L']['at'] + p.leg['R']['at']) / 2; p.P = f + r @ (p.P - f)
    for k in ('hips', 'waist', 'chest', 'neck', 'head'): setattr(p, k, r @ getattr(p, k))
    for s in 'RL':
        for k in ('S', 'up', 'fore', 'hand'): p.arm[s][k] = r @ p.arm[s][k]
    return p

def shift(p, v):
    p.P = p.P + v
    for s in 'RL': p.leg[s]['at'] = p.leg[s]['at'] + v
    return p

CL = {}
def clip(name, f, move=V()): CL[name] = CL.get(name) or Clip(name); return CL[name].at(f, move)
stand = lambda t=0: clip('taunt_3', 4.5 + 3.5 * sin(t * 2.2))

def seq(t, *keys):
    """keys: (seconds, pose maker). Holds the first, then eases from one to the next."""
    a = keys[0]
    for b in keys[1:]:
        if t < b[0]: a0 = b[2] if len(b) > 2 else a[0]; u = ss(a0, b[0], t); return a[1]() if u <= 0 else blend(bake(a[1]()), bake(b[1]()), u)
        a = b
    return bake(a[1]())

def spot_on(p, bone, q): return her.solve(p)[bone] @ V(q)
def palm(p, s): r = her.rest['hand' + s].translation; return spot_on(p, 'hand' + s, r + V((0, 0, -.065)))
FACE = (0, -.135, .735); BROW = (0, -.135, .785)


# ---------- camera: (from, to, lens, roll)
def kpx(cam, depth): return 36 / cam[2] / 1920 * depth
def cam_m(cam): at, to, _, roll = cam; return T(at) @ (V(to) - V(at)).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ M.Rotation(R(roll), 4, 'Z')
def read(cam, px, py, depth, wide, turn=(0, 0, 0), back=False):
    """A sheet flat to the camera: centre at px, py of the 1080x1920 picture, wide = its width there."""
    k = kpx(cam, depth); m = cam_m(cam) @ T(((px - 540) * k, (960 - py) * k, -depth)) @ (rot(turn[2], 'Z') @ rot(turn[1], 'Y') @ rot(turn[0], 'X')).to_4x4()
    return m @ M.Rotation(R(180 * back), 4, 'Y') @ M.Scale(wide * k / W, 4)
def fly(nose, way, scale, bank=0, tail=0):
    """A plane with its nose at a place, flying that way."""
    x = V(way).normalized(); z = V((0, 0, -1)); z = (z - x * x.dot(z)).normalized(); return T(V(nose) - x * (W / 2 * scale + tail)) @ (cols(x, z.cross(x), z) @ rot(bank, 'X')).to_4x4() @ M.Scale(scale, 4)
def facing(at, out_, up, scale): z = V(out_).normalized(); y = V(up); y = (y - z * z.dot(y)).normalized(); return T(V(at)) @ cols(y.cross(z), y, z).to_4x4() @ M.Scale(scale, 4)
def go(a, b, u): return (V(a[0]).lerp(V(b[0]), u), V(a[1]).lerp(V(b[1]), u), mix(a[2], b[2], u), mix(a[3], b[3], u))
def shake(cam, t, hit, much=.03, roll=2.5):
    if t < hit: return cam
    e = exp(-(t - hit) * 15); d = V((sin((t - hit) * 95), 0, cos((t - hit) * 80))) * much * e; return V(cam[0]) + d, V(cam[1]) + d * .6, cam[2], cam[3] + roll * e * cos((t - hit) * 70)


# a plane on the attack, from three sides. f = the flight, its place has just been drawn
def tip(f): return f.p.ob.matrix_world @ V((W / 2, 0, 0))
def chase(f, to, t, close=.30, lens=34, roll=0): w = f.p.ob.matrix_world; d = (V(to) - tip(f)).normalized(); tail = w @ V((-W / 2, 0, 0)); return tail - d * close + V((0, 0, .13)) + V((.004 * sin(t * 90), 0, .004 * cos(t * 77))), V(to), lens, roll
def into(f, eye, t, a, b, lens=44, roll=0, tilt=0, side=1):
    """Through her eyes: from a to b the point comes right up to the lens. The plane is placed for the lens, not for the room."""
    e = V(eye); u = ease(a - .02, b, t); d = mix(1.25, .04, u); ahead = rot(tilt, 'X') @ V((0, -1, .10)).normalized(); right = ahead.cross(Z).normalized(); up = right.cross(ahead)
    nose = e + ahead * d + up * mix(.10, .006, u) + right * side * mix(.13, .004, u); f.p.ob.matrix_world = fly(nose, e - nose - ahead * .25 + up * -.02, .62, 38 * side + 10 * sin(t * 30)); return e + V((.003 * sin(t * 90), 0, .003 * cos(t * 77))), e + ahead, lens, roll
def point(f, eye, t, a, b, cam):                         # close on her eyes: the point slides into the picture and keeps coming
    u = ease(a, b, t) ** .8; way = V((.62, .80, -.16)); f.p.ob.matrix_world = fly(V(eye) + V((-.012, -.012, 0)) - way.normalized() * mix(.22, .012, u), way, .30, 30); return cam
def streaks(cam, n):
    import random; rnd = random.Random(n); vs, fs = [], []; m = cam_m(cam); half = 18 / cam[2]
    for i in range(22):
        a = rnd.uniform(0, 2 * pi); q = rnd.uniform(.75, 1.5) * half; z0 = rnd.uniform(.5, 1.2); z1 = z0 + rnd.uniform(.5, 1.6); w = .006; c, s_ = cos(a), sin(a); k = len(vs)
        vs += [m @ V((q * c - w * s_, q * s_ + w * c, -z0)), m @ V((q * c + w * s_, q * s_ - w * c, -z0)), m @ V((q * c, q * s_, -z1))]; fs.append((k, k + 1, k + 2))
    sheets.MATS['speed'] = simple('flat speed', '#5d6f5c'); o = sheets.sheet('speed', vs, fs, 'speed'); o.display.show_shadows = False; return o


# ---------- sheets
class Paper(Sheet):
    def __init__(s, words=None, seed=1, nose=True, colour='#f3e8d2', back='#e3d5b8', ball=.115):
        key = (seed, nose, ball); judge.DONE[key] = judge.DONE.get(key) or crush(seed, ball, nose=nose); s.steps, f, s.flat, s.heart = judge.DONE[key]; s.heart = V(s.heart); s.last = len(s.steps) - 1; s.ball = ball
        n = words or 'blank'; sheets.MATS['front'] = m = simple('flat judge ' + n + colour, colour)
        if words and not m.use_nodes or words and not any(x.type == 'TEX_IMAGE' for x in m.node_tree.nodes):
            m.use_nodes = True; t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{WORDS}/{words}.png', check_existing=True); m.node_tree.nodes.active = t
        s.ob = sheets.sheet('paper ' + n, [tuple(p) for p in s.flat], f, 'front'); me = s.ob.data
        if me.polygons[0].normal.z < 0: me.flip_normals()
        uv = me.uv_layers.new(name='words')
        for l in me.loops: uv.data[l.index].uv = (s.flat[l.vertex_index][0] / W + .5, s.flat[l.vertex_index][1] / H + .5)
        me.uv_layers.active = uv; uv.active_render = True
        me.materials.append(simple('flat judge back' + back, back)); t = s.ob.modifiers.new('two sides', 'SOLIDIFY'); t.thickness = .0035; t.offset = -1; t.material_offset = 1

def between(a, b, u):
    (la, qa, sa), (lb, qb, sb) = a.decompose(), b.decompose(); return T(la.lerp(lb, u)) @ qa.slerp(qb, u).to_matrix().to_4x4() @ M.Scale(mix(sa.x, sb.x, u), 4)

class Flight:
    """One sheet's whole life in a shot. keys: (seconds, place, how it gets there)."""
    def __init__(s, paper, keys, fold=None, crush=None, drop=None, unfold=None, push=V(), bob=True, curl=.25, upto=1., bent=None, extra=None): s.__dict__.update(locals()); s.p = paper
    def draw(s, t):
        k = s.keys; i = max(0, max([j for j in range(len(k)) if k[j][0] <= t], default=0)); m = k[i][1]
        if i + 1 < len(k) and t >= k[0][0]: m = between(k[i][1], k[i + 1][1], HOW[k[i + 1][2]](ease(k[i][0], k[i + 1][0], t)))
        f = 4 * ss(*s.fold, t) if s.fold else 0; step = s.upto * s.p.last * out(*s.crush, t) if s.crush and t >= s.crush[0] else 0
        if s.bent: step = s.bent * (1 - ss(s.unfold[0], s.unfold[0] + .15, t)); f = 4 * (1 - ss(s.unfold[0] + .1, s.unfold[1], t))
        if s.bob and not f and not step: m = m @ T((.006 * sin(t * 5), .012 * sin(t * 3.7), 0)) @ M.Rotation(R(1.1 * sin(t * 4.3)), 4, 'Z')
        kw = s.extra(t) if s.extra else {}; m = kw.pop('m', lambda x: x)(m)
        if s.drop and t > s.drop:
            d = t - s.drop; h = s.p.heart; w = m @ h; r = s.p.ball * m.to_scale().x * (1 if step else .1) + .01; v = s.push; fall = lambda q: w.z + v.z * q - 4.9 * q * q; t1 = (v.z + math.sqrt(max(0, v.z ** 2 + 19.6 * (w.z - r)))) / 9.8
            z = fall(d) if d < t1 else max(r, r + 1.5 * (d - t1) - 4.9 * (d - t1) ** 2); q = min(d, t1 + .35); m = T(V((v.x * q, v.y * q, z - w.z))) @ T(w) @ M.Rotation(6 * q, 4, V((1, .4, .2))) @ T(-w) @ m
        s.p.draw(m, step, curl=kw.pop('curl', s.curl), fold=f, **kw)

def litter(*spots, coral=None, first=None):
    """Crumpled paper that is already on the floor; the first plane with its bent nose."""
    for i, (x, y, s) in enumerate(spots):
        c = ('#e8735c', '#d9634d') if coral == i else ('#f3e8d2', '#e3d5b8'); p = Paper(('weight', 'home', 'sensitive', 'married', 'understand', 'salary')[i % 6] if coral != i else None, seed=1 + i % 3, nose=bool(i % 2), colour=c[0], back=c[1])
        p.draw(T((x, y, .105 * s)) @ M.Rotation(i * 2.1, 4, V((.3, 1, .5))) @ M.Scale(s, 4) @ T(-p.heart), p.last)
    if first: p = Paper('weight'); p.draw(lying(*first), 13)
lying = lambda x, y, a=35, s=.55: T((x, y, .05)) @ M.Rotation(R(a), 4, 'Z') @ M.Rotation(R(168), 4, 'X') @ M.Scale(s, 4)

class Cup:
    def __init__(s): s.t = rig.Thing('prop_cup_tea'); flatten(s.t.parts)
    def hold(s, D, tilt=0): r = her.rest['handR'].translation; s.t.root.matrix_world = T(D['handR'] @ (r + V((0, 0, -.07))) + V((.045, -.03, -.035))) @ M.Rotation(R(-tilt), 4, 'X') @ M.Rotation(R(200), 4, 'Z')
    def put(s, x, y): s.t.root.matrix_world = T((x, y, 0))


# ---------- the shots. Each sets itself up and returns what happens at t: pose, face, camera
def s1():
    A = (V((0, -1.80, 1.53)), V((0, 0, 1.50)), 85, 0); brow = spot_on(stand(), 'head', BROW); s = .27; aim = V((.02, -.62, 1.73)); way = brow - aim
    far = V((.10, -3.9, 1.98)); way = brow - far; w_ = way.normalized()
    f = Flight(Paper('weight'), [(0, read(A, 540, 1075, 1.32, 640), 'io'), (1.0, read(A, 540, 1075, 1.32, 640), 'io'), (1.34, fly(aim, brow - aim, s), 'io'), (1.37, fly(far, way, .36), 'cut'), (1.55, fly(far - w_ * .14, way, .36, 6), 'io'), (1.80, fly(brow - w_ * 1.1, way, .36), 'inn'), (1.97, fly(brow - w_ * .30, way, .36), 'lin'), (2.10, fly(brow, way, .30), 'lin')], fold=(1.0, 1.33), crush=(2.10, 2.3), upto=.16, drop=2.5, push=V((.05, -.35, .3)))
    def at(t):
        hit = -19 * out(2.10, 2.19, t) * (1 - ss(2.26, 2.5, t)) + 5 * ss(2.5, 2.68, t); p = head(stand(t), pitch=hit + 3 * (t < 1.0)); eye = brow + V((0, 0, -.035))
        if 2.10 <= t < 2.5: f.p.ob.matrix_world = fly(spot_on(p, 'head', BROW), way, .30)      # it sticks to her forehead
        c = A if t < 1.37 else chase(f, eye, t, roll=5) if t < 1.80 else into(f, brow + V((0, -.16, -.05)), t, 1.80, 1.97, roll=-8) if t < 1.97 else point(f, eye + V((.034, 0, .005)), t, 1.97, 2.10, ((.10, -1.35, 1.68), eye + V((0, 0, -.02)), 170, 5)) if t < 2.11 else shake(A, t, 2.11, .04, 4) if t < 2.7 else go(A, (A[0], V((0, 0, 1.632)), 205, 0), out(2.7, 2.84, t))
        return p, ('startled', dict(gaze=(0, -2) if t < 1.1 else (0, 0))) if t < 2.10 else ('blink', {}) if t < 2.55 else ('firm', dict(brow='sly' if t > 3.0 else None)), c
    return at, [f]

def s2():
    A = (V((0, -2.75, 1.36)), V((0, 0, 1.575)), 78, 0); cup = Cup(); base = lambda: arm(stand(now.t), R='cup'); up = lambda: arm(stand(now.t), R='cup', L='side'); q = palm(up(), 'L'); litter()
    C = (V((.02, -2.75, 1.40)), V((.02, 0, 1.56)), 96, 0)
    f = Flight(Paper('home', nose=False), [(3.6, read(A, 560, 120, 2.3, 600, (20, 0, 8)), 'io'), (3.95, read(A, 560, 445, 2.3, 600), 'out'), (4.85, read(A, 560, 445, 2.3, 600), 'io'), (4.97, read(A, 620, 400, 2.3, 600, (-25, 0, -8)), 'io'), (5.1, facing(q + V((0, -.03, 0)), (0, -1, .05), Z, .42), 'inn')], crush=(5.1, 5.5), drop=5.7, push=V((.1, -.5, .2)))
    def at(t):
        p = seq(t, (4.93, base), (5.07, up), (6.3, up), (6.7, base)); D = her.solve(p); cup.hold(D); look = 5.3 < t < 6.0
        p = head(p, 14 * ss(5.3, 5.5, t) * (1 - ss(5.95, 6.1, t)))
        z = [A, (A[0], V((.13, 0, 1.58)), 104, 3), (A[0], V((.105, 0, 1.60)), 112, -3), (A[0], V((.05, 0, 1.63)), 205, 2)]; i = 0 if t < 5.1 else 1 if t < 5.3 else 2 if t < 5.5 else 3; h = (5.1, 5.1, 5.3, 5.5)[i]
        c = C if t >= 6.0 else A if i == 0 else go(z[i - 1], z[i], out(h, h + .09, t))
        return p, ('neutral', dict(gaze=(0, 1))) if t < 4.9 else ('startled', dict(gaze=(2, 0) if look else (0, 0))) if t < 6.0 else ('sly', dict(gaze=(0, 0), mouth=say(t, 6.1, 7.1))), c
    return at, [f]

def s3():
    def cam(a, lens=72, to=V((0, .06, 1.50)), r=3.0): return (V((r * cos(R(a)), -r * sin(R(a)), 1.52)), to, lens, 0)
    A = cam(40); cup = Cup(); litter((-.55, -.35, .5)); low = lambda: arm(stand(now.t), R='cup'); sip = lambda: head(arm(stand(now.t), R='sip'), pitch=-5); ear = lambda: head(arm(stand(now.t), R='sip', L='ear'), pitch=-5); after = lambda: arm(stand(now.t), R='cup'); q = palm(ear(), 'L')
    back = V((.9, 4.3, 2.15)); way = q - back; w_ = way.normalized()
    f = Flight(Paper('sensitive', 2), [(7.4, read(A, 1150, 300, 3.7, 540, (0, 0, -15)), 'io'), (7.7, read(A, 590, 420, 3.7, 560), 'out'), (8.35, read(A, 590, 420, 3.7, 560), 'io'), (8.66, fly((.1, .75, 1.95), (0, -1, -.2), .5), 'io'), (8.69, fly(back, way, .5), 'cut'), (8.82, fly(back - w_ * .15, way, .5, 8), 'io'), (9.10, fly(q, way, .5), 'inn')], fold=(8.35, 8.65), crush=(9.10, 9.4), drop=9.5, push=V((.3, .2, .2)))
    def at(t):
        p = seq(t, (7.7, low), (8.2, sip), (8.98, sip), (9.09, ear), (9.6, ear), (9.85, after)); cup.hold(her.solve(p), 28 * ss(7.9, 8.2, t) * (1 - ss(9.6, 9.8, t)))
        c = A if t < 8.69 else chase(f, (.05, 0, 1.64), t, roll=-5) if t < 9.05 else go(A, cam(40, 150, V((.20, .14, 1.66))), out(9.06, 9.17, t)) if t < 9.32 else go(cam(mix(40, 80, ss(9.32, 9.95, t)), 150, V((.20, .14, 1.66))), cam(mix(40, 80, ss(9.32, 9.95, t)), 84, V((0, 0, 1.54))), ss(9.32, 9.95, t)); c = shake(c, t, 9.10, .02)
        return p, ('neutral', dict(lid='soft', gaze=(0, 0))) if t < 9.8 else ('sly', dict(gaze=(0, 0), mouth=say(t, 9.9, 10.4))), c
    return at, [f]

def s4():
    A = (V((5.9, -.25, .62)), V((0, .10, 1.22)), 62, 0); litter((-.5, -.55, .62), (.55, .75, .6), first=(.3, -.75, 60)); cup = Cup(); cup.put(.45, -.35); st = lambda: clip('being_cocky', 1); pl = lambda: plank(clip('being_cocky', 31), 24)
    def body(): p = pl(); return p
    fl = lambda: arm(pl(), L='flick'); D = her.solve(body()); nose, up = D['head'] @ V(FACE), D['head'].to_3x3() @ V((0, -1, 0)); way = V((0, 1, -.10)); lane = nose + V((0, 0, .17)); q = lane + V((0, -.02, 0))
    f = Flight(Paper('married', 3), [(11.0, read(A, 430, 150, 5.3, 640, (0, 0, 10)), 'io'), (11.3, read(A, 450, 440, 5.3, 620), 'out'), (11.9, read(A, 450, 440, 5.3, 620), 'io'), (12.2, fly((0, -.60, 2.05), (0, 1, -.4), .7), 'io'), (12.22, fly((0, -4.6, 1.95), (0, 1, -.10), .8), 'cut'), (12.34, fly((0, -4.75, 1.97), (0, 1, -.10), .8, 8), 'io'), (12.62, fly(lane + V((0, -.42, .06)), way, .8), 'inn'), (13.3, fly(lane + V((0, .42, -.02)), way, .8, 10), 'lin')], fold=(11.9, 12.18), crush=(13.3, 13.5), drop=13.45, push=V((0, .9, 1.6)))
    swing = lambda u: (V((mix(5.9, 1.7, u) * cos(R(108 * u)), nose.y * u * .5 - mix(5.9, 1.7, u) * sin(R(108 * u)), mix(.62, 2.35, u))), V((0, .10, 1.22)).lerp(nose, u), mix(62, 60, u), -9 * sin(pi * u))
    def at(t):
        p = seq(t, (12.38, st), (12.62, body), (13.18, body), (13.30, fl), (13.55, fl), (13.9, body)); p = head(p, 0, 0)
        c = A if t < 12.22 else into(f, spot_on(p, 'head', (0, -.30, .76)), t, 12.34, 12.60, 44, 6, 24 * ss(12.38, 12.62, t), -1) if t < 12.60 else swing(ss(12.60, 13.24, t)) if t < 13.25 else (V((4.1, -.7, .95)), V((0, .42, 1.16)), 66, 0); c = shake(c, t, 13.3, .02) if t > 13.3 else c
        return p, ('neutral', dict(gaze=(0, 1))) if t < 12.3 else ('startled', dict(gaze=(0, 1 if t < 12.95 else -1))) if t < 13.3 else ('sly', dict(gaze=(0, 0), mouth=say(t, 13.6, 14.3))), c
    return at, [f]

def s5():
    A = (V((.55, -3.6, .72)), V((-.06, -.38, 1.36)), 62, -5); litter((-.75, .5, .6), (.7, .9, .6), (.95, .2, .55)); P0 = clip('taunt_3', 31).P; m1 = V((-P0.x, -P0.y, 0)); e = clip('taunt_3', 67, m1).P; h0 = clip('headbutt', 1).P; m2 = V((e.x - h0.x, e.y - h0.y, 0))
    def body(t):
        a = clip('taunt_3', 31 + max(0, t - 14.8) * 30, m1)
        if t < 15.95: return a
        b = clip('headbutt', 1 + (t - 15.95) * 30, m2); u = ss(15.95, 16.2, t); return blend(a, b, u) if u < 1 else b
    q = spot_on(body(16.72), 'head', BROW); far = V((.9, -5.6, 2.25)); way = q - far; w_ = way.normalized()
    def nerves(t): k = ss(15.15, 15.3, t) * (1 - ss(15.6, 15.75, t)); return dict(m=lambda m: m @ T((.02 * k * sin(t * 60), 0, -.10 * k)) @ M.Rotation(R(14 * k), 4, 'X'), curl=.25 + 1.2 * k)
    f = Flight(Paper('understand', 1), [(14.6, read(A, 620, 130, 2.7, 560, (0, 0, 8)), 'io'), (14.85, read(A, 620, 430, 2.7, 560), 'out'), (15.75, read(A, 620, 430, 2.7, 560), 'io'), (16.1, fly((.4, -1.9, 1.95), q - V((.4, -1.9, 1.95)), .5), 'io'), (16.28, fly(far, way, .5), 'cut'), (16.42, fly(far - w_ * .15, way, .5, 10), 'io'), (16.72, fly(q, way, .5), 'inn')], fold=(15.75, 16.08), crush=(16.72, 16.95), drop=17.05, push=V((.5, -1.2, 1.2)), extra=nerves)
    back = (V((.75, -4.25, .60)), V((-.16, -.5, 1.30)), 62, 7)
    def at(t):
        p = body(t); c = A if t < 15.85 else go(A, (A[0], her.solve(p)['head'] @ V((0, 0, .70)), 140, -5), out(15.85, 15.95, t)) if t < 16.28 else into(f, q + V((.05, -.45, .02)), t, 16.42, 16.62, 44, 8) if t < 16.62 else A if t < 16.72 else shake(go(A, back, out(16.72, 16.80, t)), t, 16.72, .05, 5)
        return p, ('firm', dict(gaze=(0, 1), brow='sly' if 15.3 < t else None, mouth=say(t, 15.9, 16.4))) if t < 16.66 else ('blink', {}) if t < 16.95 else ('sly', dict(gaze=(0, 0))), c
    return at, [f]

def s6a():
    A = (V((1.35, -5.1, .17)), V((.05, -.45, 1.42)), 58, 0); E = (V((2.75, -4.5, .80)), V((-.05, -1.42, 1.40)), 58, -6); litter((1.18, -4.0, .8), (.62, -3.7, .7), (-.55, -2.9, .7), (.95, -2.2, .6), first=(-.3, -3.3, 100)); cup = Cup(); cup.put(-.6, -1.2)
    st = lambda t: head(stand(t), -2, -26 * ss(17.6, 17.95, t))
    def body(t):                                         # crouch, then the clip at its own speed; full stretch at 19.3
        if t < 18.9: return blend(st(t), clip('flying_kick', 1), ss(18.68, 18.9, t))
        return clip('flying_kick', 1 + (t - 18.9) * 30 if t < 19.3 else 13 + (t - 19.3) * 2)
    D = her.solve(body(19.3)); a = her.rest['footL'].translation; sole = D['footL'] @ V((a.x, a.y - .05, FLOOR)); n = D['footL'].to_3x3() @ V((0, 0, -1)); toes = D['footL'].to_3x3() @ V((0, -1, 0))
    R0, R1 = read(A, 560, 430, 4.3, 650), read(A, 590, 350, 4.3, 650, (-24, 0, 6))
    f = Flight(Paper('salary', nose=False), [(17.6, read(A, 700, -50, 4.3, 650, (0, 0, 14)), 'io'), (17.85, R0, 'out'), (18.62, R0, 'io'), (18.88, R1, 'io'), (19.3, facing(sole + n * .004, n, toes, .85), 'inn')], crush=(19.3, 19.78), drop=19.66, push=V((.3, -.9, .6)))
    c2 = (V((.80, -3.7, 2.45)), V((-.12, -1.45, 1.42)), 48, 11); c3 = (V((4.6, -1.15, .55)), V((0, -1.27, 1.28)), 55, 0)
    warp = lambda t: t if t < 19.5 else 19.19 + (t - 19.5) if t < 19.8 else 19.19 + (t - 19.8) * (1 if t < 20 else 1.6)
    def at(t):                                           # the same kick three times, from three sides
        u = warp(t); c = A if t < 18.9 else shake(go(A, E, out(18.9, 19.3, t) * .9 + .1 * ease(18.9, 19.3, t)), t, 19.3, .05, 4) if t < 19.5 else shake(c2, u, 19.3, .05, 4) if t < 19.8 else shake(c3, u, 19.3, .05, 4)
        return body(u), ('firm', dict(gaze=(0, 1) if u < 18.9 else (0, 0), mouth='talk3' if 19.1 < u < 19.45 else None)), c, u
    return at, [f]

def s6b():
    E = (V((0, -3.75, 1.10)), V((0, 0, 1.22)), 66, 0); A = (V((-1.5, -3.2, .60)), V((0, 0, 1.15)), 66, 15); litter((-.5, .5, .7), (.55, .6, .7), (.5, -.5, .65), (-.45, -.8, .7)); st = lambda: clip('taunt_3', 8); hp = lambda: clip('female_standing_pose', 1)
    b = Paper('salary', nose=False); f = Flight(b, [(20.2, T((.34, -1.2, 2.3)) @ M.Scale(.7, 4), 'io')], crush=(20.0, 20.1), drop=20.2, push=V((.1, -.1, -2.)), bob=False)
    def at(t):
        p = seq(t, (20.25, st), (20.78, hp)); p = head(p, 6 * sin((t - 20.2) * 1.1), -6 * ss(20.3, 20.6, t) * (1 - ss(20.6, 21, t)))
        return p, ('sly', dict(gaze=(0, 0), lid='shut' if 20.35 < t < 20.62 else None, mouth=say(t, 20.5, 21.7))), go(A, E, out(20.2, 20.75, t))
    return at, [f]

def s7a():
    A = (V((0, -3.75, 1.22)), V((0, 0, 1.36)), 66, 0); litter((-.5, .5, .7), (.55, .6, .7), (.5, -.5, .65), (-.45, -.8, .7), (.15, -.95, .7)); st = lambda: stand(now.t); r = lambda: lean(arm(stand(now.t), R='out'), -16, 2, -6); l = lambda: lean(arm(stand(now.t), R='across', L='out'), 18, 2, 7); qr, ql = palm(bake(r()), 'R'), palm(bake(l()), 'L'); F = []
    for w, px, q, e, h, sd in (('loud', 266, qr, -1, 23.7, 1), ('quiet', 674, ql, 1, 24.0, 2)):
        o = V((e * 2.6, -1.6, 2.25)); way = q - o; w_ = way.normalized(); F.append(Flight(Paper(w, sd), [(22.1, read(A, px, 120, 3.2, 385, (0, 0, -10 * e)), 'io'), (22.35, read(A, px, 440, 3.2, 385), 'out'), (23.05, read(A, px, 440, 3.2, 385), 'io'), (23.3, fly((e * .75, -.5, 1.95), (-e, .2, -.4), .45), 'io'), (23.32, fly(o, way, .45), 'cut'), (h - .30, fly(o - w_ * .12, way, .45, 8 * e), 'io'), (h, fly(q, way, .45), 'inn')], fold=(23.05, 23.29), crush=(h, h + .2), drop=h + .12, push=V((e * .9, -.5, .9))))
    def at(t):
        p = seq(t, (23.55, st), (23.7, r), (23.86, r), (24.0, l), (24.25, l), (24.45, st)); a = out(23.62, 23.70, t) * (1 - out(23.90, 23.98, t)); b = out(23.92, 24.0, t) * (1 - ss(24.2, 24.45, t)); d = -.20 * a + .20 * b
        c = chase(F[0], (0, 0, 1.62), t, roll=7) if 23.32 <= t < 23.60 else (A[0] + V((d * .6, 0, 0)), A[1] + V((d, 0, .12 * (a + b))), 66 - 8 * (a + b), 8 * (b - a)); c = shake(shake(c, t, 23.7, .03), t, 24.0, .03) if t >= 23.6 else c
        return p, ('neutral', dict(gaze=(-1, 1) if t < 22.9 else (1, 1))) if t < 23.5 else ('firm', dict(gaze=(-2, 0) if t < 23.86 else (2, 0) if t < 24.3 else (0, 0))), c
    return at, F

END7 = (V((0, -2.75, 1.47)), V((0, 0, 1.50)), 66, 0)
def s7b():
    A = (V((0, -4.7, 1.40)), V((0, 0, 1.45)), 66, 0); litter((-.5, .5, .7), (.55, .6, .7), (.5, -.5, .65), (-.45, -.8, .7), (.35, -.95, .7), (-.7, -.3, .6)); st = lambda: arm(stand(now.t), R='low'); up = lambda: arm(stand(now.t), R='stop'); q = palm(up(), 'R'); F = []
    rows = [('thin', 266, 440, 3.3, 385, 0, (-.20, -.10, .10)), ('healthy', 674, 440, 3.3, 385, 0, (.22, -.10, .12)), (None, 120, 900, 3.6, 300, 1, (-.30, -.06, -.14)), (None, 960, 920, 3.7, 300, 1, (.32, -.05, -.12)), (None, 540, 250, 3.9, 300, 1, (.02, -.14, .27)), (None, 300, 90, 3.9, 260, 1, (.06, -.12, -.24)), (None, 60, 350, 4.0, 280, 1, (-.36, .0, .28)), (None, 1010, 330, 4.0, 280, 1, (.38, .0, .30)), (None, 110, 1180, 3.8, 250, 1, (-.16, -.12, -.22)), (None, 970, 1200, 3.8, 250, 1, (.20, -.12, -.20)), (None, 330, 230, 3.9, 250, 1, (-.16, -.12, .30)), (None, 780, 210, 3.9, 250, 1, (.20, -.12, .31))]
    for i, (w, px, py, d, wide, b, o) in enumerate(rows):
        n = q + V(o) * .78 + V((0, -.03, .03)); way = (V((0, .1, 1.50)) - n) * .30 + V((0, 1, 0)); m = read(A, px, py, d, wide, back=bool(b)); k = 24.5 + .05 * i; s = .46 if w else .40
        F.append(Flight(Paper(w, 1 + i % 3), [(24.5, read(A, px, py - 500, d, wide, (0, 0, 12), bool(b)), 'io'), (24.72 + .018 * i, m, 'out'), (24.98, m, 'io'), (25.28, fly(n - way * 1.25, way, s, 28 * (i % 3 - 1)), 'io'), (25.34, fly(n - way * 1.32, way, s, 28 * (i % 3 - 1)), 'io'), (25.9, fly(n, way, s), 'inn')], fold=(24.98, 25.28), crush=(26.6 + .03 * (i % 4), 26.85), drop=26.68 + .03 * (i % 4), push=V(((i % 3 - 1) * .3, -.5, .3))))
    def at(t):
        p = seq(t, (25.2, st), (25.9, up)); c = go(A, END7, inn(25.3, 25.9, t)) if t < 25.9 else shake(END7, t, 25.9, .012, 1)
        return p, ('neutral', dict(gaze=(0, 1))) if t < 25.25 else ('firm', dict(gaze=(0, 0), mouth=say(t, 25.95, 26.55))) if t < 26.7 else ('sly', dict(gaze=(0, 0))), c
    return at, F

def s8a():
    litter((-.5, .5, .7), (.55, .6, .7), (.5, -.5, .65)); dn = lambda: arm(stand(now.t), R='low'); up = lambda: arm(stand(now.t), R='stop'); A = END7
    f = Flight(Paper('right', 1, False, '#ee8370', '#d9634d'), [(27.1, read(A, 540, -200, 2.05, 520, (-10, 0, 6)), 'io'), (27.65, read(A, 540, 330, 2.0, 540), 'out'), (28.7, read(A, 540, 470, 1.95, 560), 'lin'), (29.9, read(A, 540, 850, 1.85, 590), 'io')])
    def at(t):
        p = seq(t, (28.15, dn), (28.78, up), (29.25, up), (29.9, dn)); return head(p, 0, -4 * (1 - ss(28.9, 29.8, t)) + 6 * ss(28.9, 29.8, t)), ('neutral', dict(gaze=(0, 1))) if t < 28.1 else ('firm', dict(gaze=(0, 1))) if t < 28.95 else ('startled', dict(gaze=(0, 0))) if t < 29.35 else ('worried', dict(gaze=(0, -1))), A
    return at, [f]

def s8b():
    A = (V((0, -1.30, 1.49)), V((0, 0, 1.515)), 78, 0); B_ = (V((0, -1.30, 1.50)), V((0, 0, 1.535)), 96, 0); hold = lambda: arm(stand(now.t * .5), R='give', L='give'); fist = lambda: arm(stand(now.t * .5), R='fists', L='fists'); q = (palm(hold(), 'R') + palm(hold(), 'L')) / 2
    f = Flight(Paper(None, 1, False, '#d9634d', '#ee8370'), [(29.9, facing(q + V((0, -.02, .10)), (0, -1, .5), Z, .30), 'io')], crush=(31.9, 32.15), drop=32.45, push=V((0, -.2, 0)), bob=False)
    def at(t):
        d = 17 * ss(29.9, 30.3, t) * (1 - ss(31.05, 31.35, t)) + 1.5 * sin(t * 2); p = head(seq(t, (31.8, hold), (31.95, fist)), 0, d)
        c = ('worried', dict(gaze=(0, -2))) if t < 30.3 else ('hurt', dict(gaze=(0, -2), lid='shut' if 30.75 < t < 30.9 else None)) if t < 31.15 else ('firm', dict(gaze=(0, 0), mouth=say(t, 31.4, 31.75)))
        return p, c, go(A, B_, ss(29.9, 31.35, t))
    return at, [f]

AROUND = [(-.62, -.35, .8), (.60, -.30, .75), (-.30, -.85, .8), (.42, -1.0, .8), (-.95, .25, .8), (.95, .35, .8), (-.05, .55, .75), (.05, -1.45, .8)]
crossed = lambda t: arm(stand(t * .6), R='cross', L='under')
def s9a():
    A = (V((0, -6.0, 3.9)), V((0, -.2, .60)), 60, 0); E = (V((0, -6.3, .55)), V((0, 0, 1.22)), 60, 0); litter(*AROUND, coral=3); cup = Cup(); cup.put(-.28, -.28); r = read(E, 540, 400, 5.2, 620)
    f = Flight(Paper('weight'), [(32.9, lying(.85, -1.3), 'io'), (33.0, lying(.85, -1.3), 'io'), (33.45, r, 'out')], unfold=(33.05, 33.45), bent=13)
    return lambda t: (crossed(t), ('neutral', dict(gaze=(0, 1), lid='soft')), go(A, E, ss(32.9, 33.55, t))), [f]

def s9b():
    A = (V((.20, -3.15, .33)), V((-.17, 0, 1.13)), 50, 0); E = (V((.12, -2.45, 1.05)), V((0, 0, 1.42)), 62, 0); litter(*AROUND, (.75, -2.1, .75), (-.35, -1.95, .8), coral=3); cup = Cup(); cup.put(-.28, -.28)
    def wilt(t): a = ss(34.55, 34.75, t) * (1 - ss(34.9, 35.05, t)); w = ss(35.55, 35.95, t); return dict(m=lambda m: m @ T((0, -.05 * w, 0)) @ M.Rotation(R(34 * a + 16 * w), 4, 'X') @ M.Rotation(R(-9 * w), 4, 'Z'), bend=-2.6 * w, curl=.25 - 1.4 * w)
    r = read(A, 252, 420, 2.6, 405); f = Flight(Paper('weight', 2, False), [(34.4, r, 'io')], crush=(36.0, 36.2), drop=36.25, push=V((-.1, -.3, 0)), extra=wilt)
    def at(t):
        I = (A[0], V((0, 0, 1.60)), 122, 4); c = A if t < 35.0 else go(A, I, out(35.0, 35.1, t) * (1 - out(35.6, 35.7, t))) if t < 35.75 else go(go(A, E, ss(35.75, 36.7, t)), (E[0], V((0, 0, 1.56)), 92, 0), out(37.2, 37.3, t))
        return head(crossed(t), -5 * ss(34.5, 34.9, t) * (1 - ss(36.1, 36.5, t)), -3 * ss(34.9, 35.05, t) * (1 - ss(36, 36.4, t)), 5 * ss(34.95, 35.05, t) * (1 - ss(36.3, 36.6, t))), ('firm', dict(gaze=(-1, 0), lid='soft')) if t < 34.95 else ('sly', dict(gaze=(-1, 0), mouth=say(t, 35.1, 35.5, 'flat'))) if t < 36.25 else ('smile', dict(gaze=(0, 0), brow='sly')), c
    return at, [f]

SHOTS = [(0, s1), (3.6, s2), (7.4, s3), (11.0, s4), (14.6, s5), (17.6, s6a), (20.2, s6b), (22.1, s7a), (24.5, s7b), (27.1, s8a), (29.9, s8b), (32.9, s9a), (34.4, s9b)]; TOTAL = 38.0
ONES = [(1.3, 2.9), (4.85, 5.6), (8.65, 10), (12.2, 13.5), (16.25, 17.1), (18.6, 20.8), (23.28, 24.5), (25.2, 26), (26.55, 27.1), (31.85, 32.9), (32.9, 33.6), (35.9, 36.8)]
def say(t, a, b, rest=None): return ('talk2', 'talk1', 'talk3', 'talk1')[int((t - a) * 9) % 4] if a <= t < b else rest

class now: t = 0


if __name__ == '__main__':
    import time
    OUT, WORDS, *when = sys.argv[sys.argv.index('--') + 1:]; os.makedirs(OUT, exist_ok=True); setup(); her = Lead(); flatten(her.parts); keep = set(bpy.data.objects)
    ends = [a for a, _ in SHOTS[1:]] + [TOTAL]; whole = when[0] in ('all', 'shot')
    frames = range(round(TOTAL * FPS)) if when == ['all'] else [n for i in map(int, when[1:]) for n in range(math.ceil(SHOTS[i][0] * FPS - 1e-6), math.ceil(ends[i] * FPS - 1e-6))] if when[0] == 'shot' else sorted(round(float(x) * FPS) for x in when); cur = None; began = time.time(); SUB = 4
    for n in frames:
        t = n / FPS; i = max(j for j in range(len(SHOTS)) if SHOTS[j][0] <= t + 1e-6); a = SHOTS[i][0]; tp = t if any(x <= t < y for x, y in ONES) else max(a, int(t * 12 + 1e-6) / 12); fresh = i != cur
        if fresh:
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in keep and o.type != 'CAMERA']; now.t = a; at, flights = SHOTS[i][1](); cur = i
        now.t = tp; [f.draw(tp) for f in flights]; p, (face, kw), cam, *u = at(tp)
        if u: [f.draw(u[0]) for f in flights]
        p = bake(p); D = her.solve(p)
        if fresh or not whole: her.swing(D, None)
        elif tp > last:
            for k in range(SUB): her.swing(D, (tp - last) / SUB)
        else: D = her.D                                  # the same pose again: only the camera has moved
        last = tp; her.put(D, [p.arm[s]['shape'] for s in 'RL']); her.face(face, **{k: v for k, v in kw.items() if v is not None})
        if tp != t:                                      # the camera moves on every picture even when she does not
            now.t = tp; cam = at(t)[2]
        lines = streaks(cam, n) if any(x <= t < y for x, y in ((1.56, 1.97), (8.84, 9.05), (12.36, 12.6), (16.43, 16.62), (23.42, 23.6), (25.36, 25.9))) else None
        rig.camera(cam[0], cam[1], cam[2], roll=cam[3]); SC.camera.data.dof.use_dof = False; SC.camera.data.clip_start = .02; SC.render.filepath = f'{OUT}/{n:04d}.jpg'; bpy.ops.render.render(write_still=True)
        if lines: bpy.data.objects.remove(lines)
    print('DONE', len(frames), 'pictures', round(time.time() - began, 1), 's')
