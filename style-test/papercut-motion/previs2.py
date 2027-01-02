"""The Hand, low-poly previs 2: a crowd around her, and one camera move per attack.
blender -b --factory-startup -P previs2.py -- outdir [all | shot number ... | at seconds ...]
Every shot runs on its own clock: t = 0 at its first picture. timeline.py holds the lengths, for the sound too."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bmesh, previs as P; from previs import *
from timeline import LENGTH, START, TOTAL, BLUR, CUTS
P.WORDS = f'{TEST}/words'; HOW['back'] = lambda x: 1 + 2.3 * (x - 1) ** 3 + 1.3 * (x - 1) ** 2      # goes a little too far and settles
HAND.update(point=((-.10, -.47, .56), (.12, -1, .12), (0, .2, 1), (-.9, .2, -.8), 'tap'), wind=((-.20, -.20, .66), (.1, -.5, .9), (-.3, 1, .2), (-1, .3, -.6), 'tap'), hip=((-.17, -.05, .12), (.8, -.3, -.4), (-.4, -.8, .3), (-1, .5, .1), 'rest'),
    lens=((-.175, -.475, .585), (0, -.16, 1), (0, 1, .16), (-.8, .2, -1), 'open'), mouth=((-.055, -.20, .66), (.5, -.3, .9), (-.5, -.8, 0), (-1, .1, -.8), 'rest'), cheek=((-.215, -.19, .615), (-.05, -.15, 1), (.75, .65, .05), (-1, .3, -1), 'open'), pov=((-.004, -.465, .715), (0, -.10, 1), (0, 1, .10), (-.9, .3, -1), 'open'), collar=((-.120, -.165, .495), (.35, .30, .9), (-.5, -.8, .2), (-1, .1, -.8), 'hold'), flicked=((-.215, -.235, .590), (-.55, -.45, .7), (-.3, -.6, .5), (-1, .1, -.7), 'open'),
    late=((-.14, -.34, .44), (-.1, -.35, 1), (0, 1, .2), (-.9, .2, -1), 'open'), ready=((-.13, -.34, .30), (.35, -.9, .25), (-.2, .3, 1), (-1, .2, -.7), 'open'), snatch=((-.055, -.37, .345), (.55, -.75, .35), (-.5, -.75, .45), (-1, .1, -.8), 'hold'), squeeze=((-.055, -.37, .365), (.55, -.60, .55), (-.5, -.80, .3), (-1, .1, -.8), 'fist'),
    reach=((.02, -.41, .36), (.35, -.85, .25), (-.9, -.3, .3), (-1, .1, -.8), 'hold'), drag=((.02, -.39, .27), (.35, -.85, .05), (-.9, -.3, .3), (-1, .1, -.8), 'hold'),
    windup=((-.27, .06, .74), (-.15, .35, 1), (-.3, -1, .2), (-1, .2, -.3), 'fist'), toss=((-.10, -.45, .58), (.25, -1, .1), (0, .1, 1), (-.9, .2, -.8), 'open'), catch=((-.055, -.25, .36), (.55, -.45, .55), (-.3, -1, .1), (-1, .1, -.9), 'hold'),
    wipe0=((-.075, -.215, .632), (.38, .32, .85), (-.25, -.95, .15), (-1, -.1, -.9), 'hold'), wipe1=((-.150, -.150, .652), (.22, .30, .95), (-.60, -.80, .15), (-1, -.1, -.8), 'hold'),
    whisper=((-.105, -.205, .585), (.15, -.1, 1), (-1, -.25, 0), (-1, -.1, -.9), 'open'),
    top=((-.10, -.26, .665), (.45, -.35, .8), (-.3, -1, .2), (-1, 0, -.6), 'hold'))
MOUTH = (0, -.150, .664); up3 = V((0, 0, 1))


# ---------- the crowd. Angles go round her: -90 is in front of her, 90 behind her
RING = dict(aunty=-125, uncle=-55, aunty2=-165, friend=-15, girl=25, colleague=60, man=100, boy=140); RAD = 2.35

class Extra(Lead):
    def __init__(s, name):
        super().__init__(f'crowd2/{name}'); flatten(s.parts); s.name = name; s.seed = list(RING).index(name); s.shown = True
    def place(s, ang, r=RAD, near=None):
        x, y = near or (r * cos(R(ang)), r * sin(R(ang))); s.spot = V((x, y, 0)); s.root = T(s.spot) @ M.Rotation(math.atan2(-y, -x) + pi / 2, 4, 'Z'); s.arm.matrix_world = s.root; s.act = s.idle
    def show(s, on):
        if on != s.shown:
            s.shown = on
            for o in s.parts:
                if on: o.hide_render = o.get('was', False)
                else: o['was'] = o.hide_render; o.hide_render = True
    def idle(s, t):
        k = s.seed; p = stand(t * .7 + k * 1.3)
        if s.name == 'friend': return head(p, 0, 2 * sin(t * 1.4 + k)), 'smile', dict(gaze=(0, 0))      # she is a friend: arms down, smiling, until she says it too
        if k % 3 == 0: p = arm(p, R='cross', L='under')
        elif k % 3 == 1: p = arm(p, R='hip')
        return head(p, 0, 2 * sin(t * 1.4 + k)), 'neutral', dict(gaze=(0, 0))
    def says(s, a, b, throw=None, bend=9, face='sly'):
        """Talks from a to b leaning in; throw = the moment the hand sends the paper off."""
        def act(t):
            l = bend * ss(a - .2, a + .05, t) * (1 - ss(b + .5, b + .9, t)); base = lambda: lean(stand(t * .7 + s.seed), 0, l); p = base()
            if throw: p = seq(t, (throw - .32, base), (throw - .12, lambda: arm(base(), R='wind')), (throw + .02, lambda: arm(lean(base(), 0, 5), R='point')), (throw + .6, lambda: arm(lean(base(), 0, 5), R='point')), (throw + .9, base))
            return p, face if t < b + .2 else 'neutral', dict(gaze=(0, 0), mouth=('talk3', 'talk1', 'talk2', 'talk3')[int((t - a) * 10) % 4] if a <= t < b else None)
        s.act = act; return s
    def draw(s, t):
        p, face, kw = s.act(t); D = s.solve(bake(p)); s.swing(D, None); s.put(D, [p.arm[k]['shape'] for k in 'RL']); s.face(face, **{k: v for k, v in kw.items() if v is not None})
    def mouth(s, t): p = s.act(t)[0]; return s.root @ (s.solve(bake(p))['head'] @ V(MOUTH))
    def tongue(s, t, size=.05):                         # paper just out of the lips, flat like a tongue
        m = s.mouth(t); d = (V((0, 0, m.z)) - m).normalized(); return facing(m + d * .02, up3, d, size)

def ring(turn=0, near={}, r={}, hide=()):
    """Everyone back to their place. turn = how far she has turned on the spot, so someone else is now in front of her."""
    ring.hid = set(hide)
    for n, e in CROWD.items(): e.show(n not in hide); e.place(RING[n] + turn, r.get(n, RAD), near.get(n))
    for o, a in BACK: o.hide_render = False; o.matrix_world = M.Rotation(R(turn), 4, 'Z')
    wall('#b9cbb2')
def alone():                                             # the crowd is gone, the light goes down
    [e.show(False) for e in CROWD.values()]
    for o, a in BACK: o.hide_render = True
    wall('#6f7f86')
def wall(c): bpy.data.materials['flat wall'].diffuse_color = sheets.lin(c)

FAR = dict(teal='#8a7480', teal_collar='#77636f', mustard='#8f9a8c', mustard_collar='#7f8a7c', olive='#8b7d72', olive_collar='#7a6d63', cafe_low='#8f9d90', faint='#a89682', plain='#8898a0')
def frozen(e, ang, r, dark=.62):                         # one still person as one object, for the row behind
    e.place(ang, r); e.draw(1.7); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); vs, fs, mi, mats = [], [], [], []
    for o in e.parts:
        if o.type != 'MESH' or o.hide_render: continue
        x = o.evaluated_get(dg); me = x.to_mesh(); k = len(vs); w = o.matrix_world; vs += [w @ v.co for v in me.vertices]
        for p in me.polygons:
            m = o.material_slots[p.material_index].material if o.material_slots else None; c = m.diffuse_color if m else (.5, .5, .5, 1); c = sheets.lin(FAR[m.name[5:]]) if m and m.name[5:] in FAR else c; n = 'flat far ' + (m.name if m else 'x')
            if n not in mats: mats.append(n); simple(n, tuple(mix(a, b, .35) * dark for a, b in zip(c[:3], sheets.lin('#8fa08c')[:3])) + (1,))
            fs.append([k + i for i in p.vertices]); mi.append(mats.index(n))
        x.to_mesh_clear()
    me = bpy.data.meshes.new('far'); me.from_pydata(vs, [], fs); [me.materials.append(bpy.data.materials[n]) for n in mats]; me.polygons.foreach_set('material_index', mi); o = bpy.data.objects.new('far', me); SC.collection.objects.link(o); return o, ang


# ---------- camera. C = where it stands round her (angle, distance, height), what it looks at, lens, tilt
def C(a, r, h, to=(0, 0, 1.5), lens=50, roll=0, mid=(0, 0)): return (a, r, h, *to, lens, roll, *mid)
def real(c): a, r, h, x, y, z, lens, roll, mx, my = c; return V((mx + r * cos(R(a)), my + r * sin(R(a)), h)), V((x, y, z)), lens, roll
def move(t, *keys):
    """keys: (seconds, C, how it gets there). One unbroken move."""
    i = max([j for j in range(len(keys)) if keys[j][0] <= t], default=0)
    if i + 1 == len(keys) or t < keys[0][0]: return real(keys[i][1])
    a, b = keys[i], keys[i + 1]; u = HOW[b[2]](ease(a[0], b[0], t)); return real(tuple(mix(x, y, u) for x, y in zip(a[1], b[1])))
def alive(cam, t, much=1): d = V((sin(t * 2.1), cos(t * 1.7), sin(t * 2.9 + 1))) * .006 * much; return V(cam[0]) + d, cam[1], cam[2], cam[3] + .35 * much * sin(t * 1.9)
def behind(nose, way, back, lift, lens, roll=0, look=.9): w = V(way).normalized(); return V(nose) - w * back + up3 * lift, V(nose) + w * look, lens, roll      # rides on a plane's tail
def thrown(f, e, t0, words_at, fold, back, launch, hit, goal, scale=.5, mid=None, nod=.35, far=None, bank=0, size=.05):
    """The life of one remark: out of the mouth, read, folded, a beat, launched, hit."""
    way = V(goal) - V(back); w = way.normalized(); F_ = mid or back
    return [(t0, e.tongue(t0, size), 'io'), (t0 + .05, e.tongue(t0 + .05, size * 1.3), 'io'), (t0 + .24, words_at, 'out'), (fold[0], words_at, 'io'), (fold[1], fly(F_, V(goal) - V(F_), scale), 'io'), (launch - .10, fly(V(F_) - (V(goal) - V(F_)).normalized() * .0, V(goal) - V(F_), scale), 'io'), (launch, fly(V(back) - w * .16, way, scale, 8 + bank), 'io'), (hit, fly(goal, way, scale, bank), 'inn')]
def paperball(p, drop, **k): return dict(drop=drop, **k)
talk = lambda t, a, b, rest=None: say(t, a, b, rest)


def spin(p, deg):                                       # the whole body turned on the spot
    p = bake(p); z = rot(deg, 'Z'); p.P = z @ p.P
    for k in ('hips', 'waist', 'chest', 'neck', 'head'): setattr(p, k, z @ getattr(p, k))
    for s in 'RL':
        for k in ('S', 'up', 'fore', 'hand'): p.arm[s][k] = z @ p.arm[s][k]
        for k in ('at', 'front', 'foot', 'toe'): p.leg[s][k] = z @ p.leg[s][k]
    return p
def react(hits=(), tilt=None):                           # the crowd feels it: a flinch on each blow, heads tilting along with her. Call it after says()
    def wrap(act, e):
        def f(t):
            p, face, kw = act(t); k = max([1 if 0 <= t - h < .13 else max(0, 1 - (t - h - .13) * 5) if t >= h else 0 for h in hits], default=0)
            if k: p = lean(p, 0, -13 * k); face = 'startled' if k > .5 else face
            if tilt: p = head(p, 0, 0, tilt[2] * ss(tilt[0], tilt[0] + .35, t) * (1 - ss(tilt[1], tilt[1] + .3, t)))
            return p, face, kw
        return f
    for e in CROWD.values(): e.act = wrap(e.act, e)
def clear_way(c, r=1.0):                                 # people who would stand right in front of the lens step out of the picture
    a = V(c[0]).to_2d(); w = V(c[1]).to_2d() - a; far = w.length - .35; w.normalize()
    for n, e in CROWD.items(): d = e.spot.to_2d() - a; e.show(n not in ring.hid and d.length > r and not (0 < d.dot(w) < far and abs(d.cross(w)) < .8))
    clear_back(c)
def clear_back(c):
    a = V(c[0]).to_2d()
    for o, _ in BACK: q = o.matrix_world @ (sum((V(c_) for c_ in o.bound_box), V()) / 8); o.hide_render = (q.to_2d() - a).length < 1.5
def mixcam(a, b, k): return V(a[0]).lerp(V(b[0]), k), V(a[1]).lerp(V(b[1]), k), mix(a[2], b[2], k), mix(a[3], b[3], k)


# ---------- the shots
def s1():                                                # out of the aunty's mouth, up over the crowd, and down into her forehead: one move
    ring(near=dict(aunty=(-.285, .085)), hide=('boy',)); au = CROWD['aunty']; au.root = T((-.285, .085, 0)) @ M.Rotation(R(38), 4, 'Z'); au.arm.matrix_world = au.root; au.says(-.1, 1.12, bend=6)
    A0 = C(-90, 1.62, 1.55, (-.045, 0, 1.475), 62); A = real(A0); hi = C(-97, 4.9, 3.75, (.0, -.25, 1.05), 36, 9); brow = spot_on(stand(), 'head', BROW)
    st = V((-.10, -3.15, 2.96)); way = brow - st; w_ = way.normalized(); rd = read(A, 560, 1070, 1.18, 650); HIT = 2.12
    f = Flight(Paper('weight'), [(0, read(A, 604, 1022, 1.18, 590, (0, 0, -5)), 'io'), (.25, rd, 'out'), (.84, rd, 'io'), (1.08, fly((-.02, -.50, 1.66), (.10, .42, .9), .60), 'io'), (1.14, fly((-.02, -.52, 1.64), (.10, .42, .9), .60), 'io'), (1.50, fly(st, way, .62), 'io'), (1.60, fly(st - w_ * .22, way, .62, 10), 'io'), (HIT, fly(brow, way, .42), 'inn')], fold=(.84, 1.08), crush=(HIT, HIT + .2), upto=.16, drop=2.72, push=V((.05, -.35, .3)))
    B0 = C(-90, 1.75, 1.56, (0, 0, 1.55), 66)
    def at(t):
        hit = -20 * out(HIT, HIT + .08, t) * (1 - ss(2.35, 2.6, t)) + 5 * ss(2.62, 2.8, t); p = head(stand(t), pitch=hit + 3 * (t < 1.0))
        if HIT <= t < 2.72: f.p.ob.matrix_world = fly(spot_on(p, 'head', BROW), way, .34)
        if t < 1.50: g = behind(st, way, 1.02, .30, 30, 9); h_ = real(C(-90, 1.56, 1.55, (-.045, 0, 1.475), 62)); k = HOW['back'](ease(1.12, 1.50, t)); c = go(A, h_, ease(0, 1.12, t)) if t < 1.12 else (h_[0].lerp(g[0], k), h_[1].lerp(g[1], k), mix(h_[2], g[2], k), mix(h_[3], g[3], k))
        elif t < HIT: u = ease(1.50, HIT, t); c = behind(tip(f), way, mix(1.02, .60, u), mix(.30, .10, u), mix(30, 40, u), 9 * (1 - u) - 20 * sin(pi * u))      # falls with the plane
        else: c = shake(alive(real(B0), t), t, HIT, .05, 5) if t < 2.95 else move(t, (2.95, B0), (3.06, C(-90, 1.50, 1.60, (0, 0, 1.60), 118, 3), 'back'), (3.7, C(-90, 1.46, 1.60, (0, 0, 1.60), 122, 3), 'lin'))
        return p, ('startled', dict(gaze=(-1, 0) if t < .5 else (0, -2) if t < 1.05 else (0, 1))) if t < HIT else ('blink', {}) if t < 2.72 else ('firm', dict(brow='sly' if t > 3.15 else None)), c
    return at, [f]

def s2():                                                # one standing point: the woman in blue, whip, her with her friend beside her, three zooms, still
    AWAY = (RAD * cos(R(-15)), RAD * sin(R(-15))); ring(hide=('uncle', 'colleague', 'boy'), near=dict(girl=AWAY, friend=(-.33, .20))); pal = CROWD['friend']; pal.root = T(pal.spot) @ M.Rotation(R(10), 4, 'Z'); pal.arm.matrix_world = pal.root; cup2 = Cup(); fr = CROWD['girl'].says(.05, 1.24, .42, 8); cup = Cup(); base = lambda: arm(stand(now.t), R='cup'); up = lambda: arm(stand(now.t), R='cup', L='cheek'); q = palm(up(), 'L'); HIT = 1.60; n = V((.75, -.65, 0)).normalized()
    def chum(t):                                         # she laughs with her; jumps when it hits; likes the answer
        j = ss(HIT, HIT + .06, t) * (1 - ss(HIT + .35, HIT + .7, t)); p = bake(arm(lean(stand(t * .8 + 2), 0, 3 - 9 * j), R='cup')); p = head(p, 17 + 4 * sin(t * 1.9), 2 + 5 * ss(2.95, 3.1, t) * (1 - ss(3.3, 3.5, t)), 7); cup2.hold(pal.solve(p)); cup2.t.root.matrix_world = pal.root @ cup2.t.root.matrix_world
        return p, 'startled' if j > .3 else 'glee' if t > 2.85 else 'smile', dict(gaze=(1, 0))
    pal.act = chum
    me = (-103, 1.95, 1.50); F0 = C(*me, tuple(fr.spot + V((-.05, 0, 1.52))), 74, -4); H = C(*me, (-.10, 0, 1.54), 47); H5 = C(*me, (.06, 0, 1.555), 44); Hr = real(H)
    f = Flight(Paper('home', nose=False), [(0, fr.tongue(0), 'io'), (.05, fr.tongue(.05, .09), 'io'), (.30, facing(fr.spot * .80 + V((0, -.12, 1.30)), (-.80, -.45, .12), Z, .50), 'out'), (.44, facing(fr.spot * .78 + V((0, -.12, 1.32)), (-.80, -.45, .12), Z, .50), 'io'), (.66, read(Hr, 560, 446, 1.80, 590), 'io'), (1.40, read(Hr, 560, 452, 1.80, 590), 'io'), (1.48, facing((.62, -.34, 1.74), n, Z, .44), 'out'), (1.52, facing((.66, -.36, 1.74), n, Z, .44), 'io'), (HIT, facing(q + n * .004, n, Z, .40), 'inn')], crush=(HIT, HIT + .4), drop=2.78, push=V((.10, -.35, .15)))
    z = [C(*me, (.17, 0, 1.58), 52, 4), C(*me, (.22, 0, 1.61), 84, -4), C(*me, (.01, 0, 1.60), 150, 3)]; print('PALM', [round(x, 3) for x in q])
    def at(t):
        p = seq(t, (1.47, base), (HIT - .02, up), (3.1, up), (3.5, base)); cup.hold(her().solve(p)); p = head(p, 16 * ss(1.8, 1.96, t) * (1 - ss(2.45, 2.6, t)))
        c = move(t, (0, F0), (.44, C(*me, tuple(fr.spot + V((-.05, 0, 1.52))), 80, -4), 'lin'), (.68, H, 'back'), (1.40, H, 'lin'), (1.48, H5, 'io'), (HIT, H5, 'lin'), (HIT + .07, z[0], 'out'), (1.90, z[0], 'lin'), (1.97, z[1], 'out'), (2.20, z[1], 'lin'), (2.27, z[2], 'out'), (2.56, z[2], 'lin'), (2.68, C(*me, (-.01, 0, 1.50), 42), 'back'), (3.15, C(*me, (-.01, 0, 1.50), 42.5), 'lin'), (3.9, C(*me, (-.09, 0, 1.52), 48), 'io')); c = shake(c, t, HIT, .03, 3)
        return p, ('neutral', dict(gaze=(1, 1))) if t < 1.46 else ('startled', dict(gaze=(2, 0) if t < 2.5 else (0, 0))) if t < 2.54 else ('sly', dict(gaze=(-1, 0), mouth=talk(t, 2.56, 3.86))), c
    return at, [f]

def s3():                                                # she is close, he is far behind; then over his shoulder, into her palm and round to her face without a cut
    ring(-10, hide=('uncle', 'friend')); mn = CROWD['man'].says(.05, 1.18, 1.18, 8); cup = Cup(); low = lambda: arm(stand(now.t), R='cup'); sip = lambda: head(arm(stand(now.t), R='sip'), pitch=-5); ear = lambda: head(arm(stand(now.t), R='sip', L='ear'), pitch=-5); q = palm(ear(), 'L'); HIT = 1.72
    A0 = C(-66, 1.12, 1.58, (.015, .62, 1.52), 32, 0); A = real(A0); rd = read(A, 608, 470, 2.3, 530); st = V((.62, 3.35, 2.10)); way = q - st; w_ = way.normalized(); m_ = V((.30, 1.55, 1.95))
    f = Flight(Paper('sensitive', 2), [(.05, mn.tongue(.05), 'io'), (.12, mn.tongue(.12, .09), 'io'), (.34, rd, 'out'), (.95, rd, 'io'), (1.22, fly(m_, (-.05, -1, -.1), .55), 'io'), (1.25, fly(st, way, .55), 'cut'), (1.36, fly(st - w_ * .2, way, .55, 12), 'io'), (HIT, fly(q, way, .5), 'inn')], fold=(.95, 1.22), crush=(HIT, HIT + .3), drop=2.35, push=V((.3, .2, .2)))
    def at(t):
        p = seq(t, (.15, low), (.6, sip), (HIT - .12, sip), (HIT - .01, ear), (2.3, ear), (2.5, low)); cup.hold(her().solve(p), 28 * ss(.4, .65, t) * (1 - ss(2.25, 2.45, t)))
        if t < 1.25: c = alive(move(t, (0, A0), (1.25, C(-66, 1.06, 1.58, (.015, .62, 1.52), 33), 'lin')), t)
        elif t < HIT: u = ease(1.25, HIT, t); c = behind(tip(f), way, mix(1.05, .80, u), mix(.34, .14, u), mix(30, 40, u), -34 * (1 - u) ** 1.3)
        else: g = behind(q, way, .80, .14, 40); d = g[0]; a0 = math.degrees(math.atan2(d.y, d.x)); c = move(t, (HIT, C(a0, d.to_2d().length, d.z, tuple(q), 40, 0)), (HIT + .13, C(a0 - 6, d.to_2d().length * .96, d.z, tuple(q), 46, 3), 'out'), (2.38, C(-74, 1.72, 1.50, (.02, 0, 1.50), 58, 0), 'back'), (3.6, C(-76, 1.66, 1.50, (.02, 0, 1.505), 60, 0), 'lin')); c = shake(c, t, HIT, .03, 4)
        return p, ('neutral', dict(lid='soft', gaze=(0, 0))) if t < 2.35 else ('sly', dict(gaze=(1, 0) if t < 2.75 else (0, 0), mouth=talk(t, 2.5, 3.1))), c
    return at, [f]

def s4():                                                # beside the plane at its own speed, then time nearly stops and the camera climbs over her
    ring(75, near=dict(aunty2=(0, -1.20)), hide=('uncle', 'friend', 'aunty')); a2 = CROWD['aunty2'].says(.12, 2.5, 1.12, 7); st = lambda: clip('being_cocky', 1); pl = lambda: plank(clip('being_cocky', 31), 24); fl = lambda: arm(pl(), L='flick')
    D = her().solve(bake(pl())); nose, lane = D['head'] @ V(FACE), D['head'] @ V(FACE) + V((0, 0, .15)); GO, NEAR, HIT = 1.20, 1.52, 2.90
    A0 = C(0, 2.02, .82, (0, -.56, 1.29), 24, 0, (0, -.52)); rd = read(real(A0), 500, 472, 1.95, 575); back = V((.16, -3.5, 1.98)); way = lane + V((0, -.42, .05)) - back
    f = Flight(Paper('married', 3), [(.08, a2.tongue(.08), 'io'), (.14, a2.tongue(.14, .09), 'io'), (.36, rd, 'out'), (.88, rd, 'io'), (1.12, fly((.1, -2.1, 2.0), way, .7), 'io'), (GO, fly(back, way, .75, 10), 'io'), (NEAR, fly(lane + V((0, -.44, .05)), way, .75, 4), 'inn'), (HIT, fly(lane + V((0, .40, -.02)), (0, 1, -.1), .75, 14), 'lin')], fold=(.88, 1.12), crush=(HIT, HIT + .2), drop=HIT + .12, push=V((0, .9, 1.6)))
    react(tilt=(1.55, 9, 15)); o0 = C(-4, 1.5, 1.35, (0, .02, 1.42), 36, -4); nz = (nose.x, nose.y - .05, nose.z)
    def at(t):
        p = seq(t, (1.34, st), (1.62, pl), (2.76, pl), (2.89, fl), (3.1, fl), (3.45, pl))
        if t < GO: c = alive(move(t, (0, A0), (GO, C(0, 1.95, .80, (0, -.56, 1.29), 24, 0, (0, -.52)), 'lin')), t)
        elif t < NEAR: n = tip(f); c = (V((.98, n.y - .34, n.z - .16)), V((0, n.y - .16, n.z - .02)), 32, -7); h_ = real(o0); k = ss(NEAR - .10, NEAR, t) ** 2.4; c = (c[0].lerp(h_[0], k), c[1].lerp(h_[1], k), mix(c[2], h_[2], k), mix(c[3], h_[3], k))
        elif t < HIT: c = move(t, (NEAR, o0), (2.02, C(-46, 1.22, 1.22, (nz[0], nz[1], nz[2] + .03), 40, -13), 'io'), (2.46, C(-112, 1.10, 1.45, (nz[0], nz[1], nz[2] + .05), 44, 6), 'lin'), (HIT, C(-172, 1.95, .80, (0, .44, 1.30), 38, 8), 'io'))
        else: c = shake(move(t, (HIT, C(-172, 1.95, .80, (0, .44, 1.30), 38, 8)), (HIT + .12, C(-174, 2.15, .74, (0, .46, 1.20), 38, 0), 'back'), (4.1, C(-176, 2.08, .74, (0, .46, 1.21), 39, 0), 'lin')), t, HIT, .03, 3)
        if GO <= t < HIT: clear_way(c, .9); a2.show(False)
        elif t >= HIT: a2.show(True)
        return p, ('neutral', dict(gaze=(0, 1))) if t < 1.34 else ('startled', dict(gaze=(0, 1 if t < 2.25 else -1))) if t < HIT else ('sly', dict(gaze=(-2, 0), mouth=talk(t, 3.15, 3.98))), c
    return at, [f]

def s5():                                                # over her shoulder at him; round to her face; the point through her own eyes; the blow from the side; the camera is knocked to the floor
    ring(-35, r=dict(uncle=1.9), hide=('aunty', 'friend')); un = CROWD['uncle'].says(.05, 1.08, 1.08, 8); HIT = 2.10; T0 = HIT - 15.8 / 30; P0 = clip('taunt_3', 31).P; m1 = V((-P0.x, -P0.y, 0)); e = clip('taunt_3', 73, m1).P; h0 = clip('headbutt', 1).P; m2 = V((e.x - h0.x, e.y - h0.y, 0)); react(hits=(HIT,))
    def body(t):                                         # the blow is where her head is fastest, picture 17 of the clip, brow first
        a = clip('taunt_3', 31 + max(0, t - .13) * 30, m1)
        if t < T0: return a
        b = clip('headbutt', 1 + (t - T0) * 30, m2); u = ss(T0, T0 + .24, t); return blend(a, b, u) if u < 1 else b
    q = spot_on(body(HIT), 'head', BROW); eye = spot_on(body(1.70), 'head', (0, -.19, .76)); A0 = C(68, 1.05, 1.80, (-.10, -1.6, 1.50), 36, 5); rd = read(real(A0), 588, 480, 2.0, 575); way = V((0, 1, -.10)); w_ = way.normalized(); near_ = V((-.16, -1.28, 1.74))
    f = Flight(Paper('understand', 1), [(.02, un.tongue(.02), 'io'), (.09, un.tongue(.09, .09), 'io'), (.30, rd, 'out'), (.85, rd, 'io'), (1.08, fly(near_, (.35, .62, .30), .62), 'io'), (1.9, fly(q - w_ * .78, way, .55), 'cut'), (HIT, fly(q, way, .55), 'lin')], fold=(.85, 1.07), crush=(HIT, HIT + .22), drop=HIT + .16, push=V((1.5, -.4, 1.5)))
    SIDE_ = (V((1.55, q.y - .42, q.z + .02)), V((0, q.y + .06, q.z - .10)), 34, 0)
    def at(t):
        p = body(t); hd = her().solve(bake(p))['head'] @ V((0, 0, .70)); un.show(t < 1.10 or 1.70 <= t < 1.90); p = shift(bake(p), V((0, 6, 0))) if 1.70 <= t < 1.90 else p      # her own head must not be in her own view
        if t < 1.10: c = alive(move(t, (0, A0), (1.10, C(68, .98, 1.78, (-.10, -1.6, 1.50), 37, 5), 'lin')), t)
        elif t < 1.70: F_ = C(-84, 1.42, 1.30, (hd.x, hd.y, hd.z - .07), 46, -8); c = move(t, (1.10, C(68, .98, 1.78, (-.10, -1.6, 1.50), 37, 5)), (1.32, F_, 'back'), (1.70, F_, 'lin'))
        elif t < 1.90:                                   # her own eyes
            u = (t - 1.70) / .20; ah = V((0, -1, -.03)).normalized(); nose = eye + ah * mix(.70, .04, u) + up3 * mix(.08, .008, u) + V((mix(-.07, -.004, u), 0, 0)); f.p.ob.matrix_world = fly(nose, eye - nose + ah * -.22 + up3 * -.03, 1.15, mix(44, 30, u)); c = (eye + V((.004 * sin(t * 90), 0, .004 * cos(t * 77))), eye + ah, 34, mix(-6, 3, u))
        elif t < HIT + .085: c = shake(SIDE_, t, HIT, .05, 5)
        else: mid_ = real(C(-60, 2.25, .85, (0, -.1, 1.35), 36, 46)); fl_ = real(C(-87, 2.62, .16, (0, -.05, 1.26), 38, -7)); c = go(SIDE_, mid_, out(HIT + .085, 2.34, t)) if t < 2.34 else go(mid_, fl_, inn(2.34, 2.56, t)); c = shake(c, t, 2.56, .03, 3)
        return p, ('firm', dict(gaze=(0, 0), brow='sly' if .6 < t else None, mouth=talk(t, 1.16, 1.74))) if t < 2.0 else ('blink', {}) if t < 2.3 else ('sly', dict(gaze=(0, -1))), c
    return at, [f]

def s6():                                                # from the floor behind her; the same kick from the side, from above and into the lens; she lands, flicks her collar, answers
    ring(-150, r=dict(colleague=2.8, man=2.9), hide=('uncle', 'girl')); co = CROWD['colleague'].says(.05, 1.32, 1.16, 8); react(hits=(1.70, 2.12)); st = lambda t: head(stand(t), -2, -16 * ss(.1, .4, t)); LAND = 2.66
    def body(t):
        if t < 1.3: return blend(st(t), clip('flying_kick', 1), ss(1.08, 1.3, t))
        return clip('flying_kick', 1 + (t - 1.3) * 30 if t < 1.70 else 13 + (t - 1.70) * 2)
    D = her().solve(bake(body(1.70))); a = her().rest['footL'].translation; sole = D['footL'] @ V((a.x, a.y - .05, FLOOR)); n = D['footL'].to_3x3() @ V((0, 0, -1)); toes = D['footL'].to_3x3() @ V((0, -1, 0)); side = n.cross(up3).normalized()
    A0 = C(125, 1.55, .20, (.225, -1.50, 1.58), 29, -5); A = real(A0); R0 = read(A, 622, 478, 3.0, 510); ym = (body(1.70).P.y + sole.y) / 2
    f = Flight(Paper('salary', nose=False), [(.02, co.tongue(.02), 'io'), (.09, co.tongue(.09, .09), 'io'), (.34, R0, 'out'), (1.05, R0, 'io'), (1.28, facing(sole + n * .95 + V((0, 0, .15)), n, toes, .85), 'io'), (1.70, facing(sole + n * .004, n, toes, .85), 'inn')], crush=(1.7, 2.1), drop=1.80, push=V((0, -3.2, 1.2)))
    warp = lambda t: t if t < 1.92 else 1.50 + (t - 1.92) if t < 2.26 else 1.50 + (t - 2.26)
    end = clip('flying_kick', 31); hp0 = clip('taunt_3', 8); gx, gy = end.P.x, end.P.y; up_ = lambda: lean(arm(clip('taunt_3', 8, V((gx - hp0.P.x, gy - hp0.P.y, 0))), L='hip'), 3 * sin(now.t * 1.1), -4, -3); col = lambda: arm(up_(), R='collar'); fl = lambda: arm(up_(), R='flicked'); G = lambda a, r, h, z, lens, roll=0, dx=0: C(a, r, h, (gx + dx, gy, z), lens, roll, (gx, gy))
    def at(t):
        if t >= LAND:
            f.p.ob.hide_render = True; fr_ = 19 + (t - LAND) * 30
            p = clip('flying_kick', min(fr_, 31)) if t < LAND + .5 else seq(t, (LAND + .5, lambda: clip('flying_kick', 31)), (3.42, col), (3.50, col), (3.60, fl), (4.4, fl))
            c = shake(move(t, (LAND, G(-74, 2.6, .34, 1.0, 30, 9)), (LAND + .42, G(-80, 2.4, .42, .95, 32, 3), 'lin'), (LAND + .5, G(-80, 2.38, .43, .96, 32, 3), 'lin'), (3.45, G(-92, 2.15, 1.22, 1.32, 46, 0), 'back'), (4.4, G(-92, 2.05, 1.22, 1.33, 47, 0), 'lin')), t, LAND + .28, .035, 2)
            clear_way(c, 1.7); return p, ('firm', dict(gaze=(0, 0))) if t < 3.2 else ('sly', dict(gaze=(0, 0), mouth=talk(t, 3.28, 4.38))), c
        u = warp(t); p = body(u); y = p.P.y; f.p.ob.hide_render = False
        if t < 1.28: c = alive(move(t, (0, A0), (1.28, C(125, 1.47, .18, (.225, -1.50, 1.58), 30, -5), 'lin')), t)
        elif t < 1.92: k = ease(1.28, 1.7, t); c = shake((V((2.8, mix(y - .05, ym + .12, k), .95)), V((0, mix(y - .10, ym + .07, k), 1.20)), 27, 7 * k), t, 1.7, .07, 5)
        elif t < 2.26: c = shake((V((.25, -1.0, 5.6)), V((0, -1.02, .8)), 40, 90 + 20 * ease(1.92, 2.26, t)), u, 1.7, .06, 5)
        else:                                            # the sheet slides across, and her sole punches it at us
            k = ease(1.56, 1.70, u); hit = out(1.70, 1.86, u); f.p.ob.matrix_world = f.p.ob.matrix_world if u > 9 else facing(sole + n * mix(mix(.34, .02, k), -.10, hit) + side * mix(.50, 0, k), n, toes, mix(.62, .50, hit)); c = shake((sole + n * mix(1.05, .60, ease(1.50, 1.74, u)), sole + V((0, 0, .02)), 22, mix(-14, 0, ease(1.50, 1.70, u))), u, 1.7, .05, 6)
        if t >= 1.28: clear_way(c); co.show(co.shown and t < 2.26)
        return p, ('firm', dict(gaze=(0, 1) if u < 1.3 else (0, 0), mouth='talk3' if 1.5 < u < 1.85 else None)), c, min(u, 1.795) if t >= 2.26 else u
    return at, [f]

def s7():                                                # two people disagree across her; then one full turn on the spot: left, behind, right, and the last one from the front, late
    ring(0, near=dict(man=(-.40, .34), girl=(.42, .36)), hide=('uncle', 'aunty')); F = []; A0 = C(-90, 1.98, 1.46, (0, 0, 1.47), 38); A = real(A0); HITS = (1.90, 2.12, 2.34, 2.70)
    L_, R_ = CROWD['man'], CROWD['girl']; w = {L_: ((.05, .55), (.68, 1.16)), R_: ((.35, .93), (.98, 1.56))}
    for e, ((a, b), (c_, d)) in w.items():
        i1, i2 = e.says(a, b, bend=5).act, e.says(c_, d, bend=5).act; e.act = (lambda i1, i2, b: lambda t: i1(t) if t < b + .03 else i2(t))(i1, i2, b)
    react(hits=HITS); st = lambda: stand(now.t); acts = (lambda: lean(arm(stand(now.t), R='side', L='hip'), 0, 3), lambda: lean(arm(stand(now.t), R='hip', L='stop'), 0, 3), lambda: lean(arm(stand(now.t), R='side', L='hip'), 0, 3), lambda: lean(arm(stand(now.t), R='hip', L='lens'), 0, 5)); hands = 'RLRL'; ang = (-90, -180, -270, -360); start_ = (V((-.62, -.25, 1.15)), V((.55, .9, 1.0)), V((.62, -.25, 1.15)), V((.42, -2.3, .55)))
    def turned(t): return -90 * sum(ss(h - .14, h - .02, t) for h in HITS)
    for i, (word, t0, px, py, e) in enumerate((('loud', .05, 252, 398, L_), ('quiet', .35, 686, 398, R_), ('thin', .65, 252, 600, L_), ('healthy', .95, 686, 600, R_))):
        q = palm(spin(acts[i](), ang[i]), hands[i]); o = q + start_[i]; way = q - o; w_ = way.normalized(); m = read(A, px, py, 1.55, 335); h = HITS[i]
        F.append(Flight(Paper(word, 1 + i % 3), [(t0, e.tongue(t0), 'io'), (t0 + .14, m, 'out'), (1.50, m, 'io'), (1.72, fly(o, way, .72), 'io'), (h - .24, fly(o - w_ * .06, way, .72, 12 * (-1) ** i), 'io'), (h - .17, fly(o - w_ * .14, way, .72, 12 * (-1) ** i), 'io'), (h, fly(q, way, .72), 'inn')], fold=(1.48, 1.66), crush=(h, h + .14), drop=h + .06, push=V((start_[i].x * 1.6, start_[i].y * .5 - .3, 1.1))))
    def at(t):
        h = HITS; p = seq(t, (1.72, st), (h[0], acts[0]), (h[0] + .07, acts[0]), (h[1], acts[1]), (h[1] + .07, acts[1]), (h[2], acts[2]), (h[2] + .14, acts[2]), (h[3], acts[3]), (3.3, acts[3])); p = spin(p, turned(t))
        c = move(t, (0, A0), (1.50, C(-90, 1.92, 1.46, (0, 0, 1.47), 38), 'lin'), (1.72, C(-97, 2.50, 1.22, (0, 0, 1.45), 34, -4), 'back'), (2.56, C(-84, 2.40, 1.22, (0, 0, 1.45), 34, 3), 'lin'), (h[3], C(-84, 2.35, 1.22, (0, 0, 1.46), 35, 2), 'lin'), (h[3] + .12, C(-86, 1.75, 1.32, (.02, 0, 1.52), 40, 0), 'out'), (3.3, C(-86, 1.68, 1.32, (.02, 0, 1.525), 41, 0), 'lin'))
        for x in h: c = shake(c, t, x, .03, 3) if x <= t < x + .22 or x == h[3] else c
        for e in (L_, R_): e.show(t < 1.58)
        return p, ('neutral', dict(gaze=(-1, 0) if t < .33 or .62 < t < .93 else (1, 0))) if t < 1.6 else ('firm', dict(gaze=(0, 0))) if t < 2.9 else ('sly', dict(gaze=(0, 0))), c
    return at, F

def s8():                                                # from above they close in like a clock; her palm fills the lens and everything stops; we walk through the stopped planes
    ring(0); st = lambda: arm(stand(now.t), R='low'); up = lambda: arm(stand(now.t * .5), R='lens'); pv = lambda: arm(stand(now.t * .5), R='pov'); eye = spot_on(stand(), 'head', (0, -.175, .745)); F = []; STOP, SEEN = 1.52, 1.75; names = list(CROWD)
    for i, e in enumerate(CROWD.values()):
        if e.name != 'friend': e.says(.02 + .03 * i, .80, .74, 10)
    face_ = V((0, -.06, 1.60)); goals = [(-.27, -.26, .17), (.27, -.24, .19), (-.34, -.14, -.10), (.34, -.16, -.05), (-.13, -.32, .33), (.16, -.30, .35), (-.10, -.40, -.26), (.24, -.34, -.24), (-.62, .2, .12), (.62, .25, .16), (-.5, .5, .32), (.5, .5, .02), (0, .6, .36), (-.72, -.3, .28), (.72, -.25, .32), (.02, .55, -.1)]
    for i in range(16):                                  # one from every mouth, one from behind each of them
        e = CROWD[names[i % 8]]; mate = e.name == 'friend'; a = math.atan2(e.spot.y, e.spot.x) + (0 if i < 8 and not mate else R(21 if i >= 8 else 9)); d = V((cos(a), sin(a), 0)); far = i >= 8 or mate;      # nothing comes from the friend
        t0 = .04 + .02 * (i % 8) + .08 * far; m = e.mouth(t0) if not far else d * 2.9 + up3 * 1.6
        rd = facing(d * (1.60 if not far else 2.15) + up3 * 1.85, up3, -d, 1.0); goal = face_ + V(goals[i]); way = face_ - goal; w_ = way.normalized(); b = goal - w_ * 1.3; sc = .44 if not far else .40; big = fly(d * 1.45 + up3 * 1.8, -d, 1.15)
        F.append(Flight(Paper(('loud', 'quiet', 'thin', 'healthy')[i] if i < 4 else None, 1 + i % 3), [(t0, facing(m, up3, -d, .05), 'io'), (t0 + .20, rd, 'out'), (.42, rd, 'io'), (.66, big, 'io'), (.76, fly(d * 1.58 + up3 * 1.8, -d, 1.15, 8), 'io'), (.98, fly(d * .55 + up3 * 1.75, -d, 1.0), 'inn'), (.99, fly(b, way, sc, 20), 'cut'), (STOP, fly(goal, way, sc, 20 * (i % 3 - 1)), 'inn')], fold=(.42, .66), crush=(2.62 + .025 * (i % 5), 2.9), drop=2.70 + .025 * (i % 5), push=V((goals[i][0] * .8, goals[i][1] * .5, .5))))
    OUTS = [(-11, 10), (11, 13), (-14, -9), (13, -7), (0, 24), (2, -24), (-20, 27), (20, 30)]      # where they come from, in degrees off the middle of what she sees
    def at(t):
        p = seq(t, (STOP - .13, st), (STOP, pv), (SEEN, pv)) if t < SEEN else seq(t, (SEEN, up), (3.1, up), (3.5, st))
        if .98 <= t < SEEN:                              # through her own eyes: every point aimed at us, then her palm
            u = min(1, (t - .98) / (STOP - .98)) ** 1.25
            for i, (yaw, pit) in enumerate(OUTS): d = rot(yaw, 'Z') @ rot(pit, 'X') @ V((0, -1, 0)); d.z = sin(R(pit)); nose = eye + d * mix(2.3 + .2 * (i % 3), .50 + .10 * (i % 4), u); F[i].p.ob.matrix_world = fly(nose, eye - nose + up3 * -.05, 1.25, 24 * (i % 3 - 1) + 40 * (1 - u))
            for f in F[len(OUTS):]: f.p.ob.matrix_world = T((0, 0, -9))
        if t < .98: u = ease(0, .98, t); c = (V((0, -.30, mix(6.6, 5.6, u))), V((0, -.02, 0)), 21, -8 + 46 * u ** 1.3)
        elif t < SEEN: c = shake((eye + V((.003 * sin(t * 90), 0, .003 * cos(t * 77))) * (t < STOP), eye + V((0, -1, 0)), 22, 0), t, STOP, .012, 2); c = (eye + V((.003 * sin(t * 90), 0, .003 * cos(t * 77))) * (t < STOP), c[1], c[2], c[3])
        else: c = alive(move(t, (SEEN, C(-93, 1.24, 1.40, (-.02, 0, 1.555), 30, 0)), (2.58, C(-64, 1.62, 1.38, (-.04, 0, 1.53), 34, 0), 'io'), (3.7, C(-60, 1.72, 1.38, (-.03, 0, 1.51), 36, 0), 'out')), t, .6)
        return p, ('firm', dict(gaze=(0, 0), mouth=talk(t, 1.85, 2.38))) if t < 2.62 else ('sly', dict(gaze=(1, 0))), c
    return at, F

def s9():                                                # the one she doesn't stop: a friend's. It hits, it falls, she catches it herself and throws it back, and wipes her cheek
    A_, B_, C_ = 1.70, 3.15, 5.20; HIT, SNAP, GRIP, GO, CAUGHT = 2.332, 4.50, 4.67, 5.55, 5.85; SAY = (HIT + .15, 3.20); TEAL = (.85, -.70)
    ring(0, near=dict(friend=TEAL), hide=()); litter(*FLOORED); fr = CROWD['friend']; fr.says(-.30, 2.10, 1.66, 8); talks = fr.act; home_ = {n: (e.spot.copy(), e.root.copy()) for n, e in CROWD.items()}
    front = dict(aunty=(-.24, -2.30), uncle=(.28, -2.38), girl=(-.44, -2.62), boy=(.74, -2.50))      # the row that ducks in front of us
    def stand_at(e, xy): e.spot = V((*xy, 0)); e.root = T(e.spot) @ M.Rotation(math.atan2(-xy[1], -xy[0]) + pi / 2, 4, 'Z'); e.arm.matrix_world = e.root
    def duck(e):
        def act(t):
            p, face, kw = e.idle(t); d = .03 * (e.seed % 3); k = ss(5.35 + d, 5.51 + d, t) * (1 - (.62 if e.name in ('man', 'colleague') else 0) * ss(7.10 + d * 3, 7.50 + d * 3, t))
            if k: p = lean(p, 0, 30 * k); p.P = p.P + V((0, .05 * k, -.44 * k)); face, kw = 'startled', dict(gaze=(0, 0))
            return p, face, kw
        e.act = act
    for e in CROWD.values():
        if e is not fr: duck(e)
    def act(t):
        if t < B_: return talks(t)
        k = ss(CAUGHT - .16, CAUGHT - .02, t); b = lambda: stand(t * .7 + fr.seed); p = blend(bake(b()), bake(arm(b(), R='catch', L='catch')), k); hit = ss(CAUGHT, CAUGHT + .05, t) * (1 - ss(CAUGHT + .1, CAUGHT + .35, t))
        return head(lean(p, 0, -5 * hit), 0, 16 * ss(CAUGHT + .12, CAUGHT + .28, t)), 'startled' if t < CAUGHT + .5 else 'neutral', dict(gaze=(0, 0) if t < CAUGHT + .12 else (0, -2))
    fr.act = act; pf = act(CAUGHT + .3)[0]; Df = fr.solve(bake(pf)); hr = lambda s_: Df['hand' + s_] @ (fr.rest['hand' + s_].translation + V((0, 0, -.075))); lap = fr.root @ ((hr('R') + hr('L')) / 2 + V((0, -.02, .02)))
    A0 = C(-97, 2.45, 1.50, (.45, -.25, 1.50), 31); A1 = C(-97, 2.38, 1.50, (.43, -.22, 1.50), 31); rd = read(real(A0), 440, 470, 1.95, 560)
    B0 = C(-80, 1.02, 1.55, (.07, 0, 1.55), 38); B1 = C(-80, .90, 1.56, (.05, 0, 1.565), 41); D0 = C(-86, 1.36, 1.15, (.09, 0, 1.47), 28, -2); D1 = C(-86, 1.16, 1.16, (.07, 0, 1.45), 28, -2)
    E0 = C(-88, 4.05, 1.64, (.22, 0, 1.38), 39); E1 = C(-86, 3.85, 1.66, (.40, -.2, 1.42), 47); G0 = C(-80, .98, 1.56, (.01, 0, 1.585), 44, 2); G1 = C(-79, .88, 1.56, (.01, 0, 1.59), 44, 2)
    st = lambda: stand(now.t); stunned = lambda: stand(HIT + (now.t - HIT) * .25); base = lambda: seq(now.t, (HIT - .23, st), (HIT + .04, lambda: arm(st(), L='late')), (HIT + .34, lambda: arm(stunned(), L='late')), (B_ - .06, stunned), (4.31, stunned), (SNAP, lambda: lean(arm(stunned(), R='reach'), 24, 6, 3)), (SNAP + .09, lambda: lean(arm(stunned(), R='drag'), 27, 8, 4)), (GRIP + .1, lambda: arm(stunned(), R='squeeze')), (C_, lambda: arm(stunned(), R='squeeze')), (5.39, lambda: lean(arm(st(), R='windup'), -20, -9, -4)), (5.45, lambda: lean(arm(st(), R='windup'), -20, -9, -4)), (GO, lambda: lean(arm(st(), R='toss'), 10, 4)), (5.95, lambda: lean(arm(st(), R='toss'), 10, 4)), (6.25, st), (6.41, st), (6.59, lambda: arm(st(), L='wipe0')), (6.65, lambda: arm(st(), L='wipe0')), (7.09, lambda: arm(st(), L='wipe1')), (7.23, lambda: arm(st(), L='wipe1')), (7.70, lambda: arm(stand(now.t * .6), R='cross', L='under')))
    def body(t):
        was = now.t; now.t = t; p = bake(base()); k = out(HIT + .05, HIT + .14, t); back_ = 1 - ss(3.65, 4.10, t); e_ = k * back_
        yaw = -14 * (1 - ss(.15, .45, t)) + (27 if t < A_ else 15) * ss(.15, .45, t) * (1 - k); p = lean(p, -15 * e_, -10 * e_, -4 * e_)
        p = head(p, yaw - 36 * e_ * (1 - .72 * ss(HIT + .16, HIT + .38, t)) + 15 * ss(3.93, 4.17, t) * (1 - ss(6.05, 6.25, t)) + 9 * ss(6.25, 6.35, t), -6 * e_ + 12 * ss(3.55, 3.78, t) * (1 - ss(3.93, 4.17, t)) - 4 * ss(6.25, 6.45, t), 9 * e_ + 4 * ss(6.35, 6.65, t)); now.t = was; return p
    # the sore spot on her left cheek, found on the paper of her face
    D = P.her.solve(body(0)); P.her.swing(D, None); P.her.put(D); bpy.context.view_layer.update(); D = P.her.D; turn = D['head'].to_3x3(); hidden = [o for e in CROWD.values() for o in e.parts]; ok, loc, nor, *_ = SC.ray_cast(bpy.context.evaluated_depsgraph_get(), D['head'] @ V((.050, -.26, .703)), turn @ V((0, 1, 0))); inv = D['head'].inverted(); ck = inv @ loc if ok else V((.050, -.07, .703)); cn = (turn.inverted() @ nor).normalized() if ok else V((.5, -.85, 0)); print('CHEEK', ok, [round(x, 3) for x in ck], _[1].name if ok else '')
    if cn.y > 0: cn = -cn
    u_ = Z.cross(cn).normalized(); v_ = cn.cross(u_); vs, fs = [], []; sheets.MATS['sore'] = simple('flat sore', '#8e2f27')
    for cx, L_ in ((-.010, .026), (.002, .036), (.013, .021)):
        d = (u_ * .55 + v_ * .83); w = d.cross(cn) * .0023; m_ = ck + u_ * cx + cn * .0022; n_ = len(vs); vs += [tuple(m_ - d * L_ / 2), tuple(m_ + w), tuple(m_ + d * L_ / 2), tuple(m_ - w)]; fs.append((n_, n_ + 1, n_ + 2, n_ + 3))
    sore = sheets.sheet('sore', vs, fs, 'sore'); cheek = lambda p: P.her.solve(p)['head'] @ (ck + cn * .004)
    q = cheek(body(HIT)); o = V((.82, -.72, 1.70)); way = q - o; w_ = way.normalized(); SC_ = .42; f = Flight(Paper('changed', 1), [(.02, fr.tongue(.02), 'io'), (.09, fr.tongue(.09, .09), 'io'), (.36, rd, 'out'), (1.42, rd, 'io'), (1.64, fly((.62, -.62, 1.84), (-.62, .5, -.1), .50), 'io'), (A_, fly(V((.70, -.68, 1.84)), (-.62, .5, -.1), .50), 'io'), (HIT - .36, fly(V((.70, -.68, 1.84)), (-.62, .5, -.1), .50), 'io'), (HIT - .35, fly(q - w_ * .72, way, SC_, 20), 'cut'), (HIT, fly(q, way, SC_, 8), 'lin')], fold=(1.42, 1.62))
    stuck = lambda t: fly(cheek(body(t)), way, SC_, 8); hand_ = lambda t: palm(body(t), 'R'); h = f.p.heart; free = stuck(HIT + .09); away = free.translation.copy(); rest_ = free.to_quaternion(); grab = hand_(SNAP)
    def tumble(t):                                       # from her cheek down to her hand, slower than real
        u = (t - HIT - .09) / (SNAP - HIT - .09); a = V(q) + V((.13, -.10, .03)); b = grab; h_ = a.z - b.z; c_ = 1.27 * h_; x = a.lerp(b, u); x.x = a.x + (b.x - a.x) * u ** 2 + .02 * sin(pi * u); x.z = a.z + c_ * u - (c_ + h_) * u * u; x.y += .05 * sin(pi * u)      # up a little, then falling faster and faster: it never hangs still
        k = ss(0, .12, u); return T(away.lerp(x, k)) @ M.Rotation(-235 * pi / 180 * u, 4, V((.75, .25, .6)).normalized()) @ rest_.to_matrix().to_4x4() @ M.Scale(SC_, 4)
    ball = lambda c_, spin_=0, k=.44: T(c_) @ M.Rotation(spin_, 4, V((.4, 1, .3)).normalized()) @ M.Scale(k, 4) @ T(-h)
    def at(t):
        p = body(t); D = P.her.solve(p); sore.matrix_world = D['head'] @ M(); sore.hide_render = not HIT <= t < 6.87; L_ = f.p.last
        for n, e in CROWD.items():
            if n in front: stand_at(e, front[n]) if C_ <= t < 6.31 else (setattr(e, 'spot', home_[n][0]), setattr(e, 'root', home_[n][1]), setattr(e.arm, 'matrix_world', home_[n][1]))
            e.show(n != 'colleague' or not C_ <= t < 6.31)
        if HIT <= t < HIT + .09: f.p.draw(stuck(t), L_ * .30 * ss(HIT - .02, HIT + .06, t), fold=4)
        elif t >= HIT + .09:
            if t < GRIP: f.p.draw(tumble(min(t, SNAP)) if t < SNAP else T(hand_(t) - grab) @ tumble(SNAP), L_ * .30, fold=4)
            elif t < GO: k = ease(GRIP, GRIP + .16, t); f.p.draw(between(T(hand_(t) - grab) @ tumble(SNAP), ball(hand_(t)), k) @ T(h) @ M.Scale(1 - .5 * sin(pi * k), 4) @ T(-h), L_ * (.30 + .70 * k), fold=4 * (1 - k) if k < 1 else 0); o_ = f.p.ob; mid_ = sum((v.co for v in o_.data.vertices), V()) / len(o_.data.vertices); o_.matrix_world = T((hand_(t) - o_.matrix_world @ mid_) * min(1, k * 4)) @ o_.matrix_world      # it stays in her fist while it is crushed
            else: k = min(1, (t - GO) / (CAUGHT - GO)); a = hand_(GO); x = a.lerp(lap, k); x.z += .30 * 4 * k * (1 - k); f.p.draw(ball(x, 9 * k), L_)
        face = ('sly', dict(gaze=(-1, 0))) if t < .18 else ('neutral', dict(gaze=(1, 0))) if t < .32 else ('smile', dict(gaze=(1, 0))) if t < .66 else ('startled', dict(gaze=(1, 0))) if t < .95 else ('startled', dict(gaze=(1, 0), mouth='talk2')) if t < HIT else ('hurt', dict(gaze=(0, -1), lid='shut')) if t < HIT + .17 else ('hurt', dict(gaze=(1, 0), lid='wide', mouth=('talk1' if t < SAY[0] + .17 else 'um' if t < SAY[0] + .42 else 'talk1') if SAY[0] <= t < SAY[1] else None)) if t < 3.50 else ('hurt', dict(gaze=(1 if t < 3.70 else 0, -2))) if t < 3.97 else ('neutral', dict(gaze=(1, 0))) if t < 4.21 else ('neutral', dict(gaze=(1, 0), brow='sly')) if t < GRIP else ('firm', dict(gaze=(1, 0), brow='sly')) if t < 6.25 else ('sly', dict(gaze=(1, 0), brow='sly'))
        if t < A_: c = alive(move(t, (0, A0), (A_, A1, 'lin')), t, .5); clear_way(c, .8); fr.show(True)
        elif t < B_:
            c = move(t, (A_, B0), (HIT - .1, B1, 'io'), (HIT + .05, B1, 'lin'), (HIT + .12, B0, 'lin')); k = out(HIT + .05, HIT + .13, t) * (1 - .6 * ss(HIT + .1, B_, t)); c = shake((c[0] + V((-.10, -.05, .01)) * k, c[1] + V((-.03, 0, 0)) * k, c[2], c[3] - 4 * k), t, HIT, .035, 4); clear_way(c, .8); fr.show(False)
        elif t < C_: c = shake(move(t, (B_, D0), (C_, D1, 'io')), t, SNAP, .015, 1.5); clear_way(c, .8); fr.show(False)
        else: c = shake(move(t, (C_, E0), (5.59, E0, 'io'), (5.91, E1, 'io'), (6.15, E1, 'lin'), (6.39, G0, 'back'), (7.95, G1, 'lin')), t, CAUGHT, .008, .6); clear_back(c) if t < 6.31 else clear_way(c, .8); fr.show(t < 6.35)
        return p, face, c
    return at, [f]

FLOORED = [(-.62, -.35, .8), (.60, -.30, .75), (-.30, -.85, .8), (.42, -1.0, .8), (-.95, .25, .8), (.95, .35, .8), (-.05, .55, .75), (.05, -1.45, .8), (-1.1, -.9, .8), (1.15, -.7, .75), (.75, -1.55, .8), (-.7, -1.5, .75), (.3, .9, .8), (-.55, .8, .75)]
MORE = [(.98, -.28, .8), (-.95, -.62, .75), (-1.28, -.15, .8), (.30, -.62, .7), (-.28, -.48, .7), (.82, -.98, .8), (-.52, -1.18, .75), (1.30, .12, .75), (-.98, .78, .8), (.72, .78, .75), (-.18, 1.12, .8), (1.02, .92, .75), (-1.42, .42, .75), (.34, .42, .7)]
PAIRS = (('aunty2', 'aunty', 1, -113, 7.55), ('colleague', 'girl', 0, 62, 7.35), ('boy', 'man', 0, 140, 7.70)); ALONE = (('friend', -47, 1.42, 24, 6.75), ('uncle', -17, 1.22, 46, 6.9))      # who stands with whom, which one talks, where, when they start; and the two who only look down
def gossip(t0):
    """Nobody can look at her. They step back with their eyes on the floor, and then, two by two, start again behind her back. Hands stay down."""
    for o, a in BACK: o.hide_render = abs((a + 80 + 180) % 360 - 180) < 62      # nobody stands right under the camera
    litter((-.42, -1.98, .8), (.38, -2.05, .8), (.02, -1.80, .75), (-.85, -1.90, .75), (.92, -1.95, .8), (-.12, -2.45, .8), (.62, -2.55, .75), (-.68, -2.50, .8), (.25, -2.95, .8), (-.30, -3.05, .75))
    def backing(e, p, t, t1, turned, c, far=.34):       # two steps back, one foot after the other; turned = how far the body has turned since
        g = [ss(t1 + .22 * i, t1 + .22 * i + .24, t) for i in range(4)]; up = lambda i: .05 * sin(pi * g[i]); foot = dict(R=(.5 * g[0] + .5 * g[2], up(0) + up(2)), L=(.5 * g[1] + .5 * g[3], up(1) + up(3))); k = sum(g) / 4
        e.root = T(e.spot + c * far * k) @ M.Rotation(turned, 4, 'Z'); e.arm.matrix_world = e.root; local = M.Rotation(-turned, 3, 'Z') @ c
        for s_ in 'RL': p.leg[s_]['at'] = p.leg[s_]['at'] + local * far * (foot[s_][0] - k) + V((0, 0, foot[s_][1]))
        return p
    for a_, b_, who, ang, t1 in PAIRS:
        for e, side in ((CROWD[a_], -1), (CROWD[b_], 1)):
            c = V((cos(R(ang)), sin(R(ang)), 0)); q = c * 1.50 + V((-c.y, c.x, 0)) * .29 * side; e.place(0, near=(q.x, q.y)); at0 = math.atan2(-q.y, -q.x) + pi / 2; go_ = t1 - 1.35 + .09 * (e.seed % 3)
            def act(t, e=e, side=side, t1=t1, at0=at0, c=c, go_=go_, told=(side > 0) != bool(who)):
                k = ss(t1 - .1, t1 + .3, t); down = ss(go_ - .25, go_ + .05, t); b = bake(stand(t * .7 + e.seed * 1.3)); p = backing(e, b, t, go_, at0 - side * R(50) * k, c); bob = 3 * sin(t * 7 + e.seed) * k
                p = head(lean(p, 0, 4 * down + 7 * k), 0, 17 * down - 5 * k + bob, -side * 9 * k); m = ('talk3', 'talk1', 'talk2', 'um', 'talk1')[int(t * 9 + e.seed) % 5]
                return p, 'neutral' if not down else 'worried' if k < .5 or told else 'sly', dict(gaze=(side * 2, 0) if k > .5 else (0, -2 if down > .5 else 0), mouth=None if k < .5 or (told and (t + e.seed) % 1.1 < .7) else m)
            e.act = act
    for n, ang, far, turn, go_ in ALONE:
        e = CROWD[n]; c = V((cos(R(ang)), sin(R(ang)), 0)); e.place(0, near=(c.x * far, c.y * far)); at0 = math.atan2(-c.y, -c.x) + pi / 2
        def act(t, e=e, at0=at0, c=c, go_=go_, turn=turn):
            down = ss(go_ - .3, go_, t); b = bake(stand(t * .5 + e.seed * 1.3)); p = backing(e, b, t, go_, at0 + R(turn) * ss(go_ + .1, go_ + .8, t), c, .26); return head(lean(p, 0, 7 * down), 0, 22 * down), 'worried' if down else 'neutral', dict(gaze=(0, -2 if down > .5 else 0))
        e.act = act

def add_wink(a):
    """A wink with the whole side of the face. The eye on the window side (x < 0) gets its own closed lid: rounded, level with the face at its edges, with a curved lash line that ends slightly up.
    That brow comes down and that corner of the mouth goes up. Nothing is drawn under the eye: the user didn't like a line there."""
    import numpy as np
    pick = lambda g, n: [o for m, o in a.swaps[g] if m == n]; skin = next(o for o in a.parts if o.name.split('.')[0] == 'face').material_slots[0].material
    white = next(o for o in a.parts if o.type == 'MESH' and o.name.split('.')[0] == 'eye' and sum(v.co.x for v in o.data.vertices) < 0)
    # where the eye lies on the face, read from the white of the eye
    w, top = .0235, .0128; flat = [(-w, -.003), (-w * .55, top * .72), (0, top), (w * .55, top * .82), (w, .0010), (w * .55, -.0082), (0, -.0104), (-w * .6, -.0082)]
    fit = np.linalg.lstsq(np.array([(1, x, y) for x, y in flat]), np.array([tuple(v.co) for v in white.data.vertices[:8]]), rcond=None); o0, r_, u_ = (V(x) for x in fit[0]); n_ = r_.cross(u_); n_ = (n_ if n_.y < 0 else -n_).normalized() * r_.length; o0 = o0 - n_ * .0004; print('EYE fit', fit[1].max() if len(fit[1]) else fit[1])
    at = lambda q, l: o0 + r_ * q[0] + u_ * q[1] + n_ * l
    def keep_it(o, group, name): o.hide_render = o.hide_viewport = True; a.swaps[group].append((name, o)); a.parts.append(o)
    def part(like, rows, mat, name, smooth=False):       # rows of points, joined by facets, hung on the head like the piece it replaces
        k = len(rows[0]); vs = [tuple(p_) for row in rows for p_ in row]; fs = [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(len(rows) - 1) for i in range(k - 1)]
        was = sheets.MATS.get('wink part'); sheets.MATS['wink part'] = mat; t = sheets.sheet(name, vs, fs, 'wink part'); q = like.copy(); q.data = t.data; bpy.data.objects.remove(t); q.name = name; bpy.context.scene.collection.objects.link(q)
        if sum((f.normal.dot(n_) * f.area for f in q.data.polygons)) < 0: q.data.flip_normals()
        for f in q.data.polygons: f.use_smooth = smooth
        for s_ in q.material_slots: s_.material = mat
        return q
    def half(o, group, new, keep_, f=None):
        q = o.copy(); q.data = o.data.copy(); q.name = f'{group} {new}'; bpy.context.scene.collection.objects.link(q); b = bmesh.new(); b.from_mesh(q.data); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.x * keep_ < 0], context='VERTS'); b.to_mesh(q.data); b.free()
        if f: [setattr(v, 'co', f(v.co)) for v in q.data.vertices]
        keep_it(q, group, new)
    shut, soft, closing = pick('lid', 'shut')[0], pick('lid', 'soft')[0], pick('lid', 'half')[0]; black = next(s_.material for s_ in shut.material_slots if 'black' in s_.material.name)
    N_ = 13; S_ = [i / (N_ - 1) for i in range(N_)]; hump = lambda s_, k=1: sin(pi * s_) ** k; A, B = (-w * 1.04, -.0022), (w * 1.10, .0016)
    line = lambda s_: (mix(A[0], B[0], s_), mix(A[1], B[1], s_) - .0092 * hump(s_, .85)); brim = lambda s_: (mix(A[0], B[0], s_) * (1 + .02 * hump(s_)), mix(A[1], B[1], s_) + .0125 * hump(s_, .70)); mid = lambda s_, k: tuple(mix(x, y, k) for x, y in zip(line(s_), brim(s_)))
    keep_it(part(shut, [[at(brim(s_), .0001) for s_ in S_], [at(mid(s_, .68), .0022 * hump(s_, .6) + .0002) for s_ in S_], [at(mid(s_, .34), .0034 * hump(s_, .6) + .0002) for s_ in S_], [at(line(s_), .0026 * hump(s_, .6) + .0002) for s_ in S_]], skin, 'wink lid', True), 'lid', 'wink')
    fat = lambda s_: .0010 + .0034 * ss(0, .75, s_); tip_ = (w * 1.30, .0066); up_ = [line(s_) for s_ in S_] + [(w * 1.19, .0040), tip_]; lo_ = [(x, y - f_) for (x, y), f_ in zip(up_, [fat(s_) for s_ in S_] + [.0026, .0002])]
    keep_it(part(shut, [[at(q, .0046) for q in up_], [at(q, .0044) for q in lo_]], black, 'wink lash'), 'lid', 'wink')
    half(soft, 'lid', 'wink', 1); half(soft, 'lid', 'winkhalf', 1); half(closing, 'lid', 'winkhalf', -1)
    half(pick('brow', 'firm')[0], 'brow', 'wink', -1, lambda c: c - u_ * .0058); half(pick('brow', 'raised')[0], 'brow', 'wink', 1); half(pick('gaze', '0,0')[0], 'gaze', 'wink', 1)
    for o in pick('mouth', 'smile'):                     # the same smile, one corner pulled up
        q = o.copy(); q.data = o.data.copy(); q.name = 'mouth wink'; bpy.context.scene.collection.objects.link(q); keep_it(q, 'mouth', 'wink')
        for v in q.data.vertices: k = min(1.15, max(0, (-v.co.x + .004) / .037)) ** 1.25; v.co.z += .0135 * k; v.co.x -= .0030 * k; v.co.y -= .0016 * k
    face = a.face
    def winking(name, **kw):
        face(name, **kw); on = kw.get('lid') == 'wink'; white.hide_render = white.hide_viewport = on
        if on: a.swap('gaze', 'wink')
    a.face = winking

def s10():                                               # from above down to her; the aunty starts again; two words; it goes back where it came from
    ring(0, r={n: 2.55 for n in RING}, near=dict(aunty=(-.74, -.04)), hide=('uncle',)); au = CROWD['aunty']; litter(*FLOORED, *MORE); au.says(.40, 1.50, bend=8); talks = au.act; BACKIN = 2.92; IN = BACKIN + .36
    def act(t):
        if t < 1.25: return talks(t)
        g = ss(IN + .03, IN + .13, t) * (1 - ss(IN + .20, IN + .36, t)); return head(lean(stand(t * .5), 0, 8 - 11 * ss(IN + .2, IN + .5, t)), 0, 15 * g), ('sly' if t < 1.5 else 'startled' if t < IN else 'worried'), dict(mouth='talk3' if t < IN else 'pressed', gaze=(0, 0) if t < IN + .35 else (2, 0))
    for e in CROWD.values():                             # nobody has anything else: they look away
        if e is not au: e.act = (lambda e: lambda t: (head(e.idle(t)[0], (38 if e.seed % 2 else -38) * ss(3.95, 4.3, t), 8 * ss(3.95, 4.3, t)), 'neutral' if t < 4.0 else 'worried', dict(gaze=(0, 0) if t < 4.0 else (0, -1))))(e)
    au.act = act; HI = C(-90, 2.9, 5.2, (0, -.25, .2), 34, -14); TW = C(-93, 2.45, 1.40, (-.33, 0, 1.44), 41); m0 = au.mouth(.95); half = facing(m0 + V((W * .17 + .012, -.02, 0)), (0, -1, .05), (-.04, 0, 1), .34)
    f = Flight(Paper('weight', 2, False), [(.50, au.tongue(.50), 'io'), (.57, au.tongue(.57, .1), 'io'), (.90, half, 'out'), (BACKIN, half, 'io'), (IN, facing(m0 + V((.012, -.02, 0)), (0, -1, .05), (-.04, 0, 1), .03), 'inn')], bob=True)
    crossed = lambda t: arm(stand(t * .6), R='cross', L='under'); EYE = C(-90, 1.55, 1.60, (0, 0, 1.565), 100, 4); AU = C(-76, 1.50, 1.56, (-.41, -.05, 1.55), 42, -4); H1 = C(-90, 2.95, .50, (-.10, 0, .90), 32); H2 = C(-90, 2.05, 1.12, (0, 0, 1.42), 50)
    END = C(-80, 4.55, 4.05, (.02, -.05, .50), 33); END2 = C(-79, 4.66, 4.16, (.02, -.05, .50), 33); WK = C(-88, 1.30, 1.52, (.0, 0, 1.535), 78, 0); BACK_ = 8.90; state = [0]; WINK = BACK_ + .60
    def at(t):
        if t > IN + .02: f.p.ob.location.z = -5
        if t >= 5.20 and not state[0]: state[0] = 1; gossip(t); ring.hid = set(); [e.show(True) for e in CROWD.values()]
        c = move(t, (0, HI), (.72, TW, 'back'), (1.48, C(-93, 2.34, 1.40, (-.33, 0, 1.44), 41), 'lin'), (1.58, EYE, 'back'), (2.50, C(-90, 1.52, 1.60, (0, 0, 1.565), 104, 4), 'lin'), (2.62, AU, 'back'), (3.92, C(-76, 1.44, 1.56, (-.44, -.05, 1.55), 44, -4), 'lin'), (3.93, H1, 'cut'), (4.55, H1, 'io'), (5.12, H2, 'io'), (5.20, C(-90, 1.72, 1.45, (0, 0, 1.53), 66), 'back'), (5.85, C(-90, 1.67, 1.45, (0, 0, 1.53), 67), 'lin'), (8.35, END, 'io'), (BACK_, END2, 'lin'), (BACK_ + .36, WK, 'back'), (10.5, C(-88, 1.26, 1.52, (.0, 0, 1.535), 80, 0), 'lin'))
        p = head(crossed(t), 10 * ss(.5, .8, t) * (1 - ss(1.45, 1.56, t)) * -1, -2, 6 * ss(1.5, 1.65, t) * (1 - ss(3.95, 4.1, t)) + 4 * ss(6.0, 7.6, t)); near_ = 1 - ss(BACK_ + .04, BACK_ + .34, t); nod = ss(WINK - .06, WINK + .10, t) * (1 - ss(WINK + .42, WINK + .62, t)); p = head(p, 7 * ss(6.0, 8.0, t) * near_, -24 * ss(6.0, 8.0, t) * near_ + 5 * nod, -9 * nod)
        if t > BACK_: lid = 'wink' if WINK <= t < WINK + .41 else 'winkhalf' if WINK - .09 <= t < WINK + .49 else None; return p, ('smile', dict(gaze=(0, 0), brow='wink' if lid else 'sly', mouth='wink' if t >= WINK - .09 else None, lid=lid)), c
        return p, ('firm', dict(gaze=(-1, 0), lid='soft')) if t < 1.5 else ('sly', dict(gaze=(0, 0), mouth=talk(t, 1.62, 2.54, 'calm'))) if t < 4.3 else ('smile', dict(gaze=(0, 1 if t > 6.6 else 0), brow='sly', lid='shut' if 5.62 <= t < 5.74 or 7.5 <= t < 7.62 else None)), c
    return at, [f]

def boxes(t, flights):
    from bpy_extras.object_utils import world_to_camera_view as see
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for f in flights:
        o = f.p.ob.evaluated_get(dg); q = [see(SC, SC.camera, o.matrix_world @ V(c)) for c in o.bound_box]; x = [v.x * 1080 for v in q]; y = [(1 - v.y) * 1920 for v in q]; mx, my = (max(x) - min(x)) * .05, (max(y) - min(y)) * .10; b = [min(x) + mx, max(x) - mx, min(y) + my, max(y) - my]
        print('SHEET', f'{t:.2f}', [round(v) for v in b], 'ok' if b[0] > 48 and b[1] < 888 and b[2] > 288 and b[3] < 1248 else 'OUTSIDE')

SHOTS = list(zip(START, (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10))); her = lambda: P.her


if __name__ == '__main__':
    import time
    OUT, *when = sys.argv[sys.argv.index('--') + 1:]; os.makedirs(OUT, exist_ok=True); setup(); SC = P.SC; SC.world = bpy.data.worlds.new('w'); SC.world.color = [x * .5 for x in sheets.lin('#b9cbb2')[:3]]; P.her = Lead('lead_standing_v2'); P.her.clear = True; add_wink(P.her); flatten(P.her.parts); CROWD = {n: Extra(n) for n in RING}
    BACK = [frozen(CROWD[n], RING[n] + 180 + 19, 3.45 + .25 * (i % 2)) for i, n in enumerate(RING)] + [frozen(CROWD[n], RING[n] + 90 + 5, 4.15 + .2 * (i % 2), .5) for i, n in enumerate(RING)]; keep = set(bpy.data.objects); ends = START[1:] + [TOTAL]; began = time.time()
    span = lambda i: range(math.ceil(START[i] * FPS - 1e-6), math.ceil(ends[i] * FPS - 1e-6)); whole = when[0] in ('all', 'shot')
    frames = range(round(TOTAL * FPS)) if when == ['all'] else [n for i in when[1:] for n in span(int(i) - 1)] if when[0] == 'shot' else sorted(round(float(x) * FPS) for x in when[1:]); cur = None
    for n in frames:
        i = max(j for j in range(len(SHOTS)) if START[j] <= n / FPS + 1e-6); t = n / FPS - START[i]; fresh = i != cur
        if fresh: [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in keep and o.type != 'CAMERA']; now.t = 0; at, flights = SHOTS[i][1](); cur = i; lastc = None
        fast = any(a <= t < b for a, b in BLUR[i]); tp = t if fast else int(t * 12 + 1e-6) / 12
        now.t = tp; [f.draw(tp) for f in flights]; p, (face, kw), cam, *u = at(tp)
        if u: [f.draw(u[0]) for f in flights]; at(tp)      # a shot may place its sheet itself, so it has the last word
        p = bake(p); D = P.her.solve(p)
        if fresh or not whole: P.her.swing(D, None)
        elif tp > last: [P.her.swing(D, (tp - last) / 4) for _ in range(4)]
        else: D = P.her.D
        last = tp; P.her.put(D, [p.arm[s]['shape'] for s in 'RL']); P.her.face(face, **{k: v for k, v in kw.items() if v is not None}); k12 = int(t * 12 + 1e-6)
        if k12 != lastc: [e.draw(k12 / 12) for e in CROWD.values() if e.shown]; lastc = k12
        many = 1
        if fast and whole:
            r2 = at(min(t + .62 / FPS, min((x for x in CUTS.get(i + 1, ()) if x > t + 1e-6), default=99) - 1e-4)); c2 = r2[2]; a_, b_ = (V(cam[1]) - V(cam[0])).normalized(), (V(c2[1]) - V(c2[0])).normalized(); px = (a_.angle(b_, 0) + (V(c2[0]) - V(cam[0])).length / max(.5, (V(cam[1]) - V(cam[0])).length) + abs(R(c2[3] - cam[3])) * .4) * cam[2] / 36 * 1280 + abs(c2[2] / cam[2] - 1) * 400; many = min(9, max(3, int(px / 14))); at(tp)
        for k in range(many):              # fast moments: three pictures inside one, mixed afterwards into a blur
            tk = min(t + k * .62 / FPS / many, min((x for x in CUTS.get(i + 1, ()) if x > t + 1e-6), default=99) - 1e-4)
            if k or tp != t:
                now.t = tp; 
                if fast: [f.draw(tk) for f in flights]
                r = at(tk); cam = r[2]
                if len(r) > 3: [f.draw(r[3]) for f in flights]; at(tk)
                if not fast: [f.draw(tp) for f in flights]; at(tp)
            rig.camera(cam[0], cam[1], cam[2], roll=cam[3]); d = SC.camera.data
            if when[0] == 'check': boxes(n / FPS, flights); continue
            d.dof.use_dof = False; d.clip_start = .02; SC.render.filepath = f'{OUT}/{n:04d}' + (f'_{k}' if k else '') + '.jpg'; bpy.ops.render.render(write_still=True)
    print('DONE', len(frames), 'pictures', round(time.time() - began, 1), 's')
