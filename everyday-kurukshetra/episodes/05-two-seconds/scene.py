# Episode 5: two seconds. A cafe table, a favour, and the silence after her no.
# engine/papercut/play.py runs this and gives it everything it uses.
HER, FRIEND = M.Translation((-.082, -.045, 0)) @ M.Rotation(R(38), 4, 'Z'), M.Translation((.190, .085, 0)) @ M.Rotation(R(-36), 4, 'Z')
TOP = .395                                                # height of the table
# The envelope is the story object: fat and held close at the start, empty after she gives in, fat again after the rewind.
RENT = (-.070, -.40)                                      # where her envelope stands


# ---------- places
PULL = V((-.020, .072, .020))                             # how far she pulls the envelope towards herself
def rent_at(u=0, thin=False):                       # thin: the front stays where her fingers are
    return M.Translation(V((*RENT, TOP)) + PULL * u + V((0, -.003 * thin, 0))) @ M.Rotation(R(6), 4, 'Z') @ M.Rotation(R(-10), 4, 'X') @ M.Scale(.78, 4)


def cafe():
    """The table with both of them at it, her envelope, the tea and the clock behind."""
    light('afternoon'); on = lambda x, y, turn=0: M.Translation((x, y, TOP)) @ M.Rotation(R(turn), 4, 'Z')
    s = SimpleNamespace(room=Thing('room_cafe'), table=Thing('prop_table', on(0, -.56)), clock=Thing('prop_clock', M.Translation((.0, 1.36, 1.105)) @ M.Scale(.72, 4)), rent=Thing('prop_envelope', rent_at(), money='fat'),
                        tea=Thing('prop_cup_tea', on(.115, -.46, -20), steam='0'), her=Actor('char_lead_pink', HER), friend=Actor('char_friend', FRIEND))
    area('front', (.3, -2.6, 1.3), (0, 0, .7), (1.2, 1.2), 14, (1, .93, .86)); return s


def hour(s, minutes, second=0):
    """The clock, in minutes after four."""
    for o in s.clock.parts:
        if 'hand' in o: o.matrix_local = M.Rotation(R(dict(hour=120 + minutes / 2, minute=minutes * 6, second=second * 6)[o['hand']]), 4, 'Y')


def hands(root, right, left, shrug=0):
    """Two hands from places and directions in the room: (wrist, where the fingers point, back of the hand, elbow, shape)."""
    back = root.inverted(); turn = back.to_3x3(); it = lambda h: (back @ V(h[0]), turn @ V(h[1]), turn @ V(h[2]), turn @ V(h[3]), h[4])
    return dict(R_=it(right), L_=it(left), shrug=shrug)


def palms(at):
    """The friend's hands, pressed together at a place in the room."""
    a, side = V((-.12, -.12, 1)), V((.80, -.60, 0)); return hands(FRIEND, *((V(at) + side * e * .017, a, side * e, (.5 + e * -.3, .2, -1), 'rest') for e in (1, -1)))


def clutch(u=0, shape='hold'):
    """Her hands round the envelope. u = 1 when she has pulled it in; shape 'grip' = fingers tight."""
    at, near = V((*RENT, TOP)) + PULL * u, .102 - .002 * (shape == 'grip')
    return hands(HER, *((at + V((e * near, .082 - .010 * (shape == 'grip'), .062)), (e * -.10, -1, -.10), (e, -.15, .25), (e * .7, .5, -1), shape) for e in (-1, 1)), shrug=.016 + .006 * u)


# ---------- shots
def ask():
    """Pose 0 is the approved frame 1. After her no comes the 2-second silence."""
    s = cafe(); hour(s, 0, 0); press = lambda t, a: ss(a, a + .17, t) - ss(a + .17, a + .42, t)          # one soft push of her hands
    looks = [(0, (2, 0)), (1.0, (0, -3)), (1.33, (2, 0)), (L['um'].a, (-2, -1)), (L['no'].a + .3, (2, 0)),               # friend, money, friend, away, friend
             (4.75, (0, -3)), (5.17, (2, 0)), (5.67, (-1, -1))]                                                       # in the silence her eyes dart
    def pose(t):
        n = now.n; hour(s, 0, int(t)); eyes = [g for a, g in looks if a <= t + .01][-1]
        plea = V((-.002, 0, .008)) * (press(t, .30) + press(t, .80))                        # on 'lend' and on 'thousand'
        pull = 17 / 12; tight = t >= pull - .01; u = steps(t, pull, [.25, .65, 1.05, 1]) if tight else 0
        s.rent.root.matrix_world = rent_at(u); asked = t >= L['ask'].b
        camera((0, -2.70, .84), (0, 0, .625), lens=111, fstop=3.2, focus=(0, -.12, .74))
        act(s.friend, 'plead', yaw=-6, pitch=2, roll=4, lean=5, hands=palms(V((.020, -.25, .606)) + plea), brow='hurt' if asked else None, mouth='talk2' if n == 0 else talk('ask') or 'flat',
            lid=blink(t, first=4.33, every=99) if t > 4.3 else None, gaze=(-2, 0), still=True)
        says = 'um' if talk('um') and t < L['um'].b - .12 else {'talk1': 'um', 'talk2': 'uneasy', 'talk3': 'uneasy'}.get(talk('no'), 'pressed')
        act(s.her, 'startled', yaw=-26, pitch=0, roll=-6, lean=-5 - 2 * u, tip=-2, hands=clutch(u, 'grip' if tight else 'hold'), brow='trapped', mouth=says, gaze=eyes, still=True)
    return pose


# ---------- after the locked opening
FRONT = ((0, -2.70, .84), (0, 0, .625), 111)              # the camera of frame 1
CLOSE = ((-.15, -2.02, .82), (-.135, 0, .675), 111)       # her alone
def cam(view, to=None, u=0):
    a, b = view, to or view; camera(V(a[0]).lerp(V(b[0]), u), V(a[1]).lerp(V(b[1]), u), lens=mix(a[2], b[2], u), fstop=3.2, focus=(-.05, -.12, .74))


def blue(b):
    """The room turns blue while the silence presses on her. 0 = afternoon, 1 = blue."""
    for o in bpy.data.objects:
        if o.type == 'LIGHT':
            l = o.data; w = l.get('warm') or (*l.color, l.energy); l['warm'] = list(w)
            l.color = [mix(x, y, .85 * b) for x, y in zip(w, (.28, .51, 1))]; l.energy = w[3] * (1 - .08 * b)
    g = bpy.context.scene.world.node_tree.nodes['Background']; f, much = LIGHT['afternoon'][3:]
    g.inputs[0].default_value = (*(mix(x, y, b) for x, y in zip(f, (.36, .56, 1))), 1); g.inputs[1].default_value = much


def offer(at, up=0):
    """The friend's right hand held open: palm up over the table, or raised with the fingers up (up = 1). The left stays by her chest."""
    a = V((-.55, -.70, .10)).lerp(V((-.10, -.10, 1)), up); b = V((.10, -.10, -1)).lerp(V((.75, .55, 0)), up)
    return hands(FRIEND, (at, a, b, (-.4, .3, -1), 'rest'), ((.17, -.27, .50), (-.8, -.4, .45), (.45, -.9, 0), (.7, .2, -1), 'rest'))


def two(s, t, near=0, small=0, friend=None, her=None):
    """Both of them. near: how far the friend has leaned in, small: how far she has shrunk back (0 to 3)."""
    f = dict(brow='hurt', mouth='flat', gaze=(-2, 0), yaw=-6, pitch=2, roll=4, lean=5 + 4 * near, hands=palms(V((.020, -.25, .606)) + V((-.014, -.018, -.004)) * near)); f.update(friend or {})
    h = dict(brow='trapped', mouth='pressed', gaze=(2, 0), yaw=-26, pitch=0, roll=-6 - 1.5 * small, lean=-7 - 3 * small, tip=-2 - small, hands=clutch(1, 'grip')); h.update(her or {})
    act(s.friend, 'plead', still=True, **f); act(s.her, 'startled', still=True, **h)


SAY = {'talk1': 'um', 'talk2': 'uneasy', 'talk3': 'uneasy'}                       # her mouth when she is not at ease
def says(*lines, rest='pressed'): return SAY.get(talk(*lines), rest)
def at(looks, t): return [g for a, g in looks if a <= t + .01][-1]


def quiet():
    """The first silence: the same frame, closing in on her, turning blue."""
    s = cafe(); hour(s, 0, 3); s.rent.root.matrix_world = rent_at(1); a = B.quiet
    looks = [(0, (2, 0)), (a + .75, (0, -3)), (a + 1.17, (2, 0)), (a + 1.67, (-2, -1)), (a + 2.08, (2, 0)), (a + 2.5, (0, -3)), (a + 2.75, (2, 0))]
    def pose(t):
        hour(s, 0, int(t)); blue(ss(a, a + .6, t)); cam(FRONT, CLOSE, ss(a, a + 2.6, t))
        two(s, t, friend=dict(lid=blink(t, first=a + .42, every=99) if t > a + .4 else None), her=dict(gaze=at(looks, t)))
    return pose


def one():
    """First excuse, seen past her shoulder: the friend spots the money."""
    s = cafe(); hour(s, 1, 0); s.rent.root.matrix_world = rent_at(1); a, c = L['upi'].a, L['cash'].a
    def pose(t):
        blue(0); hour(s, 1, int(t)); cam(((-.90, -2.50, .88), (.0, -.05, .652), 101)); u = ss(c - .25, c + .1, t); near = mix(.6, 1.3, u)
        two(s, t, near, 1, friend=dict(mouth=talk('cash') or ('flat' if t < c else 'smile'), brow='hurt' if t < c - .3 else 'raised', gaze=(-2, 0) if t < c - .55 or t > c + .5 else (-1, -2),
            hands=palms((.085 - .015 * u, -.27 - .02 * u, .515))),
            her=dict(mouth=says('upi'), gaze=at([(0, (0, 0)), (a + .8, (-1, -1)), (a + 1.4, (2, 0))], t)))
    return pose


def excuse2():
    """Second excuse, from the other side: her rent, and she pulls away."""
    s = cafe(); hour(s, 2, 0); c, r = L['friday'].a, L['rent'].a + .55
    def pose(t):
        hour(s, 2, int(t)); pull = 1 + .8 * ss(r, r + .25, t); s.rent.root.matrix_world = rent_at(pull); cam(((.98, -2.42, .82), (-.045, -.05, .582), 103)); u = ss(c - .15, c + .2, t); near = mix(1.3, 2, u)
        two(s, t, near, mix(1.2, 2, u), friend=dict(hands=palms((.050, -.29, .500)), mouth=talk('friday') or ('flat' if t < c else 'smile'), brow='hurt' if t < c - .1 else 'raised', lid=blink(t, first=11.6, every=99) if t > 11.5 else None),
            her=dict(hands=clutch(pull, 'grip'), mouth=says('actually', 'rent', 'sunday'), gaze=at([(0, (-1, -1)), (10.83, (0, -3)), (11.6, (2, 0)), (13.0, (1, 0)), (13.9, (2, 0))], t)))
    return pose


def excuse3():
    """Third excuse, tight and low: the friend fills the frame and holds up five fingers."""
    s = cafe(); hour(s, 4, 0); s.rent.root.matrix_world = rent_at(1); c = L['five'].a
    def pose(t):
        hour(s, 4, int(t)); cam(((.04, -2.10, .66), (-.118, 0, .600), 88)); u = ss(c - .2, c + .1, t)
        two(s, t, mix(2, 3, ss(14.7, 17.9, t)), mix(2, 3, ss(14.7, 17.9, t)), friend=dict(mouth=talk('five') or ('flat' if t < c else 'smile'), brow='hurt' if t < c - .1 else 'raised', hands=palms((.070, -.31, .465))),
            her=dict(mouth=says('salary', 'need', rest='pressed' if t < c + .5 else 'worried'), brow='trapped' if t < 16.4 else 'hurt', gaze=at([(0, (-1, 0)), (15.5, (2, 0)), (16.3, (0, -3)), (16.75, (2, 0)), (18.2, (-1, -1))], t)))
    return pose


def give():
    """She gives in."""
    s = cafe(); hour(s, 5, 0); s.rent.root.matrix_world = rent_at(1)
    def pose(t):
        cam(((-.17, -2.15, .82), (-.165, 0, .655), 104)); two(s, t, 2.4, 3, friend=dict(mouth='flat', hands=palms((.12, -.30, .44))), her=dict(mouth=says('okay', rest='worried'), brow='hurt', pitch=mix(0, 7, ss(19.0, 19.5, t)), lid='soft' if t > 19.6 else None, gaze=(2, 0) if t < 19.4 else (0, -3)))
    return pose


def money():
    """The friend's hand closes on the notes and draws them out. The envelope is left thin."""
    s = cafe(); a = B.money + .33; notes = Thing('prop_notes')
    def pose(t):
        camera((.04, -1.85, .76), (-.012, -.38, .505), lens=116, fstop=4, focus=(-.05, -.40, .47)); taken = t >= a; up, off = ss(a, a + .42, t), ss(a + .30, a + .95, t)
        s.rent.swap('money', 'thin' if taken else 'fat'); s.rent.root.matrix_world = rent_at(0, taken)
        n = V((-.045, -.386, .418)).lerp(V((-.040, -.386, .540)), up).lerp(V((.30, -.35, .57)), off); down = .07 * (1 - ss(B.money, B.money + .17, t))
        notes.root.matrix_world = M.Translation(n) @ M.Rotation(R(-22 * off), 4, 'Y') @ M.Rotation(R(-8), 4, 'X') @ M.Scale(.85, 4)
        for o in notes.parts: o.hide_render = not taken
        two(s, t, 2, 2, friend=dict(gaze=(-1, -2), hands=hands(FRIEND, (tuple(n + V((.088, .012, .100 + down))), (-1, -.15, -.60), (.2, -1, .3), (.2, .4, -1), 'hold'), ((.40, -.16, .44), (-.8, -.4, 0), (.1, -.2, 1), (.7, .2, -1), 'rest'))), her=dict(gaze=(0, -3), hands=clutch(0, 'hold')))
    return pose


def vexed(s, t, u, up=0, lid=None):
    """Her alone with the thin envelope, annoyed with herself. u = how far she has looked down at it, up = how far she has looked up again: she has realised something."""
    s.rent.swap('money', 'thin'); s.rent.root.matrix_world = rent_at(0, True); down = u > .3 and up < .5
    two(s, t, 0, 0, friend=dict(lean=-6, mouth='smile', brow='raised', hands=None), her=dict(lean=mix(-7, 0, u), roll=mix(-6, -3, u), pitch=mix(2, 10, u) - 10 * up, yaw=mix(-26, -32, u) + 8 * up, mouth='pressed' if up < .5 else 'flat',
        brow='trapped' if u < .3 else 'vexed' if up < .5 else 'raised', lid=lid or ('soft' if down else 'open'), gaze=(0, -3) if down else (1, 0) if u < .3 else (0, 1), hands=clutch(0, 'hold')))


def falls():
    s = cafe(); hour(s, 5, 0); a = B.falls
    def pose(t): cam(((-.15, -2.25, .82), (-.14, 0, .640), 111)); vexed(s, t, ss(a + .1, a + .7, t))
    return pose


def verse():
    """The word stands beside her. She looks at what is left, then looks up."""
    s = cafe(); s.clock.root.matrix_world = M.Translation((3, 0, 0)); a, v = B.verse, 24.92; s.friend.arm.matrix_world = M.Translation((3, 0, 0))
    def pose(t):
        blue(.55 * ss(a, a + .5, t)); u = ss(a, B.back, t); cam(((-.20, -2.70, .80), (-.223, 0, .592), 108), ((-.20, -2.60, .80), (-.221, 0, .598), 108), u)
        vexed(s, t, 1, ss(v + .1, v + .4, t), 'half' if v <= t < v + .08 or v + .25 <= t < v + .33 else 'shut' if v + .08 <= t < v + .25 else None)
    return pose


def back():
    """After the rewind (REWIND in script.py plays the earlier shots backwards): the opening moment again, held, the envelope full."""
    s = cafe()
    def pose(t): hour(s, 0, 1); cam(FRONT); two(s, t, her=calm(t, 0, mouth='pressed'))
    return pose


def calm(t, u=1, **more):
    """Upright and settled: her hands rest on the envelope, she does not clutch it."""
    return dict(dict(lean=mix(-5, -3, u), roll=mix(-6, -1, u), yaw=mix(-26, -20, u), tip=mix(-2, -3, u), pitch=mix(0, 1, u), brow='neutral' if u > .5 else 'trapped', lid='open' if u > .5 else 'wide', hands=clutch(0, 'hold'), mouth='flat'), **more)


def again():
    """The same moment, the other answer."""
    s = cafe(); a = B.again
    def pose(t): hour(s, 0, int(t - a) + 1); blue(0); cam(FRONT); two(s, t, her=calm(t, ss(a, a + .35, t), mouth=talk('sorry') or 'flat'))
    return pose


def still():
    """The second silence, framed like the first. She breathes; the blue goes only when she has finished her thought."""
    s = cafe(); a, b, c = B.still, B.breath, L['answered'].b - .05
    def pose(t):
        hour(s, 0, int(t - a) + 3); blue(ss(a, a + .6, t) * (1 - ss(c, c + .5, t))); cam(FRONT, CLOSE, ss(a, a + 2.6, t)); full = ss(b, b + .45, t) - ss(b + .5, b + 1.05, t); let = ss(b + .5, b + 1.0, t)
        h = clutch(0, 'hold'); h['shrug'] = .016 * (1 - let) + .040 * full - .006 * let; press = ss(a + .9, a + 1.1, t) * (1 - ss(b, b + .2, t))
        two(s, t, friend=dict(lid=blink(t, first=a + .42, every=99) if t > a + .4 else None), her=calm(t, 1, hands=h, lean=-3 - 2 * full - 2 * press, brow='trapped' if .5 < press else 'neutral', lid='wide' if press > .5 else 'half' if b + .2 < t < b + .32 or b + .72 < t < b + .85 else 'shut' if b + .3 < t < b + .75 else 'open',
            mouth='pressed' if press > .5 else 'um' if b + .45 < t < b + .85 else 'flat', gaze=at([(0, (2, 0)), (a + 1.0, (0, -3)), (a + 1.42, (2, 0))], t)))
    return pose


def fine():
    """The friend lets it go."""
    s = cafe(); a, c = L['oh'].a, L['problem'].a
    def pose(t):
        hour(s, 0, int(t - a) + 8); cam(((.30, -2.88, .86), (.03, 0, .605), 112)); u = ss(c - .45, c + .1, t); happy = t >= c - .15
        two(s, t, friend=dict(lean=mix(5, -5, u), roll=mix(4, -2, u), mouth=talk('oh', 'problem', 'else') or ('smile' if happy else 'flat'), brow='happy' if happy else 'raised', lid='open' if happy else blink(t, first=35.9, every=99) if t > 35.85 else None, gaze=(-2, 0) if t < L['else'].a + .5 or t > L['else'].b else (0, 1),
            hands=palms((.020, -.25, .606)) if t < c - .2 else offer(V((.05, -.30, .53)).lerp(V((.09, -.28, .56)), u), .35)),
            her=calm(t, 1, brow='raised' if t > c + .2 else 'neutral', lid=blink(t, first=36.9, every=99) if t > 36.8 else 'open'))
    return pose


def end():
    """That's it? The money is still hers."""
    s = cafe(); a = L['that'].b
    def pose(t):
        hour(s, 0, int(t - 39) + 14); cam(((-.13, -2.38, .84), (-.125, 0, .690), 111)); glad = t >= a + .35
        two(s, t, friend=dict(lean=-5, roll=-2, mouth='smile', brow='happy', lid='open', gaze=(0, 0), hands=None), her=calm(t, 1, brow='raised' if not glad else 'happy', lid=(blink(t, first=39.2, every=99) if t > 39.15 else 'open') if not glad else 'open' if t < a + 1.4 else 'soft',
            mouth='flat' if not glad else 'calm' if t < a + 1.2 else 'smile', gaze=(2, 0) if t < a + 1.1 else (0, -3) if t < a + 2.0 else (0, 0), pitch=1 + 3 * ss(a + 1.1, a + 1.3, t) * (1 - ss(a + 2.0, a + 2.2, t))))
    return pose


def thumb():                                              # cornered: the friend pleads, she holds on to her money
    s = cafe(); s.clock.root.matrix_world = M.Translation((3, 0, 0)); cam(((-.06, -2.30, .84), (-.040, 0, .752), 106))
    two(s, 0, 1, 1, friend=dict(mouth='worried', hands=palms(V((.050, -.25, .575)))), her=dict(brow='hurt', mouth='worried', lid='wide', gaze=(2, 0), yaw=-20, pitch=2))


SHOTS = [(0, ask), (B.quiet, quiet), (B.one, one), (B.two, excuse2), (B.three, excuse3), (B.give, give), (B.money, money), (B.falls, falls), (B.verse, verse), (B.back, back), (B.again, again), (B.still, still), (B.fine, fine), (B.end, end)]
