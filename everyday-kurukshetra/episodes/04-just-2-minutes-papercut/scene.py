# Episode 4: just 2 minutes, in papercut. Each call pops up on top of her report, like a page of a pop-up book.
# engine/papercut/play.py runs this and gives it everything it uses.
IN = lambda x, y, turn=0: BODY @ M.Translation((x, y, DESK)) @ M.Rotation(R(turn), 4, 'Z')
PHONE, CUP = IN(-.205, -.52, 184), IN(-.13, -.71, 200)
SPOT = [(.13, -.10, .22, .46), (-.15, -.32, .12, .42), (.01, -.56, .12, .48)]       # the three calls on her report: x, y, z, size
FOCUS, SINCERE = dict(mouth='calm', gaze=(1, -1)), dict(brow='worried', mouth='calm', lid='open')
_blink, LATER = blink, L['stuck'].a - .15                                              # the opening made every later blink this much later
def blink(t, lid=None, every=2.9, first=1.2): return _blink(t - LATER, lid, every, first)
RING = lambda t, a: t >= a and int((t - a) * 12) % 10 < 7                            # rings, stops for breath, rings


# ---------- places
def near(when, lens=105, up=-.10, side=.02, dx=0, **k):
    """Her face, large, in front of the window."""
    s = office(when); her = s['her']; act(her, 'neutral', yaw=-20); c = her.at('head', (0, -.13, .74)); s['phone'].root.matrix_world = PHONE; s['cup'].root.matrix_world = CUP
    s['blue'] = area('call glow', BODY @ V((-.16, -.55, .40)), BODY @ V((0, -.1, .75)), (.25, .25), 0, (.35, .62, 1))
    def cam(t, a, b, push=.05): camera((-.05 + dx, -2.75, .84), tuple(c + V((side, 0, up))), lens=lens * (1 + push * ss(a, b, t)), focus=c, **k)
    s['cam'] = cam; cam(0, 0, 1); return s


def sparks(s):
    """Paper sparks over the phone while it rings."""
    s['marks'] = []
    for k in range(2):
        for i, a in enumerate((-.75, 0, .75) if k else (-.4, .4)):
            d, r = V((sin(a), 0, cos(a))), V((cos(a), 0, -sin(a))); p = PHONE.translation + V((0, 0, .035)) + d * .035
            o = cutout('spark', [(-.004, 0), (.004, 0), (.006, .036), (-.006, .036)], (p, r, d, V((0, -1, 0))), 0, 'orange', .0015); o['k'] = k; s['marks'].append(o)


def desk(when, steam='0'):
    """Her at work, with the phone beside the laptop."""
    s = office(when); her = s['her']; act(her, 'neutral', yaw=-20); s['phone'].root.matrix_world = PHONE; s['cup'].root.matrix_world = CUP; s['cup'].swap('steam', steam)
    c = her.at('head', (-.03, -.13, .8)); sparks(s); s['flash'] = .55
    s['blue'] = area('call glow', BODY @ V((-.2, -.5, .5)), BODY @ V((-.05, -.1, .6)), (.2, .2), 0, (.35, .62, 1))
    s['cam'] = lambda t, a, b, push=.04: camera((-.05, -2.95, 1.12), (.15, 0, .48), lens=88 * (1 + push * ss(a, b, t)), fstop=2.2, focus=c)
    return s


def ring(s, on):
    """The phone lights up and shakes."""
    n = now.n; s['phone'].swap('call', 'on' if on else 'off'); s['blue'].data.energy = (1 + .4 * (n % 2)) * s.get('flash', 1.1) * bool(on)
    for o in s['phone'].parts:
        if o.get('swap', '').startswith('time:'): o.data.materials[0] = things.sheets.MATS['report' if on else 'white']      # dark on the lit screen
    s['phone'].root.matrix_world = PHONE @ M.Rotation(R((-2.5, 2.5)[n % 2] * bool(on)), 4, 'Z')
    for o in s.get('marks', []): o.hide_render = not (on and o['k'] == n // 2 % 2)


def card(m, name='colleague', button=True):
    c = Thing('prop_call_card', m, wall=name); a = Actor(f'char_{name}', m, bust=True)
    for o in c.parts:
        if not button and ('button' in o or o.name.startswith('handset')): o.hide_render = True
    seen = [o for o in c.parts + a.parts if not o.hide_render and o.get('swap', '').split(':')[0] not in ('brow', 'lid', 'mouth', 'gaze')]
    def stand(u):                                         # folded flat = put away; call it after act(), which shows the face
        c.root.matrix_world = a.arm.matrix_world = fold(m, u)
        for o in seen if u > 0 else c.parts + a.parts: o.hide_render = u <= 0
    return SimpleNamespace(who=a, stand=stand)


OPEN, SHUT = (.12, .45, .8, 1.06, .98, 1), (1.05, .75, .4, .1, 0)


def report(when, pct=20, calls=(0,), far=False):
    """Her report, as big as she sees it, and the calls on top of it."""
    Thing('room_office', sky='dusk' if when == 'night' else when); light('dusk' if when == 'night' else when)
    front = area('front', (0, -2.4, 1.2), (0, 0, .5), (1.2, 1.2), 9 if when == 'night' else 22, (.75, .8, 1) if when == 'night' else (1, .94, .86))
    if when == 'night':
        for o in bpy.data.objects:
            if o.type == 'LIGHT' and o != front: o.data.energy *= .35
        sc.world.node_tree.nodes['Background'].inputs[1].default_value = .3
    rep = Thing('prop_report', M.Translation((0, 0, .05))); rep.done(pct)
    cards = [card(M.Translation(SPOT[i][:3]) @ M.Scale(SPOT[i][3], 4)) for i in calls]
    def cam(t, a, b): camera((0, -3.75, .62) if far else (0, -2.95, .55), (0, 0, .60) if far else (0, 0, .45), lens=86 * (1 + .025 * ss(a, b, t)), fstop=8, focus=(0, -.45, .4))
    return SimpleNamespace(rep=rep, cards=cards, cam=cam, front=front)


def call(name, when='morning', small=(), clock=False):
    """Someone on a call, as she sees them, with the small pictures on the right."""
    b = Thing('prop_call_card', M.Translation((0, .30, -1.2)) @ M.Scale(3, 4), wall=name)
    for o in b.parts:
        if o.name.startswith(('frame', 'hang', 'handset')): o.hide_render = True
    light(when); who = Actor(f'char_{name}'); act(who, 'neutral', yaw=5)
    if when == 'dusk': area('front', (.2, -2.4, 1.2), (0, 0, .7), (1, 1), 9, (1, .88, .80))
    side = .038 if clock else .058                        # room for the clock on the left
    def cam(t, a, b): camera((side, -2.75, .76), (side, 0, .625), lens=114 * (1 + .02 * ss(a, b, t)), focus=who.at('head', (0, -.13, .8)))
    cam(0, 0, 1); S = [card(M.Translation((.186, -.10, .722 - .138 * i)) @ M.Scale(.20, 4), n, button=False).who for i, n in enumerate(small)]
    if clock:
        p = spot(52, 345, 2.75 - .12); r = bpy.context.scene.camera.matrix_world.to_3x3(); words('6:30 PM', 0, 0, .041, 'report', (p, r @ V((1, 0, 0)), r @ V((0, 1, 0)), r @ V((0, 0, 1))), align='LEFT')
    return SimpleNamespace(who=who, small=S, cam=cam)


def over(when, time, arm=False):
    """Her own view of the phone on the desk."""
    s = office(when); her = s['her']; s['phone'].root.matrix_world = PHONE; s['cup'].root.matrix_world = CUP; s['phone'].swap('time', time); s['cup'].swap('steam', '0' if arm else None); s['laptop'].root.matrix_world = IN(.045, -.50, 2)
    act(her, 'neutral')
    for o in her.parts:
        if not (arm and (o.parent_bone in ('upR', 'foreR', 'handR'))): o.hide_render = o.hide_viewport = True
    s['blue'] = area('call glow', PHONE @ V((0, 0, .3)), PHONE.translation, (.2, .2), 0, (.45, .68, 1))
    s['cam'] = lambda t, a, b: camera(BODY @ V((-.165, -.10, 1.02)), BODY @ V((-.165, -.500, DESK)), lens=58 * (1 + .05 * ss(a, b, t)), fstop=4, focus=PHONE.translation); s['flash'] = .3
    return s


breath = lambda t: .5 * sin(t * 2.1)
def keys(t): return typing((0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 0)[now.n % 12])


# ---------- shots
def hook():                                               # she is working; the phone rings; the call stands up out of it
    s = near('morning', lens=92, up=-.165, side=.05, fstop=6); her = s['her']; x, k = L['stuck'].a - .1, .33; p = spot(770, 1500, 2.25); d = p - sc.camera.location
    c = card(M.Translation(p) @ M.Rotation(-math.atan2(d.x, d.y), 4, 'Z') @ M.Rotation(math.atan2(d.z, d.y), 4, 'X') @ M.Translation((0, 0, -.655 * k)) @ M.Scale(k, 4))      # turned to face us
    sparks(s); only = bpy.data.collections.new('her'); [only.objects.link(o) for o in her.parts]; s['blue'].light_linking.receiver_collection = only; s['flash'] = 2      # the flashes fall on her, not on the call
    def pose(t):
        r = t >= B.ring1; j = steps(t, B.ring1, (0, -2.5, -4, -3, -2.5)); u = ss(B.ring1 + .1, B.ring1 + .35, t); up = ss(x, x + .35, t)
        s['cam'](t, 0, L['stuck'].b, .08); ring(s, r)
        for o in s['marks']: o.hide_render = o.hide_render or t >= x
        act(her, 'startled' if r else 'neutral', yaw=mix(mix(-15, -29, u), -23, up), pitch=(3 + j + 6 * u - 5 * up) if r else 8 + .5 * (now.n % 4 < 2), lean=3 + (j if r else 1), roll=3 * u, hands=typing() if r else keys(t),
            **(dict(lid=blink(t, None, first=1.45), gaze=(-1, -2) if .1 < t - B.ring1 and t < x + .1 else (0, 0)) if r else FOCUS))
        act(c.who, 'plead', yaw=5 * sin(t * 2.4), pitch=4, roll=-5 + 3 * sin(t * 3), mouth=talk('stuck')); c.stand(steps(t, x, OPEN) if t >= x - .04 else 0)
    return pose


def plea():
    s = call('colleague', small=('lead',))
    def pose(t):
        a = AT['plea']; s.cam(t, a, a + 2); act(s.who, 'plead', yaw=5 + 3 * sin(t * 2.2), pitch=3 + 3 * ss(a + .5, a + 1, t), roll=5 * ss(a + .4, a + .9, t), lean=3 + 2 * ss(a, a + .7, t), mouth=talk('please'))
        act(s.small[0], 'startled', yaw=-6, pitch=4, lid=blink(t, None, first=2.9))
    return pose


def ask():
    s = report('morning'); a = AT['ask']
    def pose(t):
        s.cam(t, a, a + 1.7); c = s.cards[0]; c.stand(steps(t, a, OPEN)); act(c.who, 'plead', yaw=-4, pitch=3, roll=6 * ss(a + .3, a + .8, t), mouth=talk('ask'))
    return pose


def doubt():                                              # her eyes go from the phone to the work
    s = desk('morning'); a = AT['doubt']
    def pose(t):
        u = ss(a + .7, a + 1.1, t); s['cam'](t, a, a + 1.9); ring(s, RING(t, a)); s['cup'].swap('steam', str(now.n // 3 % 3))
        act(s['her'], 'worried', yaw=mix(-30, -14, u), pitch=mix(12, 6, u), roll=mix(5, 0, u), lean=4 + breath(t), hands=typing(), gaze=(-1, -2) if u < .5 else (1, -1), lid=blink(t, None, first=6.35))
    return pose


def doubt2():
    s = near('morning'); a = L['team'].a - .1
    def pose(t):
        s['cam'](t, a, a + 1.5, .07); ring(s, True); act(s['her'], 'worried', yaw=-24, pitch=4 + 3 * ss(a, a + 1, t), roll=4, lean=4 + breath(t), hands=typing(), gaze=(-1, -1) if t < a + .7 else (0, 0), lid=blink(t, None, first=8.6))
    return pose


def yes():                                                # the smile goes on like a mask
    s = near('morning'); a = AT['yes']
    def pose(t):
        s['cam'](t, a, a + 1.3); ring(s, t < a + .2); x = L['course']
        nod = 7 * sin(pi * min(1, max(0, (t - x.a) / .5))); act(s['her'], 'worried' if t < a + .17 else 'forced', yaw=-24, pitch=3 + nod - 2 * ss(x.b, x.b + .2, t), roll=mix(4, -3, ss(a, a + .4, t)), lean=3, hands=typing(), mouth=talk('course'), lid=blink(t, None, first=10.25))
    return pose


def life():
    s = report('morning'); a = AT['life']
    def pose(t): s.cam(t, a, a + 2); s.cards[0].stand(1); act(s.cards[0].who, 'glee', yaw=6 * sin((t - a) * 5), pitch=2 + 4 * abs(sin((t - a) * 5)), roll=5 * sin((t - a) * 5), mouth=talk('life'))
    return pose


def noon():
    s = desk('afternoon', None); a = AT['noon']
    def pose(t):
        s['cam'](t, a, a + 1.5); r = t >= B.ring2; u = ss(B.ring2, B.ring2 + .35, t); ring(s, r)
        act(s['her'], 'worried' if r else 'neutral', yaw=mix(-14, -30, u), pitch=mix(9, 11, u) + (0 if r else .5 * (now.n % 4 < 2)), roll=5 * u, lean=5, hands=typing() if r else keys(t), **(dict(gaze=(-1, -2)) if r else FOCUS))
    return pose


def more():
    s = report('afternoon', calls=(0, 1)); a = AT['more']
    def pose(t):
        s.cam(t, a, a + 1.2); s.cards[0].stand(1); s.cards[1].stand(steps(t, a, OPEN)); act(s.cards[0].who, 'sly', yaw=-4, roll=-2); act(s.cards[1].who, 'sly', yaw=6, roll=4 * ss(a + .3, a + .7, t), mouth=talk('more'))
    return pose


def late():
    s = desk('dusk', None); a = AT['late']
    def pose(t):
        s['cam'](t, a, a + 1.6); r = t >= B.ring3; u = ss(B.ring3 + .1, B.ring3 + .6, t); ring(s, r)
        act(s['her'], 'tired', yaw=mix(-16, -29, u), pitch=mix(13, 12, u) + 2 * ss(a, a + .7, t), roll=mix(2, 6, u), lean=9 + breath(t), hands=typing() if r else typing(now.n // 5), lid=blink(t, None, first=15.6), gaze=(-1, -2) if u > .4 else (1, -1))
    return pose


def last_():
    s = report('dusk', calls=(0, 1, 2)); a = AT['last']
    def pose(t):
        s.cam(t, a, a + 2); [c.stand(1) for c in s.cards[:2]]; s.cards[2].stand(steps(t, a, OPEN)); act(s.cards[0].who, 'sly', yaw=-4, roll=-2); act(s.cards[1].who, 'sly', yaw=6, roll=3)
        act(s.cards[2].who, 'plead' if t < L['last'].b - .45 else 'sly', yaw=4 * sin((t - a) * 3), pitch=3, roll=-5 * ss(a + .4, a + .9, t), mouth=talk('last'))
    return pose


def update():
    s = call('manager', 'dusk', ('lead', 'colleague'), True); a = AT['update']
    def pose(t):
        s.cam(t, a, a + 2.3); act(s.who, 'neutral', yaw=mix(8, 2, ss(a + .8, a + 1.3, t)), pitch=2 + 3 * sin((t - a) * 3.2), roll=2, lean=4, mouth=talk('update') or 'calm', lid=blink(t, None, first=20.2))
        act(s.small[0], 'tired', yaw=-6, pitch=6); act(s.small[1], 'sly', yaw=-5, roll=3)
    return pose


def meet():                                               # the credit goes to someone else; her smile falls, piece by piece
    s = call('colleague', 'dusk', ('lead',), True); a, x = AT['meet'], L['fixed'].a + .5
    def pose(t):
        s.cam(t, a, a + 1.5); act(s.who, 'glee', yaw=4, pitch=0 - 3 * ss(a, a + .4, t) + 5 * ss(L['fixed'].b, L['fixed'].b + .4, t), roll=-5 * ss(a + .1, a + .5, t), lean=2, mouth=talk('fixed'))
        act(s.small[0], 'forced' if t < x + .2 else 'hurt', yaw=-6, pitch=3 + 9 * ss(x, x + .5, t), mouth=steps(t, x, ('forced', 'calm', 'flat', 'worried', 'sad')), gaze=(0, 0) if t < x + .3 else (0, -1))
    return pose


def boss():
    s = call('manager', 'dusk', ('lead', 'colleague'), True); a = AT['boss']
    def pose(t):
        s.cam(t, a, a + 1.7); act(s.who, 'firm', yaw=mix(2, 9, ss(a, a + .4, t)), pitch=3 + 5 * ss(a + .5, a + 1, t), roll=-2, lean=5, mouth=talk('report') or 'flat', lid=blink(t, None, first=24))
        act(s.small[0], 'startled', yaw=-6, pitch=mix(10, 3, ss(a + .7, a + 1, t))); act(s.small[1], 'glee', yaw=-5, roll=3)
    return pose


def fall():
    s = near('dusk'); a, x = AT['fall'], L['still'].a
    def pose(t):
        u = ss(a + .2, x, t); s['cam'](t, a, a + 2.3); act(s['her'], 'worried' if t < x - .35 else 'hurt', yaw=-22 + 4 * u, pitch=4 + 9 * u, roll=2 + 5 * u, lean=3 + 5 * u, hands=typing(), mouth=talk('still'), gaze=(0, 0) if t < x - .5 else (0, -1) if t < x + .2 else (0, -2), lid=blink(t, None, first=24.95))
    return pose


def verse():                                              # the calls fold away one by one, until only her own work is left
    s = report('night', calls=(0, 1, 2), far=True); a, b = AT['verse'], AT['hot']; own = area('own light', (-.5, -1.6, 1.5), (0, 0, .5), (.7, .7), 0, (1, .84, .60))
    def pose(t):
        s.cam(t, a, b); own.data.energy = 30 * ss(B.clear - .2, B.clear + .5, t)
        for c, at, yaw in zip(s.cards, (B.shut3, B.shut2, B.shut1), (-4, 6, 0)): act(c.who, 'sly', yaw=yaw, roll=yaw / 2, lid=blink(t, None, first=27.4 + yaw / 9)); c.stand(1 if t < at else steps(t, at, SHUT))
    return pose


def hot():
    s = desk('morning'); a = AT['hot']
    def pose(t):
        s['cam'](t, a, a + 1.3); r = t >= B.ring4; u = ss(B.ring4, B.ring4 + .35, t); ring(s, r); s['cup'].swap('steam', str(now.n // 3 % 3))
        act(s['her'], 'neutral', yaw=mix(-14, -29, u), pitch=mix(9, 9, u) + (0 if r else .5 * (now.n % 4 < 2)), roll=3 * u, lean=4, hands=typing() if r else keys(t), mouth='calm', gaze=(-1, -2) if r else (1, -1))
    return pose


def reach():                                              # her hand goes to the phone, and stops above it
    s = over('morning', '10:00', True); a = AT['reach']; her = s['her']
    def pose(t):
        s['cam'](t, a, a + 1.2); ring(s, RING(t, a - .3)); s['cup'].swap('steam', str(now.n // 3 % 3)); u = ss(a - .15, a + .5, t); w = V((-.13, -.28, DESK + .10)).lerp(V((-.165, -.375, DESK + .075)), u) + V((0, 0, .004 * sin(t * 9) * u))
        act(her, 'neutral', hands=dict(R_=(w, (-.20, -1, -.10), (0, -.1, 1), (-.8, .3, -.6), 'rest')))
    return pose


def choose():
    s = near('morning'); a = AT['choose']; x = L['drop'].a + .7
    def pose(t):
        u = ss(x - .1, x + .3, t); s['cam'](t, a, a + 1.9, .06); ring(s, RING(t, a)); act(s['her'], 'neutral' if t < x else 'firm', yaw=mix(-28, -24, u), pitch=mix(9, 0, u), roll=mix(4, 0, u), lean=mix(5, 2, u), hands=typing(), mouth='flat' if t < x else 'calm', gaze=(-1, -2) if t < x else (0, 0), lid=blink(t, None, first=37.5))
    return pose


def answer():
    s = near('morning'); a = AT['answer']
    def pose(t): s['cam'](t, a, a + 1.7); act(s['her'], 'firm', yaw=-24, pitch=1 + 3 * sin((t - a) * 3), roll=-2, lean=2, hands=typing(), mouth=talk('middle'), brow='neutral', lid=blink(t, None, first=40.25))
    return pose


def answer2():
    s = report('morning', calls=(2,)); a = L['send'].a - .1
    def pose(t): s.cam(t, a, a + 1.4); s.cards[0].stand(1); act(s.cards[0].who, 'plead', yaw=2, pitch=3, roll=4 - 5 * ss(a + .5, a + 1, t), mouth='flat' if t > a + .6 else None, lid=blink(t, None, first=41.1))
    return pose


def answer3():
    s = near('morning', lens=116, up=-.09); a = L['four'].a - .1
    def pose(t): s['cam'](t, a, a + 1.2, .04); act(s['her'], 'smile', yaw=-25, pitch=2 + 3 * sin((t - a) * 3.2), roll=3, lean=1, hands=typing(), mouth=talk('four') or 'calm', brow='neutral', lid='open')
    return pose


def hush():                                               # nobody has said this to her before
    s = call('colleague', small=('lead',)); a, x = AT['hush'], L['oh'].a
    def pose(t):
        s.cam(t, a, a + 3); u = ss(x + .7, x + 1.2, t); lid = steps(t, a, [None] * 5 + ['half', 'shut', 'half', None, 'half', 'shut', 'half', None]) if t < x else None
        act(s.who, 'startled' if t < x + .8 else 'neutral', yaw=5, pitch=2 - 4 * ss(a + .1, a + .4, t) + 8 * u, roll=5 * u, lean=3 - 2 * ss(a, a + .4, t) + 3 * u, lid=lid, mouth=('talk4' if talk('oh') and t < x + .5 else talk('oh')) or ('flat' if t < x + 1 else 'calm'), gaze=(0, 0) if t < x + .3 or t > x + 1 else (-1, -1))
        act(s.small[0], 'smile', yaw=-6, pitch=2, brow='neutral', lid=blink(t, None, first=44.6), mouth='calm')
    return pose


def work():
    s = desk('morning'); a = AT['work']
    def pose(t): s['cam'](t, a, a + 1.3); ring(s, False); s['cup'].swap('steam', str(now.n // 3 % 3)); act(s['her'], 'neutral', yaw=-13, pitch=8 + .5 * (now.n % 4 < 2), lean=4, hands=keys(t), mouth='calm', brow='firm', gaze=(1, -1))
    return pose


def sip():
    s = near('morning', lens=98, up=-.12); a = AT['sip']; her = s['her']; s['cup'].swap('saucer', None)
    def pose(t):
        u = ss(a - .25, a + .6, t) - .35 * ss(a + 1.35, a + 1.75, t); s['cam'](t, a, a + 1.7, .02); s['cup'].swap('steam', str(now.n // 3 % 3)); shut = u > .85
        turn = dict(yaw=-14, pitch=mix(6, 3, u) - 3 * shut, lean=mix(3, 1, u)); act(her, 'smile', **turn); lips = BODY.inverted() @ her.at('head', (.004, -.156, .660))
        p = V((.05, -.42, .43)).lerp(lips, u)           # her far hand, so we see the cup
        act(her, 'smile', **turn, hands=dict(R_=typing()['R_'], L_=(p + V((.066, .046, -.022)), (-.25, -1, .05), (1, -.25, .1), (.8, .2, -1), 'hold')), lid='shut' if shut else 'soft', gaze=(0, -1))
        s['cup'].root.matrix_world = BODY @ M.Translation(p) @ M.Rotation(R(14 * u), 4, 'X') @ M.Rotation(R(-25), 4, 'Z') @ M.Translation((0, 0, -.040))
    return pose


def done():
    s = report('morning', calls=()); a = AT['done']; at = M.Translation((0, 0, .05)); rest = light
    def pose(t):
        if t >= a + .8 and s.front['when'] == 'morning': swap('afternoon')
        s.cam(t, a, a + 2.1); s.rep.done(mix(20, 100, ss(a, B.full, t))); u = 1 if t < B.close - .2 else steps(t, B.close - .2, (1.05, .8, .5, .2, .05)); hop = steps(t, B.full, (1, 1.03, 1.015, 1)) if t >= B.full else 1
        s.rep.root.matrix_world = at @ M.Rotation(R(88 * (1 - u)), 4, 'X') @ M.Scale(hop, 4)
        if u <= 0: [setattr(o, 'hide_render', True) for o in s.rep.parts]
    s.front['when'] = 'morning'; room = next(o for o in bpy.data.objects if o.name.startswith('room_office'))
    def swap(when):                                       # the window moves on to the afternoon while the report fills up
        for o in room.children:
            if o.get('swap', '').startswith('sky:'): o.hide_render = o['swap'] != f'sky:{when}'
        light(when); s.front = area('front', (0, -2.4, 1.2), (0, 0, .5), (1.2, 1.2), 22, (1, .90, .76)); s.front['when'] = when
    return pose


def breathe():                                            # in, and out
    s = near('afternoon'); a = AT['breathe']; s['cup'].swap('steam', None)
    def pose(t):
        up, down = ss(a, a + .5, t), ss(a + .6, a + 1.15, t); s['cam'](t, a, a + 1.4); shut = a + .15 < t < a + 1.05
        act(s['her'], 'smile', yaw=-24, pitch=4 - 7 * up + 8 * down, roll=3 * down, lean=5 - 6 * up + 4 * down, hands=typing(), lid='shut' if shut else 'soft', mouth='calm' if t < a + .7 else 'smile')
    return pose


def clock():
    s = over('afternoon', '4:00'); a = AT['clock']
    def pose(t): s['cam'](t, a, a + 1.3); ring(s, t >= B.ring5)
    return pose


def now_():
    s = call('colleague', 'afternoon', ('lead',)); a = AT['now']
    def pose(t):
        s.cam(t, a, a + 1.5); act(s.who, 'neutral', yaw=4, pitch=2 + 3 * ss(a + .3, a + .8, t), roll=5 * ss(a + .5, a + 1, t), lean=5, **{**SINCERE, 'mouth': talk('now') or 'calm'}); act(s.small[0], 'smile', yaw=-6, pitch=2)
    return pose


def good():
    s = near('afternoon', lens=92, up=-.055); a = AT['good']; s['cup'].swap('steam', None); e = L['good'].b
    def pose(t):
        s['cam'](t, a, a + 3.8, .06); nod = 5 * sin(pi * min(1, max(0, (t - L['yes'].a) / .5))); act(s['her'], 'smile', yaw=-24 + 2 * ss(e, e + .5, t), pitch=1 + nod - 3 * ss(e, e + .6, t), roll=5 * ss(L['good'].a, e, t), lean=2 + breath(t), hands=typing(), mouth=talk('yes', 'good'), lid=blink(t, None, first=57.4, every=1.6))
    return pose


SHOTS = [(AT[n], f) for n, f in dict(hook=hook, plea=plea, ask=ask, doubt=doubt, yes=yes, life=life, noon=noon, more=more, late=late, last=last_, update=update, meet=meet, boss=boss, fall=fall, verse=verse, hot=hot, reach=reach,
                                     choose=choose, answer=answer, hush=hush, work=work, sip=sip, done=done, breathe=breathe, clock=clock, now=now_, good=good).items()]
SHOTS += [(L['team'].a - .1, doubt2), (L['send'].a - .1, answer2), (L['four'].a - .1, answer3)]


def thumb():                                              # worried: the calls don't stop, the report is at 20% and the day is over
    s = near('dusk', lens=108, up=.052, side=-.004, fstop=8); her = s['her']; now.n = 0; cam = sc.camera; X, Y, Z = (cam.matrix_world.to_3x3().col[i].copy() for i in range(3))
    act(her, 'plead', yaw=-34, pitch=5, roll=-6, hands=typing(), brow='hurt', mouth='sad', gaze=(1, 0))
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.data.energy *= .07 if o.name.startswith('on the wall') else .22
    sc.world.node_tree.nodes['Background'].inputs[1].default_value = .10
    c = her.at('head', (0, -.13, .74)); only = bpy.data.collections.new('only her')
    for o in her.parts: only.objects.link(o)
    for l in (area('alarm', spot(1500, 1250, 2.62), c, (.25, .4), 2.6, (1, .10, .05)), area('alarm behind', spot(60, 900, 3.1), c, (.3, .5), 4, (1, .06, .03)), area('key', spot(100, 700, 1.9), c, (.35, .35), 3.2, (1, .84, .70))): l.light_linking.receiver_collection = only
    facing = lambda x, y, depth, turn=0: M.Translation(spot(x, y, depth)) @ M.Rotation(-math.atan2(*(spot(x, y, depth) - cam.location).xy), 4, 'Z') @ M.Rotation(math.atan2((d := spot(x, y, depth) - cam.location).z, d.y), 4, 'X') @ M.Rotation(R(turn), 4, 'Y')
    for x, y, depth, k, turn, face, more in ((20, 1130, 2.55, .27, -10, 'glee', dict(mouth='talk3')), (1020, 1290, 2.45, .25, 8, 'plead', dict(mouth='talk3')), (935, 1690, 2.2, .245, -5, 'sly', {})):
        w = card(facing(x, y, depth, turn) @ M.Translation((0, 0, -.655 * k)) @ M.Scale(k, 4)); act(w.who, face, yaw=4 if x > 540 else -4, roll=-3, **more); w.stand(1)
    rep = Thing('prop_report', facing(365, 1850, 2.1, -4) @ M.Scale(.42, 4) @ M.Translation((0, 0, -.55))); rep.done(20)
    p, r = spot(905, 915, 2.75), .062; disc = lambda q: [(q * sin(a * pi / 12), q * cos(a * pi / 12)) for a in range(24)]      # the clock: seven in the evening
    hand = lambda a, l, w: [(w * cos(a) + u * sin(a), -w * sin(a) + u * cos(a)) for w, u in ((-w, -.008), (w, -.008), (w * .6, l), (-w * .6, l))]
    for name, pts, lift, mat in (('rim', disc(r * 1.14), 0, 'black'), ('dial', disc(r), .003, 'white'), ('hour', hand(7 * pi / 6, r * .55, .0050), .007, 'black'), ('minute', hand(0, r * .82, .0036), .010, 'black')): cutout(name, pts, (p + Z * lift, X, Y, Z), 0, mat, .002)
    area('on the cards', spot(540, 200, 1.6), spot(700, 1300, 2.5), (.6, .6), 8, (1, .93, .85))
