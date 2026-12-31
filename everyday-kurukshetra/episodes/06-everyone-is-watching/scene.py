# Episode 6: Again. engine/papercut/play.py runs this and gives it everything it uses.
LINE = L; L = SimpleNamespace(**L)                       # L.name.a and L.name.b
HINGE = V((-.58, 0, 0)); up = lambda z: V((0, 0, z))
SHE, HE = M.Translation((.005, .77, 0)) @ M.Rotation(R(-4), 4, 'Z'), (-.214, .345, -.066)
def at(looks, t): return [g for a, g in looks if a <= t + .01][-1]


def hands(root, right, left, shrug=0):
    """Two hands from places and directions in the room: (wrist, where the fingers point, back of the hand, elbow, shape)."""
    back = root.inverted(); turn = back.to_3x3(); it = lambda h: (back @ V(h[0]), turn @ V(h[1]), turn @ V(h[2]), turn @ V(h[3]), h[4])
    return dict(R_=it(right), L_=it(left), shrug=shrug)


def swing(angle):
    """The door at an angle: along it, out of it towards us, and its edge."""
    a = R(angle); along, out = V((cos(a), sin(a), 0)), V((sin(a), -cos(a), 0)); return along, out, HINGE + along * .75


def step_back(angle):
    """Where Chintu stands: the closing door makes him step back, always the same distance in front of it."""
    x, y, z = HE; a, b = R(min(angle, 52)), R(52); gap = (x + .58) * sin(b) - y * cos(b); return M.Translation((x, ((x + .58) * sin(a) - gap) / cos(a), z)) @ M.Rotation(R(40), 4, 'Z') @ M.Scale(.74, 4)


def glow(colour, much):
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*colour, 1); b.inputs[1].default_value = much


def doorway():
    s = SimpleNamespace(room=Thing('room_home'), door=Thing('prop_door'), her=Actor('char_lead_red', SHE), he=Actor('char_brother'), pages=Thing('prop_pages'))
    for who in (s.her, s.he):                             # they stand: no sitting legs
        for o in who.parts:
            if o.parent_bone[:4] in ('thig', 'shin'): o.hide_render = True
    camera((-.045, -4.75, .742), (-.045, .7, .684), lens=216, fstop=6, focus=(0, .65, .74))
    area('sun', (-1.5, -2.0, 2.0), (0, .5, .5), (1.0, 1.0), 110, (1, .88, .70)); area('front', (.5, -2.4, 1.0), (0, .6, .6), (1.4, 1.4), 30, (1, .94, .88)); area('room', (.6, 1.4, 1.7), (.05, .8, .75), (.5, .5), 12, (.86, .92, 1))
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (.95, .88, .82, 1); b.inputs[1].default_value = .40; return s


def both(s, angle, tight=0, she={}, he={}, face={}, grin={}, holds=True):
    """Both of them at the door. angle: how far it is open, tight: how hard she presses the papers to her chest. At 52 and 0 this is the approved frame 1."""
    along, out, edge = swing(angle); s.door.root.matrix_world = M.Translation(HINGE) @ M.Rotation(R(angle), 4, 'Z'); root = step_back(angle); s.he.arm.matrix_world = root
    grip = lambda o, z, pole: (edge + along * .050 + out * o + up(z), -along + up(.10), out, pole, 'hold')
    door = grip(.020, .755, (.10, -.45, -1)) if angle > 47 else (edge - along * .16 - out * .09 + up(.60), up(1), -out, (.10, -.45, -1), 'rest')      # closing: her palm is behind the door
    press = V((.012, .016, .026)) * tight; s.pages.root.matrix_world = M.Translation(V((.066, .528, .205)) + press) @ M.Rotation(R(-12 + 5 * tight), 4, 'Y') @ M.Rotation(R(-4), 4, 'X')
    paper = (V((.134, .496, .292)) + press + V((-.012, .004, 0)) * tight, (-1, 0, .30), (0, -1, .05), (.06, -.25, -1), 'rest')
    s.her.pose(**dict(dict(lean=6, tip=7, yaw=-6, pitch=5, roll=4), **she), **hands(SHE, door, paper, shrug=.03 + .018 * tight)); s.her.face('startled', **dict(dict(brow='worried', gaze=(-2, -3), mouth='talk4'), **face))
    p = root.translation; free = (p + V((-.146, -.145, .016)), (0, -.2, -1), (0, -1, 0), (-.5, .3, -.5), 'rest')
    mine = grip(.018, .440, (-.22, 0, -1)) if holds else (p + V((.150, -.16, .02)), (0, -.2, -1), (0, -1, 0), (.5, .3, -.5), 'rest')      # let go: his arm hangs
    s.he.pose(**dict(dict(lean=4, tip=-4, yaw=0, pitch=-14, roll=-9), **he), **hands(root, free, mine)); s.he.face('glee', **dict(dict(gaze=(1, 1), lid='wide'), **grin))


def struggle(t, t0=0):
    """He pulls the door towards him, she pulls it back, he pulls again. Degrees added to frame 1's 52."""
    t -= t0; return 9 * ss(B.tug, .36, t) - 10 * ss(.40, .74, t) + 6.5 * ss(.82, 1.12, t) - 4.5 * ss(1.2, 1.5, t)


def door():
    """Frame 1, then a tug of war. She sees the family behind him; her eyes widen and stay wide."""
    s = doorway(); a, p = B.look, B.push
    def pose(t):
        n = now.n; tug = struggle(t); push = ss(p, B.family, t); angle = 52 + tug - (tug + .5) * push; tight = ss(a + .17, a + .55, t); w = tug * (1 - push)
        mouth = 'talk4' if t < .30 else 'um' if t < a else 'uneasy' if t < 1.5 else 'um' if t < L.no.a - .04 else talk('no') or 'pressed'
        both(s, angle, tight, she=dict(lean=6 - 3 * tight + 2 * push + .3 * w, yaw=-6 + 2 * tight, pitch=5 - 5 * ss(a, a + .25, t) + 3 * push, roll=4 + 3 * push, tip=7 - 3 * push - .45 * w), face=dict(brow='worried' if t < a else 'raised' if t < 1.6 else 'trapped', gaze=(-2, -3) if t < a else (-2, 0), lid='wide', mouth=mouth),
             he=dict(lean=4 - w * .5, tip=-4 - w * .15, roll=-9 + 2 * push - .3 * w), grin=dict(mouth=None if n == 0 else talk('ask') or 'grin'))
    return pose


def family():
    """What she sees: Dadi and Amma look up from the peas, curious and smiling."""
    Thing('room_terrace'); DADI, AMMA = M.Translation((-.215, -.02, 0)) @ M.Rotation(R(14), 4, 'Z'), M.Translation((.195, .05, 0)) @ M.Rotation(R(-6), 4, 'Z')
    dadi, amma = Actor('char_dadi', DADI), Actor('char_amma', AMMA); Thing('prop_peas', M.Translation((-.02, -.40, .165))); pods = [Thing('prop_pod'), Thing('prop_pod')]
    area('sun', (-1.6, -2.0, 2.0), (0, 0, .6), (1.0, 1.0), 95, (1, .88, .70)); area('front', (.5, -2.4, 1.1), (0, 0, .6), (1.4, 1.4), 26, (1, .94, .88)); area('rim', (1.2, 1.2, 1.7), (0, 0, .7), (.6, .6), 18, (1, .90, .74))
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (.95, .88, .82, 1); b.inputs[1].default_value = .45; a = B.family
    camera((.0, -4.2, .92), (-.005, 0, .600), lens=128, fstop=4, focus=(0, -.08, .72))
    def pose(t):
        for who, root, pod, x, late, k in ((dadi, DADI, pods[0], -.155, .16, 0), (amma, AMMA, pods[1], .15, .08, 1)):
            u = ss(a + late, a + late + .32, t); work = .010 * sin(now.n * 2.1 + k) * (1 - u); c = V((x, -.345, .285 + .012 * k)); pod.root.matrix_world = M.Translation(c + V((0, -.020, .012))) @ M.Rotation(R(20 - 40 * k), 4, 'Y')
            act(who, 'smile', yaw=mix(-6, 9 + 5 * k, u) + 6 * k * (1 - u), pitch=mix(20, 0, u), roll=mix(0, 5 - 8 * k, u), lean=mix(9, 5, u), brow='neutral' if u < .5 else 'raised', lid='soft' if u < .5 else 'open', gaze=(0, -3) if u < .4 else (2, 0), mouth='smile', still=True,
                hands=hands(root, (c + V((-.062, .030, work)), (.75, -.5, -.35), (-.35, -.6, .7), (-.05 if k else -.7, .5, -1), 'hold'), (c + V((.062, .030, -work)), (-.75, -.5, -.35), (.35, -.6, .7), (.7, .3, -1), 'hold')))
    return pose


def shut():
    """She leans on the door until it closes on 'me'. He steps back, surprised."""
    s = doorway(); a, b, c = B.shut, B.slam, B.closed
    def pose(t):
        angle = max(0, mix(53.5, 51.5, ss(a, b, t)) * (1 - max(0, (t - b) / (c - b)) ** 1.6 if t > b else 1)); u = ss(b, c, t); after = t >= c - .01
        both(s, angle, 1, she=dict(lean=5, yaw=-4, pitch=3, roll=7, tip=4 + 2 * ss(a, b, t)), face=dict(brow='trapped', gaze=(-2, 0), lid='wide', mouth=talk('stare') or 'pressed'), holds=t < b,
             he=dict(lean=2 - 5 * u, tip=-5 + u, yaw=6 * u, pitch=-12 + 6 * u, roll=-6 + 6 * u), grin=dict(brow='raised', gaze=(1, 1) if not after else (2, 0), mouth='grin' if t < b else 'um'))
    return pose


# ---------- people who stand, and what they hold. Places are seen from the person: x to our right, y away from us, z up
def stand(name, root=M()):
    a = Actor(name, root)
    for o in a.parts:
        if o.parent_bone[:4] in ('thig', 'shin'): o.hide_render = True
    a.root = root; return a


def held(c, e=-1): return V(c) + V((e * .066, .046, 0)), (-e * .25, -1, .05), (e, -.25, .1), (e * .7, .3, -1), 'hold'      # a hand round something thin at c; e = -1 right hand, 1 left
OPEN = lambda x, y, z, e=1: ((x, y, z), (e * .45, -.75, .45), (e * .3, -.35, -.9), (e * .7, .4, -1), 'rest')         # an open palm
def paged(who, pages, c, turn=0):
    """Her notes, held from below at c by her left hand."""
    pages.root.matrix_world = who.root @ M.Translation(V(c) + V((-.045, -.012, .02))) @ M.Rotation(R(-10 + turn), 4, 'Y') @ M.Rotation(R(14), 4, 'X'); return held(V(c) + V((.012, 0, .02)), 1)
def step(cams, u):
    """The camera moves between two places: (at, to, height of the picture at the target)."""
    a, b = cams; at_, to = V(a[0]).lerp(V(b[0]), u), V(a[1]).lerp(V(b[1]), u); d = (to - at_).length; camera(at_, to, lens=36 * d / mix(a[2], b[2], u), fstop=3.2, focus=to)


def alone():
    """In her room she tells the steel cupboard, and she is really good."""
    Thing('room_bedroom'); Thing('prop_cupboard', M.Translation((.36, .46, -.75)) @ M.Rotation(R(-38), 4, 'Z')); her = stand('char_lead_red', M.Translation((-.13, 0, 0)) @ M.Rotation(R(34), 4, 'Z')); pages = Thing('prop_pages'); a, p = B.alone, L.present
    area('window', (-1.7, -1.5, 1.7), (0, 0, .6), (1.1, 1.3), 64, (1, .88, .70)); area('front', (.4, -2.6, 1.1), (0, 0, .6), (1.4, 1.4), 26, (1, .94, .88)); area('rim', (.9, 1.1, 1.6), (0, 0, .7), (.5, .8), 14, (.86, .92, 1)); glow((.90, .90, .88), .42)
    def pose(t):
        step((((.05, -4.4, .86), (.05, 0, .70), 1.26), ((.05, -4.4, .84), (.04, 0, .69), 1.16)), ss(a, B.hall, t)); g = ss(p.a + .9, p.a + 1.3, t) - ss(p.a + 2.0, p.a + 2.4, t); s_ = ss(p.a - .1, p.a + .3, t)
        act(her, 'smile', yaw=mix(-8, -14, g), pitch=mix(4, -1, s_), roll=4 - 6 * g, lean=2 + 3 * g, twist=-4 * g, brow='happy', lid='open' if t < p.b else 'soft', gaze=(2, 0), mouth=talk('present') or 'smile', still=True,
            hands=dict(R_=OPEN(-.20 - .07 * g, -.29 - .04 * g, .36 + .12 * g, -1), L_=paged(her, pages, (.11, -.24, .27))))
    return pose


# ---------- the college hall, from the seats
MEERA = M.Translation((-.17, 0, 0)) @ M.Rotation(R(4), 4, 'Z')
def hall(slide='1'):                                         # she stands there alone
    s = SimpleNamespace(room=Thing('room_hall', slide=slide), her=stand('char_lead_red', MEERA), pages=Thing('prop_pages'), click=Thing('prop_clicker'), desk=Thing('prop_lectern', M.Translation((.50, -.16, .16)) @ M.Rotation(R(-14), 4, 'Z')))
    area('stage', (-1.3, -2.4, 2.1), (0, 0, .5), (.9, .9), 64, (1, .93, .84)); area('front', (.6, -2.6, 1.1), (0, 0, .6), (1.4, 1.4), 20, (.95, .95, 1)); area('rim', (1.0, 1.1, 1.7), (0, 0, .7), (.6, .8), 18, (.86, .92, 1)); glow((.86, .86, .95), .36); return s
CLICK = V((-.055, -.27, .425))      # the notes are held low, so a hand can reach the clicker above them
WIDE = ((-.06, -4.6, .84), (-.07, 0, .645), 1.10)
NEAR = ((-.10, -4.6, .82), (-.12, 0, .66), .78)


def tremor(k, t0):
    """-1 to 1, a new value 24 times a second: small uneven bursts, with almost nothing between them. k: a different tremble for each thing, t0: when it starts."""
    t = now.t - t0; burst = min(1, max(.20, .15 + .75 * sin(8.3 * t + .3 * k + 2.9) + .5 * sin(13.7 * t + .4 * k + 1.2))); f = int(t * 24 + .01); return (-1) ** f * burst * things.random.Random(f * 31 + k).uniform(.45, 1)


NOTES_AT = (.12, -.24, .19)
def grip(s, much, t0, c=CLICK, hold=True):
    """Her two hands in the hall. Only the notes and the clicker hand tremble."""
    q = lambda k: much * tremor(k, t0); c = V(c) + V((.0030 * q(1), 0, .0024 * q(2))); h = dict(R_=held(c), L_=paged(s.her, s.pages, NOTES_AT, 3.0 * q(3)))
    s.pages.root.matrix_world = s.pages.root.matrix_world @ M.Rotation(R(2.5 * q(4)), 4, 'X')
    if hold: s.click.root.matrix_world = s.her.root @ M.Translation(c) @ M.Rotation(R(4 * q(5)), 4, 'Y')
    return h


def breathing(breaths, t): return sum(ss(b, b + .17, t) - ss(b + .20, b + .55, t) for b in breaths)      # short and quick


def scared(s, t, line=(), much=1, calm=0, mouth=None, c=CLICK, hold=True, t0=0, breaths=(), **more):
    """Stiff: the body is still and the shoulders are up. calm = 0 to 1 lets them down."""
    air = breathing(breaths, t); f = {k: more.pop(k) for k in ('brow', 'lid', 'gaze') if k in more}
    s.her.pose(**dict(dict(lean=1 - 1.6 * air, yaw=-2, pitch=1, roll=2), **more), shrug=mix(.044, -.004, calm) + .016 * air, **grip(s, much, t0, c, hold))
    s.her.face('startled', **dict(dict(brow='trapped', lid='wide', gaze=(0, 0), mouth=talk(*line) or mouth or 'pressed'), **f))


def nervous(s, t, line, breaths, gulp, darts, much=1, brow='trapped', mouth='um', pitch=0):
    """The worst of it. breaths, gulp: when. darts: (time, where her eyes go)."""
    down = ss(gulp - .10, gulp + .08, t) - ss(gulp + .12, gulp + .30, t); lift = ss(gulp - .34, gulp - .16, t) - ss(gulp - .10, gulp + .08, t); air = breathing(breaths, t); inhale = any(b - .04 <= t < b + .22 for b in breaths)
    s.her.pose(lean=1 - 1.6 * air, yaw=-2, pitch=1 - 3 * lift + 8 * down + pitch, roll=2, shrug=.044 + .016 * air - .010 * down, **grip(s, much, breaths[0]))
    s.her.face('startled', brow=brow, lid='half' if down > .5 else 'wide', gaze=at(darts, t), mouth='pressed' if gulp - .30 <= t < gulp + .24 else 'uneasy' if inhale else talk(*line) or mouth)


CROWD_R, CROWD_L, US, NOTES = (-2, 0), (2, 0), (0, 0), (1, -3)
def freeze(names, cams, z, much):
    """The sentence breaks in front of everyone, both Fridays in the same place. Everything she does follows the recording: breath, "Every...", swallow, breath, "every summer, our..."."""
    s = hall(); in_, one, gulp, two = (LINE[k] for k in names); a = in_.a
    darts = [(a, CROWD_R), (a + .25, NOTES), (one.a - .02, US), (one.b - .5, CROWD_L), (one.b - .25, CROWD_R), (one.b - .05, US), (two.a - .42, NOTES), (two.a - .05, US), (two.a + .50, NOTES), (two.a + .68, CROWD_R), (two.a + 1.0, CROWD_L), (two.a + 1.2, US), (two.b - .19, NOTES)]
    def pose(t):
        step(cams, ss(a, z, t)); gone = t > two.b - .30
        nervous(s, t, (names[1], names[3]), (a, two.a - .36, two.a + 1.02), gulp.a + .16, darts, much, brow='raised' if t < one.a else 'trapped' if t < one.b else 'worried', mouth='uneasy' if gone else 'um', pitch=3 * ss(two.b - .3, two.b, t))
    return pose
def crack(): return freeze(('in1', 'every', 'gulp1', 'broke'), (WIDE, ((-.09, -4.6, .84), (-.11, 0, .635), .90)), B.eyes, 1)
def crack2(): return freeze(('in2', 'every2', 'gulp2', 'broke4'), (((-.08, -4.6, .84), (-.09, 0, .635), .98), ((-.10, -4.6, .84), (-.12, 0, .640), .88)), B.eyes2, .85)


def eyes(leave=False):
    """Inside her head: blue, and the whole hall is eyes. leave: she breathes, and one after another they close and go."""
    her = stand('char_lead_red'); a = B.eyes2 if leave else B.eyes; ask = L.what2 if leave else L.what; F = things.FACE; cutout('night', things.rect(-4, -4, 4, 5), (V((0, 2.6, 0)), *F[1:]), 0, 'sky_night', .004)
    spots = ((-.36, .95, .52), (.37, .90, .50), (.02, 1.16, .60), (-.42, .55, .44), (.43, .50, .46), (-.30, 1.36, .44), (.36, 1.32, .46), (-.36, .18, .42), (.37, .12, .42), (.02, 1.52, .42))
    lids = [(Thing('prop_eye'), V((x * 1.14, .62 + .05 * (i % 3), z)), k) for i, (x, z, k) in enumerate(spots)]
    for e, _, _ in lids: e.mid = [(o, o.matrix_basis.copy()) for o in e.parts if 'iris' in o]
    key = area('key', (-1.4, -2.2, 1.7), (0, 0, .7), (1, 1), 80, (.62, .74, 1)); area('front', (.6, -2.6, 1.0), (0, 0, .6), (1.4, 1.4), 34, (.55, .66, 1)); area('rim', (.9, .5, 1.5), (0, 0, .7), (.5, .8), 16, (.7, .8, 1)); glow((.25, .35, .85), .5)
    def pose(t):
        near, wide = ((0, -4.4, .82), (0, 0, .565), .84), ((0, -4.4, .86), (0, 0, .70), 1.25)
        step((wide, ((0, -4.4, .84), (0, 0, .665), .98)), ss(B.out, B.still, t)) if leave else step((near, wide), ss(a, a + 1.1, t))
        for i, (e, at_, k) in enumerate(lids):
            go = ss(B.out - .45 + .125 * i, B.out + .45 + .125 * i, t) if leave else 0; up = 1 - go if leave else ss(a + .10 + .07 * i, a + .28 + .07 * i, t); wink = 1 - .9 * (now.n - 9 * i) % 40 // 39; e.root.matrix_world = M.Translation(at_ + V((at_.x * .5, 1.2, .05)) * go) @ M.Diagonal((k * (1 - .5 * go), k, max(.02, k * up * wink), 1))
            for o in e.parts: o.hide_render = go >= .98
            d = (V((0, 0, .72)) - at_); look = V((d.x, 0, d.z)).normalized() * .13 * (1 if leave else ss(L.watching.a + .2, L.watching.a + .5, t))
            for o, m in e.mid: o.matrix_basis = M.Translation(V((look.x, 0, look.z * .5))) @ m
        if leave:                                         # one deep breath: in, held, out
            i, o = L.breathe.a, B.out; full = ss(i, i + .85, t) - ss(o, o + 1.0, t); calm = ss(o, o + 1.1, t); shut = i - .05 <= t < B.still - .42; key.data.color = tuple(mix(x, y, calm) for x, y in zip((.62, .74, 1), (1, .90, .78)))
            clasp = lambda e, z: ((e * .045, -.20, z + .02 * full), (-e * .5, -.2, .8), (e * .3, -1, 0), (e * .8, .1, -1), 'hold')
            her.pose(lean=1 - 4 * full + calm, yaw=-3 + 3 * calm, pitch=4 - 6 * full - 2 * calm, roll=-2 + 2 * calm, shrug=.036 + .022 * full - .040 * calm, R_=clasp(-1, .43), L_=clasp(1, .41))
            her.face('startled', brow='trapped' if t < i + .4 else 'worried' if t < o + .4 else 'neutral', lid='shut' if shut else 'wide' if t < i else 'half' if t < B.still - .30 else 'open', gaze=steps(t, a, [(-2, 0), (-2, 1), (2, 1), (2, 0), (0, 0)]), mouth=talk('what2') or ('uneasy' if t < i + .85 else 'pressed' if t < o else 'um' if t < o + .9 else 'calm')); return
        g = steps(t, L.watching.a, [(0, 0), (-2, 0), (-2, 0), (-2, 1), (0, 1), (2, 1), (2, 0), (2, 0), (0, 0)]); w = t >= ask.a - .1
        act(her, 'startled', yaw=-3 + g[0] * 2.5, pitch=1 + 3 * w, roll=2 - 4 * w, lean=0, still=True, brow='trapped' if not w else 'hurt', lid='wide', gaze=g if not w else (0, 0), mouth='pressed' if not w else 'uneasy', hands=dict(R_=((-.045, -.20, .43), (.5, -.2, .8), (-.3, -1, 0), (-.8, .1, -1), 'hold'), L_=((.045, -.20, .41), (-.5, -.2, .8), (.3, -1, 0), (.8, .1, -1), 'hold')))
    return pose
def eyes2(): return eyes(True)


def flee():
    """A small bow, a hurried "Thank you", and she runs off. One page of her notes comes down after her."""
    s = hall(); a, w, r = B.flee, L.thanks, B.run; page = Thing('prop_pages', M.Translation((9, 0, 0)))
    def pose(t):
        step((((-.10, -4.6, .84), (-.13, 0, .64), .92), ((-.10, -4.6, .84), (-.13, 0, .64), 1.0)), ss(a, r, t)); d = max(0, t - r); turn = ss(r - .08, r + .17, t); bow = ss(w.a, w.a + .2, t) - ss(w.a + .45, w.b, t)
        s.her.root = s.her.arm.matrix_world = M.Translation((-1.9 * d ** 1.5, 0, .016 * abs(sin(d * 19)))) @ MEERA @ M.Rotation(R(-44 * turn), 4, 'Z')
        scared(s, t, ('thanks',), .8, t0=a, breaths=(a + .02,), lean=2 + 7 * bow + 9 * turn, pitch=2 + 11 * bow - 4 * turn, yaw=30 * turn, gaze=(2, -2) if t < w.a else (0, -3) if bow > .5 else (-2, 0), brow='trapped' if t < w.b else 'hurt', lid='wide' if t < w.a or turn else 'open', mouth='uneasy' if t < w.a else 'pressed')
        f = t - r - .12; [setattr(o, 'hide_render', f > 0) for o in s.pages.parts]        # the notes fly out of her hand
        if f > 0: page.root.matrix_world = M.Translation((-.10 + .10 * sin(f * 5.5), -.20, .22 + .55 * f - 1.6 * f * f)) @ M.Rotation(R(34 * cos(f * 5.5)), 4, 'Y') @ M.Rotation(R(-38), 4, 'X')
    return pose


# ---------- the seats, from the stage. The students are simplified: one mesh for the body, one for the head
NECK = V((0, -.012, .622))
def kit(name, face='neutral', hands=None, **more):
    """A student folded once and copied many times: (body, head) meshes."""
    a = stand(name); a.pose(lean=4, pitch=0, **(hands or {})); a.face(face, **more); bpy.context.view_layer.update(); out = []; seen = [o for o in a.parts if o.type == 'MESH' and not o.hide_render]
    top = [o for o in seen if o.parent_bone[:4] in ('head', 'hair')]
    for obs in ([o for o in seen if o not in top], top):
        with bpy.context.temp_override(active_object=obs[0], object=obs[0], selected_objects=obs, selected_editable_objects=obs): bpy.ops.object.convert(target='MESH')
        for o in obs: w = o.matrix_world.copy(); o.parent = None; o.data = o.data.copy(); o.data.transform(w); o.matrix_world = M()
        with bpy.context.temp_override(active_object=obs[0], object=obs[0], selected_objects=obs, selected_editable_objects=obs): bpy.ops.object.join()
        out.append(obs[0].data); bpy.data.objects.remove(obs[0])
    for o in [o for o in bpy.data.objects if o == a.arm or o.parent == a.arm]: bpy.data.objects.remove(o)
    return out


class Student:
    def __init__(s, kit, at_, size=1):
        s.root = M.Translation(at_) @ M.Rotation(pi, 4, 'Z') @ M.Scale(size, 4); s.obs = [bpy.data.objects.new('student', d) for d in kit]
        for o in s.obs: bpy.context.scene.collection.objects.link(o)
        s.obs[0].matrix_world = s.root; s.look(0)
    def look(s, yaw, pitch=0): s.obs[1].matrix_world = s.root @ M.Translation(NECK) @ M.Rotation(R(yaw), 4, 'Z') @ M.Rotation(R(pitch), 4, 'X') @ M.Translation(-NECK)
SEAT = lambda i, k: V(((i - 3.5) * .56 , -k * .62 + .06, k * .13))
def seats(light=1):
    Thing('room_seats'); area('stage', (-1.2, 2.6, 2.6), (0, -1, .5), (1.4, 1.4), 150 * light, (1, .93, .84)); area('screen', (1.0, 2.2, 1.6), (0, -1, .5), (1.6, 1.0), 70 * light, (.86, .92, 1)); glow((.86, .86, .95), .40 * light)
def full():
    """Every seat taken; Rao Sir sits in the front row."""
    kits = [kit(f'char_student_{k}') for k in 'abcd']; sir = kit('char_manager'); rnd = things.random.Random(3); out = []
    for k in range(6):
        for i in range(8): out.append(Student(sir if (i, k) == (3, 0) else kits[(i * 3 + k * 2 + rnd.randrange(2)) % 4], V(((i - 3.5) * .42 + .21 * (k % 2) + rnd.uniform(-.02, .02), -k * .62 + .06, k * .17)), rnd.uniform(.94, 1.03)))
    return out
CROWD = ((0, 3.2, 1.75), (0, -1.2, .72), 2.05)


def crowd(a, b):
    """Everyone looking straight at us."""
    seats(); all_ = full()
    def pose(t):
        step((CROWD, ((0, 3.1, 1.73), (0, -1.2, .72), 1.92)), ss(a, b, t))
        for i, p in enumerate(all_): p.look(3 * sin(i * 2.1), 2)
    return pose
def crowd1(): return crowd(B.hall, B.stage)


def turn():
    """All the faces follow her out."""
    seats(); all_ = full(); a = B.turn
    def pose(t):
        step((CROWD, ((0, 3.1, 1.73), (0, -1.2, .72), 2.0)), ss(a, B.steps, t))
        for i, p in enumerate(all_): p.look(mix(0, 46, ss(a + .06 + .011 * (i * 7 % 17), a + .28 + .011 * (i * 7 % 17), t)), 2)
    return pose


def steps_(near=False):
    """Afterwards, on the college steps. The question is kind, and it lands. near: her silent face, as she realises."""
    Thing('room_steps'); her = Actor('char_lead_red', M.Translation((-.20, .22, 0)) @ M.Rotation(R(16), 4, 'Z')); far = Actor('char_farah', M.Translation((.22, .24, 0)) @ M.Rotation(R(-20), 4, 'Z')); b = Thing('prop_bottle'); a, p, q = B.steps, L.twenty, L.who
    area('sun', (-1.5, -2.0, 2.0), (0, .2, .5), (1.0, 1.0), 74, (1, .87, .68)); area('front', (.5, -2.6, 1.0), (0, .2, .6), (1.4, 1.4), 30, (1, .94, .88)); area('rim', (1.1, 1.3, 1.8), (0, .2, .7), (.6, .6), 14, (1, .92, .8)); glow((.95, .88, .82), .46)
    def pose(t):
        close = t >= q.b - .02; w = ss(q.a, q.a + .3, t); u = ss(p.a, p.a + .3, t); step((((.02, -4.4, .84), (.01, .2, .58), 1.08), ((-.02, -4.4, .84), (-.03, .2, .62), .92)), ss(a, B.verse, t)); r = B.realise; k = ss(r + .10, r + .42, t)
        if near: step((((-.12, -4.4, .84), (-.185, .2, .665), .60), ((-.12, -4.4, .84), (-.185, .2, .67), .54)), ss(r, B.verse, t))
        c = V((.055, -.27, .24)); b.root.matrix_world = far.arm.matrix_world @ M.Translation(c + V((0, 0, -.09)))
        act(far, 'neutral', yaw=-26, pitch=3, roll=-5 + 9 * w, lean=6, brow='worried' if t < q.a else 'raised', gaze=(-2, 0), mouth=talk('who') or ('flat' if t < q.b else 'calm'), still=True, hands=dict(R_=(*held(c + V((0, 0, .02)))[:3], (.1, .5, -1), 'hold'), L_=held(c + V((0, 0, -.05)), 1)))
        hit = t > q.b + .10; act(her, 'hurt', yaw=mix(4, 26, w) * (1 - .4 * hit) - 14 * k if u else 0, pitch=mix(14, 0, u) + 5 * hit - 3 * k, roll=-3 * u + 6 * hit, lean=mix(13, 5, u), brow='hurt' if not w else 'raised', lid='tired' if t < p.a - .05 else 'open', gaze=(0, -3) if t < p.a - .05 else (2, 0) if not hit else (0, -2) if k < .5 else (-1, 0), mouth=talk('twenty') or ('sad' if t < q.a else 'uneasy' if not hit else 'flat' if k < .5 else 'um'), still=True,
            hands=dict(R_=((-.09, -.28, .14 + .16 * (u - ss(p.b, p.b + .3, t))), (.3, -1, -.2 + .5 * u), (0, -.3, 1), (-.7, .2, -.6), 'rest'), L_=((.05, -.29, .13), (-.3, -1, -.3), (0, -.3, 1), (.2, .3, -1), 'rest')))
    return pose

def realise(): return steps_(True)


def verse():
    """What she remembers: twenty times, and nobody but the cupboard. On "the right way" light falls in from the bedroom door, and she turns her face to it."""
    Thing('room_bedroom', M.Translation((0, .6, 0))); Thing('prop_cupboard', M.Translation((.40, .50, -.95)) @ M.Rotation(R(-38), 4, 'Z')); her = stand('char_lead_red'); pages = Thing('prop_pages'); a, w = B.verse, B.way
    area('window', (-1.6, -1.6, 1.9), (0, .5, .6), (1.1, 1.3), 20, (.80, .86, 1)); f = area('front', (.6, -2.6, 1.2), (0, .3, .6), (1.4, 1.4), 30, (.90, .92, 1)); o = area('doorway', (-1.5, -.9, .9), (-.05, 0, .5), (.6, 1.3), 1, (1, .80, .52)); glow((.62, .70, .92), .16)
    def pose(t):
        step((((0, -4.2, .86), (0, .3, .70), 1.34), ((0, -4.2, .86), (-.02, .3, .69), 1.20)), ss(a, B.back, t)); head = ss(w - .08, w + .40, t); u = ss(w, w + .75, t); o.data.energy = 1 + 48 * u; f.data.energy = 30 - 10 * u; g = (1 - u) * (.5 + .5 * sin((t - a) * 3.2))
        her.root = M.Translation((-.12, 0, -.24)) @ M.Rotation(R(mix(34, -38, u)), 4, 'Z'); her.arm.matrix_world = her.root
        act(her, 'smile' if head < .3 else 'neutral', yaw=-40 * (head - u) - 6, pitch=1, roll=3 * g, lean=2, brow='happy' if head < .3 else 'raised', lid='open', gaze=(2, 0) if head < .3 else (-2, 0), mouth='smile' if head < .3 else 'flat', still=True, hands=dict(R_=OPEN(-.20 - .07 * g, -.29, .34 + .13 * g, -1) if u < .3 else None, L_=paged(her, pages, (.12, -.23, .25))))
    return pose


def opened():
    """The same picture as frame 1, and the same tug. Then her hand stops pushing."""
    s = doorway(); a, q, k = B.open, B.stop, L.okay
    def pose(t):
        n = now.n; x = t - a; tug = struggle(t, a); let = ss(k.a - .12, k.a + .55, t); calm = ss(q, q + .3, t); angle = 52 + tug * (1 - calm) + 16 * let; w = tug * (1 - calm); see = x >= .75
        both(s, angle, .5 * ss(a + .9, a + 1.2, t), she=dict(lean=6 - 4 * calm + .3 * w, yaw=-6 + 2 * calm, pitch=5 - 4 * ss(a + .75, a + 1, t) + 5 * calm - 4 * let, roll=4 - 2 * calm, tip=7 - 4 * calm - .45 * w), face=dict(brow='worried' if not see else 'raised' if t < q else 'hurt' if t < k.a else 'worried', gaze=(-2, -3) if not see else (-2, 0) if t < q else (-2, -3), lid='half' if n == int(q * 12) + 2 else 'shut' if int(q * 12) + 3 <= n <= int(q * 12) + 4 else 'wide' if t < q else 'open',
            mouth=talk('okay', 'first') or ('talk4' if x < .30 else 'um' if not see else 'uneasy' if t < q else 'pressed')), he=dict(lean=4 - w * .5, tip=-4 - w * .15 - 3 * let, roll=-9 - .3 * w), grin=dict(brow='raised', mouth=None if x < .05 else talk('ask2') or ('grin' if t < q or let > .3 else 'um')))
    return pose


# ---------- on the terrace: one line, in front of four people who love her
def table(dusk=0):
    """Dadi, Amma, and Chintu when it is late: (people, peas in their hands)."""
    Thing('room_terrace'); s = SimpleNamespace(DADI=M.Translation((-.215, -.02, 0)) @ M.Rotation(R(14), 4, 'Z'), AMMA=M.Translation((.195, .05, 0)) @ M.Rotation(R(-6), 4, 'Z')); s.dadi, s.amma = Actor('char_dadi', s.DADI), Actor('char_amma', s.AMMA); Thing('prop_peas', M.Translation((-.02, -.40, .165)) @ M.Scale(1 + .12 * dusk, 4)); s.pods = [Thing('prop_pod'), Thing('prop_pod')]
    area('sun', (-1.6, -2.0, 2.0 - .5 * dusk), (0, 0, .6), (1.0, 1.0), 95 - 50 * dusk, (1, .88 - .20 * dusk, .70 - .28 * dusk)); area('front', (.5, -2.4, 1.1), (0, 0, .6), (1.4, 1.4), 26, (1, .94 - .08 * dusk, .88 - .02 * dusk)); area('rim', (1.2, 1.2, 1.7), (0, 0, .7), (.6, .6), 18, (1, .90 - .2 * dusk, .74 - .2 * dusk)); glow((.95 - .35 * dusk, .88 - .28 * dusk, .82 + .08 * dusk), .45 - .23 * dusk); return s
def shelling(s, k, work, **more):
    """k: 0 Dadi, 1 Amma. Both hands on a pod; work = how far apart they pull."""
    who, root, x = ((s.dadi, s.DADI, -.155), (s.amma, s.AMMA, .15))[k]; c = V((x, -.345, .285 + .012 * k)); s.pods[k].root.matrix_world = M.Translation(c + V((0, -.020, .012))) @ M.Rotation(R(20 - 40 * k), 4, 'Y')
    act(who, 'smile', still=True, **more, hands=hands(root, (c + V((-.062, .030, work)), (.75, -.5, -.35), (-.35, -.6, .7), (-.05 if k else -.7, .5, -1), 'hold'), (c + V((.062, .030, -work)), (-.75, -.5, -.35), (.35, -.6, .7), (.7, .3, -1), 'hold')))


def look_up():
    """They stop shelling and look straight at her."""
    s = table(); a = B.look2
    def pose(t):
        step((((0, -4.2, .92), (-.005, 0, .60), 1.06), ((0, -4.2, .92), (-.005, 0, .61), 1.00)), ss(a, B.broke, t))
        for k in (0, 1): u = ss(a + .08 + .1 * k, a + .32 + .1 * k, t); shelling(s, k, 0, yaw=mix(-4 + 8 * k, -12 + 14 * k, u), pitch=mix(16, -1, u), roll=mix(0, 4 - 8 * k, u), lean=mix(9, 4, u), brow='neutral' if u < .5 else 'raised', lid='soft' if u < .5 else 'open', gaze=(0, -3) if u < .4 else (0, 0), mouth='smile')
    return pose


def backing(colour='hair'):
    return cutout('hair behind', [(-.10, .44), (.10, .44), (.135, .58), (.10, .74), (-.10, .74), (-.135, .58)], (V((0, .088, 0)), *things.FACE[1:]), 0, colour, .004)


OUT = M.Translation((.02, -.62, 0))
def terrace(dusk=0):
    """She stands outside her door, facing them."""
    s = SimpleNamespace(room=Thing('room_home'), door=Thing('prop_door', M.Translation(HINGE) @ M.Rotation(R(82), 4, 'Z')), her=stand('char_lead_red', OUT), pages=Thing('prop_pages'))
    area('sun', (-1.5, -3.0, 2.0 - .5 * dusk), (0, -.6, .5), (1.0, 1.0), 82 - 40 * dusk, (1, .88 - .20 * dusk, .70 - .28 * dusk)); area('front', (.5, -3.4, 1.0), (0, -.6, .6), (1.4, 1.4), 30, (1, .94 - .08 * dusk, .88 - .02 * dusk)); area('rim', (1.0, .3, 1.7), (0, -.6, .7), (.5, .6), 14, (1, .86, .7)); area('room', (.2, 1.4, 1.7), (-.2, .9, .6), (.5, .5), 14 + 4 * dusk, (1, .9 - .32 * dusk, .75 - .50 * dusk)); glow((.95 - .35 * dusk, .88 - .28 * dusk, .82 + .08 * dusk), .40 - .22 * dusk); return s
def hers(s, t, j=1, t0=0, **more):
    """Both hands on her notes. At home only the paper trembles, and only a little: j."""
    q = lambda k: .45 * j * tremor(k, t0); c = V((0, -.25, .30)); s.pages.root.matrix_world = s.her.root @ M.Translation(c + V((0, -.012, 0))) @ M.Rotation(R(3 * q(3)), 4, 'Y') @ M.Rotation(R(16 + 2.5 * q(4)), 4, 'X'); f = {k: more.pop(k) for k in ('brow', 'lid', 'mouth', 'gaze')}
    s.her.pose(**more, R_=held(c + V((-.062, 0, .035))), L_=held(c + V((.062, 0, .035)), 1)); s.her.face('neutral', **f)


def broke():
    """It breaks after one word too few."""
    s = terrace(); a, p = B.broke, L.broke2
    def pose(t):
        step((((.02, -5.0, .82), (.02, -.6, .66), .84), ((.02, -5.0, .82), (.02, -.6, .68), .76)), ss(a, B.block, t)); c = t > p.b - .30
        hers(s, t, 1, a, lean=2 - breathing((a,), t), yaw=-2 - 4 * c, pitch=1 + 5 * ss(p.b - .2, p.b + .1, t), roll=2 - 5 * c, shrug=.026 + .010 * breathing((a,), t), brow='worried' if not c else 'hurt', lid='open' if not c else 'wide', gaze=(0, 0) if not c else (-1, -1), mouth=talk('broke2') or 'uneasy')
    return pose


def block():
    """She runs for her room. Chintu is in the doorway, delighted."""
    s = terrace(); a, p = B.block, L.again1; at_ = M.Translation((-.20, .02, -.10)) @ M.Rotation(R(8), 4, 'Z') @ M.Scale(.78, 4); he = stand('char_brother', at_); s.pages.root.matrix_world = M.Translation((3, 0, 0))
    def pose(t):
        step((((-.10, -5.0, .78), (-.13, 0, .425), .80), ((-.10, -5.0, .78), (-.15, 0, .425), .74)), ss(a, B.dusk, t)); u = ss(a, a + .25, t); hop = .035 * abs(sin((t - p.a) * 7)) * (p.a - .1 < t < p.b); he.arm.matrix_world = M.Translation((0, 0, hop)) @ at_
        s.her.arm.matrix_world = M.Translation(V((.30, -.70, -.02)).lerp(V((.12, -.42, -.02)), u)) @ M.Rotation(R(mix(120, 158, u)), 4, 'Z'); s.her.pose(lean=9 - 5 * u, yaw=8, pitch=8 * u, shrug=.02)
        arm = lambda e: ((e * .43, -.03, .60), (e, -.05, .35), (0, 1, .1) if 0 else (0, -1, .1), (e * .4, .3, -1), 'rest'); act(he, 'glee', still=True, yaw=8, pitch=-6, roll=-5 + 5 * ss(p.a, p.a + .2, t), lean=5, lid='wide', brow='happy', gaze=(1, 0), mouth='grin' if now.n % 4 or not talk('again1') else 'talk3', hands=dict(R_=arm(-1), L_=arm(1)))
    return pose


def late():
    """Evening. It breaks again. She sways back, but this time she stays, breathes out, and says it to the end."""
    s = terrace(1); a, p, b, w = B.dusk, L.broke3, B.breath, L.whole
    def pose(t):
        step((((-.75, -4.9, .82), (.0, -.6, .650), .80), ((-.55, -5.0, .82), (.01, -.6, .665), .68)), ss(b - .1, w.a, t)); c = t > p.b - .30; back = ss(p.b, p.b + .2, t) - ss(b, b + .25, t); full = ss(b - .22, b, t) - ss(b + .02, b + .55, t); calm = ss(b + .02, b + .55, t); done = t > w.b - .3
        s.her.root = OUT @ M.Translation((.03 * back, .09 * back, 0)); s.her.arm.matrix_world = s.her.root
        hers(s, t, 1 - .8 * calm, a, lean=2 - 5 * back - 2 * full + calm, yaw=-2 - 10 * back, pitch=1 + 5 * back - 3 * full + 1 * calm, roll=2 - 4 * back, shrug=.026 * (1 - calm) + .010 * full - .006 * calm, brow='worried' if not c else 'hurt' if t < b else 'worried' if t < w.a + .8 else 'neutral', lid='open' if t < b else 'half' if b <= t < b + .09 or b + .48 < t < b + .58 else 'shut' if t < b + .48 else 'open', gaze=(0, 0) if not back > .3 else (-2, -1),
             mouth=talk('broke3', 'whole') or ('uneasy' if t < b else 'um' if t < b + .56 else 'flat'))
    return pose


def used_to_it():
    """She says the rest of it to people who have stopped staring: Dadi shells her peas, Amma nods, Chintu knows it by heart."""
    s = table(1); a = B.family2; he = Actor('char_brother', M.Translation((-.03, .34, .20)) @ M.Scale(.76, 4))
    def pose(t):
        step((((0, -4.2, .94), (-.005, 0, .62), 1.08), ((0, -4.2, .94), (-.005, 0, .625), 1.03)), ss(a, B.crowd, t)); work = .012 * sin(now.n * 1.6); nod = 5 * max(0, sin((t - a) * 6.5))
        shelling(s, 0, work, yaw=-2, pitch=17, roll=-3, lean=9, brow='neutral', lid='soft', gaze=(0, -3), mouth='smile'); shelling(s, 1, 0, yaw=-4, pitch=-1 + nod, roll=-4, lean=5, brow='happy', lid='open', gaze=(0, 0), mouth='smile')
        act(he, 'glee', still=True, yaw=3, pitch=-4, roll=5, lean=0, lid='open', brow='happy', gaze=(0, 0), mouth='grin')
    return pose


def crowd2(): return crowd(B.crowd, B.hall2)      # presentation day again: the same picture


def still():
    """Back in the hall, close. The eyes are gone; her brother's word is there."""
    s = hall(); a, g = B.still, L.again
    def pose(t):
        step((((-.13, -4.6, .80), (-.155, 0, .655), .56), ((-.13, -4.6, .80), (-.155, 0, .645), .52)), ss(a, B.whole, t)); on = ss(g.a - .05, g.a + .15, t)
        scared(s, t, (), .25, calm=1, t0=a, lean=1, yaw=-2, pitch=3 - 4 * on, roll=1 - on, brow='neutral', lid='open', gaze=(0, 0), mouth='calm' if t < g.b else 'flat')
    return pose


def whole():
    """Her voice is steady now. Shoulders down, eyes on them; the pages hardly move, and near the end she smiles a little."""
    s = hall(); a, p = B.whole, L.whole2
    def pose(t):
        step((((-.10, -4.6, .82), (-.13, 0, .660), .72), WIDE), ss(a + .5, B.faces, t)); e = ss(p.a + .9, p.a + 1.4, t); sway = sin((t - p.a) * 2.2)
        scared(s, t, ('whole2',), .22 - .10 * e, calm=1, t0=a, c=CLICK + V((-.02 * e, -.03 * e, .05 * e + .006 * sway)), lean=2 + e, yaw=-2 + 3 * sway * e, pitch=-1 + 1.5 * (now.n // 4 % 2) * (p.a < t < p.b), roll=0, brow='neutral' if t < p.a + 2 else 'happy', lid=blink(t, 'open', first=p.a + 1.5, every=9), gaze=steps(t, p.a + .6, [(0, 0)] * 6 + [(-1, 0)] * 7 + [(1, 0)] * 8 + [(0, 0)]), mouth='flat' if t < p.a else 'smile')
    return pose


def faces():
    """Everyone is still watching. That is all it is."""
    seats(); all_ = full(); a = B.faces
    def pose(t):
        step((((0, 3.2, 1.45), (0, -1.2, 1.12), 2.05), ((0, 3.0, 1.42), (0, -1.1, 1.08), 1.88)), ss(a, B.click, t))      # the wall above them leaves room for the end credit
        for i, p in enumerate(all_): p.look(3 * sin(i * 2.1), 2 + 2 * sin(i * 1.3 + t * 2) * (i % 3 == 0))
    return pose


def click():
    """Her thumb presses, the next slide comes up, and she smiles."""
    s = hall(); a, k = B.click, B.click2
    def pose(t):
        after = t >= k; s.room.swap('slide', '2' if after else '1'); step((((-.17, -4.6, .84), (-.17, 0, .67), 1.02), ((-.17, -4.6, .84), (-.17, 0, .67), .98)), ss(a, a + .8, t)); u = ss(a, a + .3, t); press = .008 * (k - .05 <= t < k + .12)
        scared(s, t, (), .12, calm=1, t0=a, c=CLICK + V((0, -.02, .08 * u - press)), lean=3, yaw=-3, pitch=0, roll=1, brow='neutral', lid='open', gaze=(0, 0), mouth='calm' if not after else 'smile')
    return pose


def thumb():                                              # alone among giant eyes
    her = stand('char_lead_red'); F = things.FACE; cutout('night', things.rect(-4, -4, 4, 5), (V((0, 2.6, 0)), *F[1:]), 0, 'sky_night', .004)
    for x, z, k in ((-.168, .872, .18), (.172, .866, .18), (-.186, .762, .17), (.188, .754, .18), (-.176, .652, .17), (.180, .642, .17)):
        e = Thing('prop_eye', M.Translation((x * 1.14, .62, z)) @ M.Scale(k, 4)); look = V((-x, 0, .74 - z)).normalized() * .13
        for o in e.parts:
            if 'iris' in o: o.matrix_basis = M.Translation(V((look.x, 0, look.z * .5))) @ o.matrix_basis
    area('key', (-1.4, -2.2, 1.7), (0, 0, .7), (1, 1), 105, (1, .90, .80)); area('front', (.6, -2.6, 1.0), (0, 0, .6), (1.4, 1.4), 40, (.85, .88, 1)); area('rim', (.9, .5, 1.5), (0, 0, .7), (.5, .8), 26, (.7, .8, 1)); glow((.25, .35, .85), .5)
    shot = ((0, -4.4, .89), (0, 0, .805), .68); step((shot, shot), 0)
    act(her, 'startled', yaw=-4, pitch=2, roll=4, lean=1, still=True, brow='hurt', lid='wide', gaze=(2, 1), mouth='worried', hands=dict(R_=((-.045, -.20, .43), (.5, -.2, .8), (-.3, -1, 0), (-.8, .1, -1), 'hold'), L_=((.045, -.20, .41), (-.5, -.2, .8), (.3, -1, 0), (.8, .1, -1), 'hold')))


SHOTS = [(0, door), (B.family, family), (B.shut, shut), (B.alone, alone), (B.hall, crowd1), (B.stage, crack), (B.eyes, eyes), (B.flee, flee), (B.turn, turn), (B.steps, steps_), (B.realise, realise), (B.verse, verse), (B.open, opened), (B.look2, look_up), (B.broke, broke), (B.block, block), (B.dusk, late),
         (B.family2, used_to_it), (B.crowd, crowd2), (B.hall2, crack2), (B.eyes2, eyes2), (B.still, still), (B.whole, whole), (B.faces, faces), (B.click, click)]
