# Episode 4 rebuilt: just 2 minutes. The calls stand up like a pop-up book and bury her own report.
# engine/papercut/play.py runs this and gives it everything it uses.


def card(m, name='colleague', button=True):
    """A call, with someone in it. stand(u) folds it: 0 flat and put away, 1 upright. button=False: a small picture at the side."""
    c = Thing('prop_call_card_v2' if button else 'prop_call_card', m, wall=name); a = Actor('char_lead_v2' if name == 'lead' else f'char_{name}', m, bust=True)
    for o in c.parts:
        if not button and ('button' in o or o.name.startswith('handset')): o.hide_render = True
    seen = [o for o in c.parts + a.parts if not o.hide_render and o.get('swap', '').split(':')[0] not in ('brow', 'lid', 'mouth', 'gaze')]
    def stand(u):
        c.root.matrix_world = a.arm.matrix_world = fold(m, u)
        for o in seen if u > 0 else c.parts + a.parts: o.hide_render = u <= 0
    return SimpleNamespace(who=a, stand=stand, parts=c.parts)


def hour(clock, h, m=0):
    for o in clock.parts:
        if 'hand' in o: o.matrix_local = M.Rotation(R(dict(hour=h * 30 + m / 2, minute=m * 6, second=0)[o['hand']]), 4, 'Y')


def facing(px, py, depth, k, turn=0, mid=.655):
    """A place for a card: its middle at a point of the picture, turned to the camera. mid = the height that lands on the point."""
    p = spot(px, py, depth); d = p - sc.camera.location
    return M.Translation(p) @ M.Rotation(-math.atan2(d.x, d.y), 4, 'Z') @ M.Rotation(math.atan2(d.z, d.y), 4, 'X') @ M.Rotation(R(turn), 4, 'Y') @ M.Translation((0, 0, -mid * k)) @ M.Scale(k, 4)


def keys(n, lift=0):
    """Typing we can see: the hands take turns to bounce. n = 0 is both at rest; lift = both held just above the keys."""
    h = typing(n); up = dict(R_=(0, .016, .004, 0)[n % 4], L_=(0, 0, .016, .004)[n % 4])
    return {k: (V(v[0]) + V((0, 0, up[k] + lift)), *v[1:]) for k, v in h.items()}


# ---------- shots
def both(when='morning', h=10):
    """Frame 1, and the same moment again after the rewind: the call beside her face, as large as she is."""
    s = SimpleNamespace(**office(when, 'char_lead_v2')); act(s.her, 'neutral', yaw=-20); c = s.her.at('head', (0, -.13, .74))
    camera((-.05, -2.75, .84), tuple(c + V((.030, 0, -.122))), lens=122, fstop=5, focus=c)
    s.clock = Thing('prop_clock', M.Translation(spot(150, 170, 4.0)) @ M.Scale(.52, 4)); hour(s.clock, h)
    area('on the call', spot(860, 300, 2.3), spot(850, 700, 3.0), (.4, .4), 1.6, (1, .93, .86))
    s.call = card(facing(838, 812, 3.05, .87, 2))
    return s


def open_():
    """Pose 0 is the approved frame 1. Her hands stop, her eyes go to her own work and come back."""
    s = both(); bump = lambda t, a: ss(a, a + .17, t) - ss(a + .17, a + .45, t)            # one small nod
    def pose(t):
        stop, down, back = t >= .5, 1.0, 1.75; u = ss(down - .08, down + .2, t) - ss(back - .08, back + .2, t); look = down <= t + .01 < back
        act(s.her, 'startled', yaw=-12 + 3 * u, pitch=3 + 6 * u, roll=-5, lean=2, hands=keys(0 if stop else now.n, .012 * ss(.42, .6, t)), brow='trapped', mouth='pressed', gaze=(1, -3) if look else (2, 0), lid='soft' if look else blink(t, first=2.58, every=99) if t > 2.5 else None, still=True)
        act(s.call.who, 'plead', yaw=-8, pitch=3 + 4 * bump(t, .33) + 4 * bump(t, 1.58), roll=5 + 4 * ss(1.15, 1.5, t), lean=3 + 3 * ss(1.1, 1.6, t), brow='hurt' if t < 1.2 else 'worried', mouth='talk2' if now.n == 0 else talk('ask') or 'flat', gaze=(-2, 0), still=True); s.call.stand(1)
    return pose


# ---------- places
SPOT = [(.13, -.10, .22, .44), (-.15, -.32, .12, .40), (.01, -.56, .10, .46)]          # the three calls on her report: x, y, z, size
OPEN, SHUT = (.12, .45, .8, 1.06, .98, 1), (1.05, .75, .4, .1, 0)
at = lambda looks, t: [g for a, g in looks if a <= t + .01][-1]
nod = lambda t, a, d=.5: sin(pi * min(1, max(0, (t - a) / d)))


def blue(when, b):
    """A thought: the room dims and turns blue. 0 = as it was, 1 = blue."""
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and not o.name.startswith('face'):
            l = o.data; w = l.get('was') or (*l.color, l.energy); l['was'] = list(w); l.color = [mix(x, y, .85 * b) for x, y in zip(w, (.28, .51, 1))]; l.energy = w[3] * (1 - .25 * b)
    g = sc.world.node_tree.nodes['Background']; f, much = LIGHT[when][3:]; g.inputs[0].default_value = (*(mix(x, y, b) for x, y in zip(f, (.30, .50, 1))), 1); g.inputs[1].default_value = much


def face_light(her, watts):
    """A soft light that falls only on her, so her face stays bright while the room goes blue."""
    c = her.at('head', (0, -.13, .74)); l = area('face', c + V((-.35, -1.1, .35)), c, (.5, .5), watts, (1, .90, .80)); only = bpy.data.collections.new('only her')
    for o in her.parts: only.objects.link(o)
    l.light_linking.receiver_collection = only; return l.data


def near(when, lens=105, up=-.10, side=.02, h=None, m=0, pct=None, low=1330, px=490, size=.60):
    """Her face, large. h, m = a clock on the wall. pct = her report low in front, its top edge at the height low."""
    s = SimpleNamespace(**office(when, 'char_lead_v2')); act(s.her, 'neutral', yaw=-20); c = s.her.at('head', (0, -.13, .74))
    def cam(t, a, b, push=.05): camera((-.05, -2.75, .84), tuple(c + V((side, 0, up))), lens=lens * (1 + push * ss(a, b, t)), fstop=14 if pct else 3.2, focus=c)
    s.cam = cam; cam(0, 0, 1)
    if h: s.clock = Thing('prop_clock', M.Translation(spot(125, 560, 4.0)) @ M.Scale(.52, 4)); hour(s.clock, h, m)
    if pct:
        s.rep = Thing('prop_report'); s.rep.done(pct); area('on the report', spot(540, 700, 1.5), spot(px, 1500, 2.1), (.4, .3), 1.5, (1, .93, .86))
        s.low = lambda py: setattr(s.rep.root, 'matrix_world', facing(px, py, 2.1, size, 0, .80)); s.low(low)
    return s


def report(when, pct=20, calls=()):
    """Her report, as big as she sees it, and the calls on top of it."""
    s = SimpleNamespace(room=Thing('room_office', sky=when), rep=Thing('prop_report', M.Translation((0, 0, .05)))); s.rep.done(pct)
    def day(w):
        s.when = w; light(w); s.room.swap('sky', w); area('front', (0, -2.4, 1.2), (0, 0, .5), (1.2, 1.2), 22, (1, .94, .86) if w == 'morning' else (1, .90, .76))
        if w == 'afternoon': area('gold', (.40, .75, 1.05), (.40, 1.43, 1.0), (.6, .8), 9, (1, .58, .16))
    s.day = day; day(when); s.cards = [card(M.Translation(SPOT[i][:3]) @ M.Scale(SPOT[i][3], 4)) for i in calls]
    def cam(t, a, b, x=0, z=0, zoom=.03): u = ss(a, b, t); camera((x * u, -2.95, .55 + z * u), (x * u, 0, .45 + z * u), lens=86 * (1 + zoom * u), fstop=8, focus=(0, -.45, .4))
    s.cam = cam; return s


def call(name, when='morning', small=()):
    """Someone on a call, filling the screen, with the small pictures on the right."""
    b = Thing('prop_call_card', M.Translation((0, .30, -1.2)) @ M.Scale(3, 4), wall=name)
    for o in b.parts:
        if o.name.startswith(('frame', 'hang', 'handset')): o.hide_render = True
    light(when); who = Actor(f'char_{name}'); act(who, 'neutral', yaw=5)
    if when == 'dusk': area('front', (.2, -2.4, 1.2), (0, 0, .7), (1, 1), 9, (1, .88, .80))
    def cam(t, a, b): camera((.05, -2.75, .76), (.05, 0, .640), lens=120 * (1 + .03 * ss(a, b, t)), focus=who.at('head', (0, -.13, .8)))
    cam(0, 0, 1); return SimpleNamespace(who=who, cam=cam, small=[card(M.Translation((.176, -.10, .735 - .150 * i)) @ M.Scale(.22, 4), n, button=False).who for i, n in enumerate(small)])


# ---------- the first day
def doubt():                                              # inside her head: blue. She looks at her own work
    s = near('morning', pct=20, up=-.13); a = B.doubt; lit = face_light(s.her, 0)
    def pose(t):
        s.cam(t, a, a + 1.7, .07); blue('morning', ss(a, a + .25, t)); lit.energy = 12 * ss(a, a + .25, t); u = ss(a + .5, a + .8, t)
        act(s.her, 'startled', yaw=mix(-14, -20, u), pitch=mix(3, 9, u), roll=mix(-5, 1, u), lean=3, hands=typing(), brow='trapped' if t < a + .6 else 'worried', mouth='pressed', lid='soft' if u > .5 and t < a + 1.3 else 'wide', gaze=(2, 0) if u < .5 or t >= a + 1.3 else (0, -3), still=True)
    return pose


def team():                                               # still blue: the colleague frowns and turns away
    s = both(); a, x = B.team, B.team + .5; m = facing(838, 812, 3.05, .87, 2); face_light(s.her, 12)
    def pose(t):
        blue('morning', 1); u = steps(t, x, (0, .1, .35, .7, 1.05, 1)) if t >= x else 0
        act(s.her, 'worried', yaw=-14, pitch=3 + 3 * u, roll=-5 + 3 * u, lean=2 + 3 * u, hands=typing(), brow='hurt' if u > .5 else 'worried', mouth='worried', gaze=(2, 0), still=True)
        act(s.call.who, 'neutral', yaw=-8, pitch=4, roll=-3, brow='firm', mouth='sad', gaze=(-2, 0), still=True); s.call.stand(1); s.call.who.arm.matrix_world = m @ M.Rotation(R(180 * u), 4, 'Z')
    return pose


def yes():                                                # the smile goes on like a mask
    s = near('morning', lens=112); a, x = B.yes, L['course']
    def pose(t):
        s.cam(t, a, a + 1); on = t >= a + .08; smile = {'talk2': 'grin', 'talk3': 'grin'}.get(talk('course'), 'forced')      # she talks through the smile
        act(s.her, 'forced' if on else 'worried', yaw=-22, pitch=3 + 7 * nod(t, x.a), roll=mix(4, -3, ss(a, a + .4, t)), hands=typing(), brow='raised' if on else 'worried', lid='soft' if on else 'open', mouth=smile if on else 'worried', gaze=(0, 0), still=True)
    return pose


def life():
    s = report('morning', calls=(0,)); a = B.life
    def pose(t): s.cam(t, a + .15, a + .9, .115, .05, .27); act(s.cards[0].who, 'glee', yaw=6 * sin((t - a) * 5), pitch=2 + 4 * abs(sin((t - a) * 5)), roll=5 * sin((t - a) * 5), lid='open', mouth=talk('life') or 'smile'); s.cards[0].stand(steps(t, a, OPEN))
    return pose


def more():
    s = report('afternoon', calls=(0, 1)); a = B.noon; x = a + .25
    def pose(t):
        s.cam(t, x, x + .7, .005, -.055, .16); act(s.cards[0].who, 'smile', yaw=-4, roll=-2); s.cards[0].stand(1)
        act(s.cards[1].who, 'plead', yaw=6, roll=6 * ss(x + .3, x + .7, t), pitch=3, mouth=talk('more') or 'calm'); s.cards[1].stand(steps(t, x, OPEN) if t >= x - .01 else 0)
    return pose


def tired():
    s = near('dusk', lens=112); a = B.tired
    def pose(t): s.cam(t, a, a + .6, .04); act(s.her, 'tired', yaw=-18, pitch=8 + 5 * ss(a, a + .5, t), roll=6, lean=8, hands=typing(), mouth='worried', lid='half' if t < a + .16 else 'tired', gaze=(0, -1), still=True)
    return pose


def last_():
    s = report('dusk', calls=(0, 1, 2)); a = B.last
    def pose(t):
        s.cam(t, a, a + 1.8); act(s.cards[0].who, 'smile', yaw=-4, roll=-2); act(s.cards[1].who, 'smile', yaw=6, roll=3); [c.stand(1) for c in s.cards[:2]]
        act(s.cards[2].who, 'plead', yaw=4 * sin((t - a) * 3), pitch=3 + 4 * ss(a + 1.2, a + 1.6, t), roll=-6 * ss(a + .4, a + .9, t), brow='hurt', mouth=talk('last') or 'calm'); s.cards[2].stand(steps(t, a, OPEN))
    return pose


def update():
    s = call('manager', 'dusk', ('lead', 'colleague')); a = B.update
    def pose(t):
        s.cam(t, a, a + 2); act(s.who, 'neutral', yaw=mix(9, 1, ss(a + .8, a + 1.3, t)), pitch=2 + 3 * sin((t - a) * 3.2), roll=2, lean=4, mouth=talk('update') or 'calm', lid=blink(t, None, first=a + 1.5, every=99) if t > a + 1.4 else None)
        act(s.small[0], 'tired', yaw=-6, pitch=6); act(s.small[1], 'smile', yaw=-5, roll=3)
    return pose


def meeting(first):
    """The colleague, proud of the work. first: nobody mentions her, and her smile falls. Later: both of them smile."""
    a = B.meet if first else B.meet2; l = L['fixed' if first else 'fixed2']
    s = call('colleague', 'dusk', ('lead',)); x = l.a + .5
    def pose(t):
        s.cam(t, a, a + 1.4); u = ss(l.b - .1, l.b + .2, t); act(s.who, 'glee', yaw=4 + (0 if first else 8 * u), pitch=-3 * ss(a, a + .4, t) + 6 * u, roll=-5 * ss(a + .1, a + .5, t), lean=2, lid='open', brow='happy', mouth=talk('fixed', 'fixed2') or 'smile', gaze=(0, 0) if first or u < .5 else (2, 0))
        if first: act(s.small[0], 'forced' if t < x + .2 else 'hurt', yaw=-6, pitch=3 + 9 * ss(x, x + .5, t), mouth=steps(t, x, ('forced', 'calm', 'flat', 'worried', 'sad')), gaze=(0, 0) if t < x + .3 else (0, -1))
        else: act(s.small[0], 'smile', yaw=-6, pitch=2 + 6 * nod(t, x, .6))
    return pose


def asks(first):
    a = B.boss if first else B.boss2; s = call('manager', 'dusk', ('lead', 'colleague'))
    def pose(t):
        s.cam(t, a, a + 1.5); act(s.who, 'firm', yaw=mix(2, 11, ss(a, a + .4, t)), pitch=3 + 5 * ss(a + .5, a + 1, t), roll=-2, lean=5, mouth=talk('report', 'report2') or 'flat', brow='firm' if first else 'raised', gaze=(1, 0))
        act(s.small[0], 'startled' if first else 'smile', yaw=-6, pitch=mix(10, 3, ss(a + .7, a + 1, t)) if first else 2); act(s.small[1], 'glee', yaw=-5, roll=3)
    return pose


def fall():                                               # half past six, and nothing to show
    s = near('dusk', h=6, m=30); a, x = B.fall, L['still'].a
    def pose(t):
        u = ss(a + .35, x, t); s.cam(t, a, a + 1.9, .09)
        act(s.her, 'startled' if t < a + .35 else 'hurt', yaw=-22 + 4 * u, pitch=4 + 9 * u, roll=2 + 5 * u, lean=3 + 5 * u, hands=typing(), brow='trapped' if t < a + .35 else 'hurt', mouth=talk('still') or ('pressed' if t < x else 'sad'), gaze=(0, 0) if t < a + .5 else (0, -2) if t < x + .5 else (0, 0) if t < x + .95 else (0, -2), still=True)
    return pose


# ---------- the verse
def reveal():                                             # the calls fold away one by one, and her own work is still at 20%
    s = report('dusk', calls=(0, 1, 2)); a = B.reveal
    def pose(t):
        s.cam(t, a, a + 1.5)
        for c, x, yaw in zip(s.cards, (a + 1.1, a + .7, a + .3), (-4, 6, 0)): act(c.who, 'smile', yaw=yaw, roll=yaw / 2); c.stand(1 if t < x else steps(t, x, SHUT))
    return pose


def verse():                                              # the word beside her face. Hurt eases to calm, then she looks at her own work
    s = near('dusk', side=-.122, up=-.13, pct=20, px=512, size=.57); a = B.verse; area('own light', spot(500, 300, 1.7), s.her.at('head', (0, -.13, .74)), (.5, .5), 5, (1, .84, .60))
    gone = [(Thing('prop_call_card_v2'), px, depth, k, late, turn) for px, depth, k, late, turn in ((600, 3.7, .60, 0, -14), (985, 3.5, .52, .17, 18), (215, 3.6, .55, .29, 11))]; x = L['better'].a + .78 - .12      # on 'another's'
    for c, *_ in gone:
        for o in c.parts:
            if 'swap' in o: o.hide_render = not o['swap'].endswith(':colleague'); o.data.materials[0] = things.sheets.MATS['report']      # nobody on it any more
    for o in s.room.parts: o.hide_render = o.hide_render or o.name.startswith(('leaf', 'pot', 'plant'))      # nothing behind the words
    def pose(t):
        s.cam(t, a, B.back, .13); sc.camera.data.lens = 105 * (1 + .13 * (t - a) / (B.back - a))                    # slow and even
        for c, px, depth, k, late, turn in gone:
            f = max(0, t - x - late); c.root.matrix_world = facing(px, -420 + 1300 * f * f + 900 * f, depth, k, turn * (1 + 2.5 * f))
        u, v = ss(a + 1.0, a + 1.6, t), ss(a + 2.6, a + 2.9, t); full = ss(a + 1.0, a + 1.5, t) - ss(a + 1.6, a + 2.3, t); w = ss(a + 3.9, a + 4.2, t)
        act(s.her, 'neutral', yaw=mix(-14, -22, u), pitch=mix(12, 2, u) + 8 * v - 7 * w - 2 * full, roll=mix(7, 0, u), lean=mix(8, 3, u) - 2 * full, hands=typing(), brow='hurt' if u < .5 else 'neutral' if v < .5 else 'firm', mouth='sad' if u < .3 else 'flat' if v < .5 else 'calm',
            lid='hurt' if u < .2 else 'shut' if full > .5 else 'soft' if .5 < v and w < .5 else 'open', gaze=(0, -2) if u < .4 or (v > .5 and w < .5) else (0, 0), still=True)
    return pose


# ---------- time runs back, and the same moment again
def spin():                                               # the clock behind her runs back to 10:00
    s = both()
    def pose(t): u = ss(B.spin, B.again - 1 / 12, t); hour(s.clock, 10, 60 * 8.5 * (1 - u)); first(s, -1)
    return pose


def first(s, t, **her):
    """Everyone as in frame 1."""
    act(s.her, 'startled', **{**dict(yaw=-12, pitch=3, roll=-5, lean=2, hands=keys(0), brow='trapped', mouth='pressed', gaze=(2, 0), still=True), **her})
    act(s.call.who, 'plead', yaw=-8, pitch=3 + 4 * nod(t, L['ask2'].a + .3), roll=5 + 4 * ss(B.again + .5, B.again + .9, t), lean=3 + 3 * ss(B.again + .4, B.again + .9, t), brow='hurt', mouth=('talk2' if t < B.again else talk('ask2')) or 'flat', gaze=(-2, 0), still=True); s.call.stand(1)


def again():
    s = both(); a = B.again
    def pose(t): first(s, t, hands=keys(now.n if t < a + .4 else 0, .012 * ss(a + .35, a + .5, t)), lid=blink(t, None, first=a + .25, every=99) if t > a + .2 else None)
    return pose


def stop():                                               # the smile starts by habit, and stops halfway
    s = near('morning', pct=20, up=-.13, low=1070, px=462); a = B.stop
    def pose(t):
        s.cam(t, a, a + 1.4, .06); u = ss(a + .5, a + .75, t); v = ss(a + 1.1, a + 1.3, t); w = u - v
        act(s.her, 'startled', yaw=-20 + 2 * w, pitch=3 + 8 * w - 2 * v, roll=mix(-4, 0, u), lean=3 - v, hands=typing(), brow='worried' if t < a + .08 else 'raised' if v < .5 else 'neutral', mouth='pressed' if t < a + .08 else 'forced' if t < a + .42 else 'flat', gaze=(2, 0) if w < .5 and v < .5 else (0, -3) if w > .5 else (1, 0),
            lid='half' if a + .83 <= t < a + .9 or a + 1.0 <= t < a + 1.07 else 'shut' if a + .9 <= t < a + 1.0 else 'soft' if w > .5 else 'open', still=True)
    return pose


def answer():
    s = near('morning'); a = B.answer
    def pose(t): s.cam(t, a, a + 1.5); act(s.her, 'firm', yaw=-20, pitch=1 + 3 * sin((t - a) * 3), roll=-2, lean=2, hands=typing(), mouth=talk('middle') or 'calm', brow='neutral', gaze=(1, 0), still=True)
    return pose


def answer2():                                            # nobody has said this to her before
    s = call('colleague', small=('lead',)); a = B.answer2
    def pose(t):
        s.cam(t, a, a + 1.2); u = ss(a, a + .3, t); act(s.who, 'startled', yaw=5, pitch=4 - 5 * u, roll=5 * ss(a + .5, a + .9, t), lean=4 - 4 * u, mouth='worried' if t < a + .6 else 'flat', lid=blink(t, None, first=a + .75, every=99) if t > a + .7 else 'wide')
        act(s.small[0], 'neutral', yaw=-6, pitch=2, mouth=talk('send') or 'calm')
    return pose


def answer3():
    s = near('morning', lens=116, up=-.09); a = B.answer3
    def pose(t): s.cam(t, a, a + 1.1, .04); act(s.her, 'smile', yaw=-22, pitch=2 + 5 * nod(t, L['four'].a + .3, .6), roll=3, lean=1, hands=typing(), mouth=talk('four') or 'calm', brow='neutral', lid='open', gaze=(1, 0), still=True)
    return pose


def hush():
    s = call('colleague', small=('lead',)); a, x = B.hush, L['oh'].a
    def pose(t):
        s.cam(t, a, a + 1.8); u = ss(x + .75, x + 1.2, t); act(s.who, 'startled' if u < .5 else 'neutral', yaw=5, pitch=-1 + 8 * u - 5 * ss(x + 1.3, x + 1.6, t), roll=5 * u, lean=1 + 3 * u, mouth=talk('oh') or ('flat' if u < .5 else 'smile'), brow='raised' if u < .5 else 'happy', gaze=(0, 0) if t < x + .4 or u > .5 else (-1, -1))
        act(s.small[0], 'smile', yaw=-6, pitch=2, brow='neutral', mouth='calm', lid='open')
    return pose


def done():                                               # no calls on it: her own work fills up while the day goes by
    s = report('morning'); a, b = B.done, B.four
    def pose(t):
        w = 'morning' if t < a + 1.25 else 'afternoon'
        if w != s.when: s.day(w)
        s.cam(t, a, b); s.rep.done(min(90, 25 + 65 * (t - a) / 2.1)); s.rep.root.matrix_world = M.Translation((0, 0, .05)) @ M.Scale(steps(t, b - .4, (1, 1.03, 1.015, 1)), 4)
    return pose


def four():                                               # frame 1 at four o'clock: the same two faces, on her time
    s = both('afternoon', 4); a, y = B.four, L['yes'].a
    def pose(t):
        u = ss(y - .25, y + .05, t); act(s.her, 'smile', yaw=-12, pitch=3 - 2 * u + 6 * nod(t, y, .45), roll=mix(-2, 3, u), lean=3 - 2 * u, hands=typing(), brow='neutral' if u < .5 else 'happy', lid=blink(t, None, first=a + .9, every=99) if a + .85 < t < a + 1.3 else 'open' if t < L['yes'].b else 'soft', mouth=talk('yes') or ('calm' if u < .5 else 'smile'), gaze=(2, 0), still=True)
        act(s.call.who, 'neutral', yaw=-8, pitch=3 + 5 * nod(t, L['yes'].b - .2, .6), roll=5 * ss(a + .5, a + 1, t), lean=4, brow='raised' if t < a + .9 else 'happy', mouth=talk('good') or ('calm' if t < y + .2 else 'smile'), gaze=(-2, 0), still=True); s.call.stand(steps(t, a, (.8, 1.06, .98, 1)))
    return pose


def end():                                                # the same question. This time she has an answer
    s = near('dusk', lens=90, up=-.118, h=6, m=30, pct=100, low=1080, px=462, size=.68); a = B.end; x = a + .25; s.cam(0, 0, 1)
    def pose(t):
        s.low(mix(2150, 1080, steps(t, x, (.15, .5, .85, 1.04, .99, 1)) if t >= x - .01 else 0)); d = L['done']; full = ss(d.b + .55, d.b + .9, t) - ss(d.b + 1.0, d.b + 1.4, t)
        act(s.her, 'smile', yaw=-20, pitch=2 + 5 * nod(t, d.a, .5) - 3 * full, roll=4 * ss(d.b, d.b + .4, t), lean=3 - 2 * full, hands=typing(), brow='neutral' if t < d.a else 'happy',
            mouth=talk('done') or ('calm' if t < d.a else 'smile'), gaze=(0, -3) if x + .1 < t < d.a - .1 else (0, 0), lid='soft' if x + .1 < t < d.a - .1 or full > .3 else 'open', still=True)
    return pose


def meet(): return meeting(True)
def meet2(): return meeting(False)
def boss(): return asks(True)
def boss2(): return asks(False)


def thumb():                                              # the day is over, the calls crowd her, her own report has not moved
    s = near('dusk', lens=129, up=-.008, side=-.030, pct=20, low=1262, px=540, size=.46)
    act(s.her, 'plead', yaw=-28, pitch=5, roll=-6, hands=typing(), brow='hurt', mouth='sad', gaze=(2, 0))
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.name != 'on the report': o.data.energy *= .22
    sc.world.node_tree.nodes['Background'].inputs[1].default_value = .09; face_light(s.her, 20)
    for px, py, k, turn, face, more in ((142, 1095, .138, -5, 'glee', dict(mouth='grin')), (930, 680, .138, 5, 'plead', dict(mouth='worried', brow='hurt'))):
        c = card(facing(px, py, 2.35, k, turn)); act(c.who, face, yaw=-5 if px > 540 else 5, roll=-3, **more); c.stand(1)
    area('on the calls', spot(540, 1000, 1.5), spot(540, 1000, 2.4), (.6, .6), 5, (1, .93, .85))
    m = bpy.data.materials.new('frosted'); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); g, o = n.new('ShaderNodeBsdfRefraction'), n.new('ShaderNodeOutputMaterial')      # frosted glass behind her: only the window goes soft and darker
    g.inputs['Color'].default_value = (.62, .62, .66, 1); g.inputs['Roughness'].default_value = .22; g.inputs['IOR'].default_value = 1.1; m.node_tree.links.new(g.outputs[0], o.inputs[0])
    q = bpy.data.meshes.new('frosted'); q.from_pydata([spot(x, y, 3.25) for x, y in ((-300, -300), (1380, -300), (1380, 2220), (-300, 2220))], [], [(0, 1, 2, 3)]); q.materials.append(m)
    w = bpy.data.objects.new('frosted', q); sc.collection.objects.link(w); w.visible_shadow = False
    sc.camera.data.shift_y += .034                                # the whole picture lower, so the words fit above her hair on the channel page

SHOTS = [(0, open_), (B.doubt, doubt), (B.team, team), (B.yes, yes), (B.life, life), (B.noon, more), (B.tired, tired), (B.last, last_), (B.update, update), (B.meet, meet), (B.boss, boss), (B.fall, fall), (B.reveal, reveal), (B.verse, verse),
         (B.spin, spin), (B.again, again), (B.stop, stop), (B.answer, answer), (B.answer2, answer2), (B.answer3, answer3), (B.hush, hush), (B.done, done), (B.four, four), (B.meet2, meet2), (B.boss2, boss2), (B.end, end)]
