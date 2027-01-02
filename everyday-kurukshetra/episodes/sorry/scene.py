# "Sorry". engine/papercut/play.py runs this and gives it everything it uses. First the places and who is in them, then hands and phones, then one function per shot.
def glow(colour, much):
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*colour, 1); b.inputs[1].default_value = much


def person(name, at=(0, 0, 0), turn=0, stands=True, size=1):
    """Someone at a place, turned by degrees. stands = without the sitting legs."""
    a = Actor(name, M.Translation(at) @ M.Rotation(R(turn), 4, 'Z') @ M.Scale(size, 4)); a.root = a.arm.matrix_world.copy()
    for o in a.parts:
        if stands and o.parent_bone[:4] in ('thig', 'shin'): o.hide_render = True
    return a


PHONE = V((0, -.315, .470))
def phone_at(who, at=PHONE, tilt=24): return who.root @ M.Translation(at) @ M.Rotation(R(tilt), 4, 'X') @ M.Rotation(R(180), 4, 'Z')


def kitchen():
    """Ask 2, a bright morning."""
    s = SimpleNamespace(room=Thing('room_kitchen', M.Translation((-.02, .30, .20)) @ M.Scale(.66, 4)), her=person('char_lead_peach', (-.02, 0, 0), 14)); s.phone = Thing('prop_phone_chat', phone_at(s.her), who='riya', chat='message')
    area('window', (-1.6, -1.5, 1.8), (0, 0, .6), (1.2, 1.3), 66, (1, .93, .80)); area('front', (.6, -2.6, 1.1), (0, 0, .6), (1.4, 1.4), 24, (1, .97, .92)); area('rim', (1.0, .8, 1.6), (0, 0, .7), (.5, .8), 16, (.86, .92, 1)); glow((.84, .90, 1), .40); return s


# each day: their clothes, then where each sits and how far they turn
DAYS = {10: ('char_dadi', 'char_brother', (.10, 2.12, 0), 6, (.53, 2.06, 0), -16),
        30: ('char_dadi_yellow', 'char_brother_blue', (.39, 2.12, 0), -8, (.09, 2.02, 0), 24),
        90: ('char_dadi_pink', 'char_brother_green', (.02, 2.12, 0), 16, (.62, 2.06, 0), -24)}
def reading(s, day, up=False):
    """Dadi and Chintu on the divan with the Ramayana. up = she holds it up to read, so its cover faces us."""
    dadi, boy, at, turn, at2, turn2 = DAYS[day]; s.day, s.dadi, s.chintu = day, person(dadi, at, turn, stands=False), person(boy, at2, turn2, stands=False, size=.74)
    s.book = Thing('prop_book', s.dadi.root @ M.Translation((.02, -.335, .225)) @ M.Rotation(R(28), 4, 'X') if day < 90 else M.Translation((.34, 1.84, .10)) @ M.Rotation(R(20), 4, 'X')); s.up = up
    if up: s.book.root.matrix_world = s.dadi.root @ M.Translation((.02, -.36, .375)) @ M.Rotation(R(-76), 4, 'X')
    return s


def leaf(s, u):
    """The loose page: 0 = on her right, 1 = turned over to her left."""
    for o in s.book.parts:
        if 'page' in o: o.matrix_basis = M.Translation((0, 0, .028)) @ M.Rotation(R(mix(-172, -8, u)), 4, 'Y')


def live(s, page=None, boy=None, dadi=None, finger=True):
    """Their small movements: breath, eyes along a line, blinks, his feet. Slower and smaller than Meera's, and never in step with each other.
    page = poses since a page began to turn. boy, dadi = (pose, face) to act something instead."""
    n = now.n; k, j = n // 3 * 3, (n + 1) // 3 * 3; br = .5 * sin(2 * pi * k / 41); scan = -3 + 6 * (k % 34) / 30 if k % 34 < 30 else 0; nod = 2 * (k % 61 < 5)
    lid = lambda x, open: ('half', 'shut', 'half')[x] if x < 3 else open; bre = .6 * sin(2 * pi * j / 31); look = 3 * (j % 53 < 18); u = 0 if page is None else ss(1, 10, page); leaf(s, u)
    hold = lambda e, x=0, z=0: ((.02 + e * .150 + x, -.275, .236 + z), (-e * .50, -.80, -.16), (e * .25, -.15, 1), (e * .8, .3, -1), 'rest'); turning = page is not None and 0 <= page < 18; back = 0 if not turning else ss(0, 9, page) * (1 - ss(10, 18, page))
    right = hold(-1, .20 * back, .07 * sin(pi * min(1, back)))
    if s.day == 30 and finger and not turning: right = ((-.080 + .095 * (k % 36) / 36, -.235, .300), (.10, -.86, -.42), (0, -.4, 1), (-.8, .3, -1), 'tap')        # follows the line
    if s.up: finger = False; hold = lambda e, x=0, z=0: ((.02 + e * .140, -.375, .268), (-e * .80, .10, .60), (e * .2, -1, .1), (e * .9, .2, -1), 'rest'); right = hold(-1)
    if s.day == 90: P, F = dict(lean=5 + br, yaw=26 + scan / 2, pitch=17 + nod, roll=7), dict(name='glee', gaze=(1, -3), lid=lid(n % 37, 'soft'))
    else: P, F = dict(lean=(7 if s.day == 10 else 5) + br, yaw=(12 if s.day == 10 else -4) + scan, pitch=23 + nod, roll=-3 if s.day == 10 else 3, R_=right, L_=hold(1)), dict(name='smile' if s.day == 10 else 'neutral', gaze=(0, -3), lid=lid(n % 37, 'soft'), mouth=None if s.day == 10 else 'calm')
    if dadi: P.update(dadi[0]); F.update(dadi[1])
    s.dadi.pose(**P); s.dadi.face(**F)
    if s.day == 10: P, F = dict(lean=12 + bre, tip=-15, yaw=-20 + look, pitch=20, roll=-5), dict(name='smile', gaze=(-1, -3), lid=lid((n + 11) % 29, 'wide'))
    elif s.day == 30: P, F = dict(lean=6 + bre, tip=5, yaw=22 - look, pitch=19, roll=6, L_=((.16, -.34, .30 + .006 * (n // 4 % 2)), (.5, -.8, -.1), (0, -.3, 1), (.8, .3, -1), 'rest')), dict(name='smile', gaze=(1, -3), lid=lid((n + 11) % 29, 'wide'), mouth='calm')
    else: P, F = dict(lean=9 + bre, tip=-4, yaw=-16 + look, pitch=6, roll=-8), dict(name='glee', gaze=(-2, -1), lid=lid((n + 11) % 29, 'open'))
    if s.up: P['L_'] = ((.10, -.27, .20), (-.3, -.9, -.1), (0, -.2, 1), (.8, .3, -1), 'rest')
    if boy: P.update(boy[0]); F.update(boy[1])
    s.chintu.pose(**P); s.chintu.face(**F)
    if s.day == 30:                                       # his feet swing, and rest now and then
        for leg, off, size in (('shinR', 0, 6), ('shinL', 7, 4)): x = n + off; s.chintu.arm.pose.bones[leg].matrix_basis = M.Rotation(R(0 if x % 78 > 66 else size * sin(2 * pi * x / 22)), 4, 'X')


def sitting(top, day, night=0, up=False):
    """Asks 3 and 4, and everything up to shot 16: one room, one open doorway."""
    s = SimpleNamespace(room=Thing('room_sitting'), her=person(top, (-.17, 0, 0), 12)); s.phone = Thing('prop_phone_chat', phone_at(s.her), who='riya', chat='message'); reading(s, day, up)
    for o in s.room.parts:                                # the picture turns with the hour, like a window
        if o.name.startswith(('picture', 'hill')) and day < 90: o.material_slots[0].material = bpy.data.materials['sky_night' if night and o.name[0] == 'p' else 'faint' if night else 'sky_afternoon' if o.name[0] == 'p' else 'olive']
    if night: area('lamp', (-1.0, -1.9, 1.1), (-.17, 0, .7), (.5, .5), 19, (1, .76, .52)); area('front', (.6, -2.6, 1.0), (-.1, 0, .6), (1.2, 1.2), 7, (.52, .64, 1)); area('phone glow', s.her.root @ (PHONE + V((0, .02, .05))), s.her.root @ V((0, -.05, .76)), (.10, .16), .55, (.70, .84, 1)); glow((.20, .28, .80), .17)
    else: area('lamp', (-1.4, -2.0, 1.7), (0, 0, .6), (1, 1), 62, (1, .84, .64)); area('front', (.6, -2.6, 1.0), (0, 0, .6), (1.4, 1.4), 26, (1, .92, .84)); glow((.86, .76, .78), .40)
    area('rim', (.55, .7, 1.5), (-.17, 0, .7), (.4, .6), 9, (1, .86, .66)); area('their lamp', (-.35, 1.35, 1.9), (.3, 2.1, .5), (.5, .5), 26 if night else 20, (1, .82, .56)); return s


def shop():
    s = SimpleNamespace(room=Thing('room_shop'), her=person('char_riya', (.03, 0, 0), -14), mirror=Thing('prop_mirror', M.Translation((-.285, .10, .36)) @ M.Rotation(R(48), 4, 'Z') @ M.Scale(.85, 4)))
    area('key', (-1.5, -2.0, 1.9), (0, 0, .65), (1, 1), 76, (1, .93, .84)); area('front', (.6, -2.6, 1.1), (0, 0, .6), (1.4, 1.4), 30, (1, .96, .92)); area('rim', (1.0, .8, 1.6), (0, 0, .7), (.5, .8), 18, (1, .92, .86)); glow((.95, .88, .88), .50); return s


def auto():
    s = SimpleNamespace(room=Thing('room_auto'), her=person('char_riya', (-.06, -.04, 0), 10, stands=False)); s.phone = Thing('prop_phone_chat', phone_at(s.her, (.06, -.33, .36), 26), who='riya', chat='message')
    area('sun', (-1.7, -1.8, 1.5), (0, 0, .6), (1, 1), 78, (1, .86, .64)); area('front', (.6, -2.6, 1.0), (0, 0, .6), (1.4, 1.4), 28, (1, .94, .86)); area('street', (0, 1.4, 2.2), (0, 2.6, .8), (2, 1), 60, (1, .9, .72)); glow((.95, .86, .74), .50); return s


def dinner():
    s = SimpleNamespace(room=Thing('room_dinner'), her=person('char_riya', (0, 0, 0), 6, stands=False), a=person('char_farah', (-.37, .36, .03), 30, stands=False), b=person('char_student_c', (.37, .36, .03), -30, stands=False), table=Thing('prop_table', M.Translation((0, -.50, .24)))); s.phone = Thing('prop_phone_chat', M.Translation((.02, -.47, .248)) @ M.Rotation(R(-90), 4, 'X') @ M.Rotation(R(180), 4, 'Y'), who='riya', chat='message')
    area('lamp', (-1.2, -2.0, 1.9), (0, 0, .6), (.9, .9), 62, (1, .82, .58)); area('front', (.6, -2.6, 1.1), (0, 0, .6), (1.4, 1.4), 24, (1, .88, .74)); area('rim', (.9, .9, 1.7), (0, 0, .7), (.5, .7), 16, (1, .80, .56)); glow((.84, .70, .62), .36); return s


def bedroom():
    """Shot 1, evening: the approved frame 1."""
    at = M.Translation((.245, .55, .28)) @ M.Scale(.62, 4); s = SimpleNamespace(room=Thing('room_bedroom', at), her=person('char_lead_red', turn=16)); paper = bpy.data.materials
    for o in s.room.parts:
        if o.name.startswith('sky'): o.material_slots[0].material = paper['sky_night']
    was = set(bpy.data.objects); wall = (V((0, 1.475, 0)), *things.FACE[1:])
    for x, w, h in ((-.95, .17, .42), (-.77, .14, .60), (-.62, .12, .34), (-.49, .14, .52)):      # lit buildings outside
        cutout('building', things.rect(x, .35, x + w, .35 + h), wall, .003, 'blue', .003)
        for i in range(2):
            for j in range(3): cutout('lit window', things.rect(x + .03 + i * .055, .42 + j * .10, x + .055 + i * .055, .46 + j * .10), wall, .008, 'sky_afternoon', .002)
    for o in set(bpy.data.objects) - was: o.matrix_world = at @ o.matrix_world
    s.phone = Thing('prop_phone_chat', phone_at(s.her))
    area('dusk window', (-1.7, -1.3, 1.7), (0, 0, .6), (1.1, 1.3), 52, (1, .72, .56)); area('lamp', (.8, -2.3, 1.2), (0, 0, .68), (1.2, 1.2), 34, (1, .86, .70)); area('rim', (1.0, 1.0, 1.6), (0, 0, .7), (.5, .8), 20, (.72, .78, 1))
    area('phone glow', s.her.root @ (PHONE + V((0, .02, .05))), s.her.root @ V((0, -.05, .76)), (.10, .16), .55, (.74, .86, 1)); glow((.62, .58, .90), .42); return s

# ---------- hands, phones and messages
class Grip:
    """Hands round a phone: fingers wrapped behind it, thumbs over the sides and on the glass. In the phone's own space: glass to -Y, her right hand on +X. who = None: only the hands and bare arms, for the close-ups of the screen."""
    def __init__(s, who, phone, skin='skin_lead', hands='RL'):
        s.who, s.phone, s.hands, s.parts, s.thumbs = who, phone, hands, {'R': [], 'L': []}, {}
        for h, x in (('R', 1), ('L', -1)):
            if h not in hands: continue
            p = lambda a, b, c: V((x * a, b, c)); made = s.parts[h]
            made.append(things.hull('palm', [p(.046, -.010, -.070), p(.046, .014, -.072), p(.043, .016, -.012), p(.047, -.012, -.016), p(.064, -.008, -.018), p(.064, .012, -.020), p(.074, -.010, -.072), p(.074, .010, -.074), p(.062, -.010, -.104), p(.084, -.008, -.100), p(.064, .010, -.104), p(.084, .010, -.100)], skin))
            for i in range(4):
                z = -.064 + i * .0165 + .004 * x; l = (.016, .010, .008, .012)[i]
                made.append(things.strip('finger', [p(.060, .010, z - .004), p(.042, .021, z), p(l, .0135, z + .005)], [p(.5, 1, 0), p(.15, 1, 0), p(0, 1, 0)], [.0170, .0160, .0095], skin, .30, .004))
            if not who: made.append(things.hull('arm', [p(a + b * .22, c, -.095 - b * .30) for a, c in ((.060, -.012), (.086, -.010), (.062, .012), (.086, .012)) for b in (0, 1)], skin))
            s.thumbs[h] = things.strip('thumb', [p(.062, -.008, -.046), p(.049, -.022, -.017), p(.026, -.0125, .006)], [p(.7, -1, 0), p(.5, -1, .5), p(0, -1, .5)], [.024, .020, .011], skin, .30, .005), p(.062, -.008, -.046), x

    def put(s, m, tap=(1, 1), reach=(0, 0), slide=(0, 0)):
        """Phone and hands at m. tap: 1 = thumb on the glass, 0 = lifted. reach: thumb turned, in degrees, + = away from the screen. slide: her right hand, moved along the glass."""
        s.phone.root.matrix_world = m
        for i, h in enumerate('RL'):
            if h not in s.hands: continue
            a = m @ M.Translation((slide[0], 0, slide[1])) if h == 'R' else m; o, foot, x = s.thumbs[h]
            for q in s.parts[h]: q.matrix_world = a
            o.matrix_world = a @ M.Translation(foot) @ M.Rotation(R(-16 * (1 - tap[i])), 4, 'X') @ M.Rotation(R(x * reach[i]), 4, 'Y') @ M.Translation(-foot)

    def hold(s, at, tilt=24, turn=16, tap=(1, 1), reach=(0, 0), elbow=.35):
        """The same in front of her. Returns her arms for pose()."""
        b = M.Translation(at) @ M.Rotation(R(turn), 4, 'Z') @ M.Rotation(R(tilt), 4, 'X') @ M.Rotation(R(180), 4, 'Z'); s.put(s.who.root @ b, tap, reach)
        return {h + '_': (b @ V((x * .074, 0, -.100)), b.to_3x3() @ V((-x * .2, 0, 1)), (0, -1, 0), (-x * elbow, .1, -1), None) for h, (_, _, x) in s.thumbs.items()}


# one letter a pose: which thumb is down
BEAT = dict(type='R.LR..L.RL.R...L.', fast='RLR.LRLR.RL.LRLRL', hard='RLR.LR..RLRL.R..', one='R..R.R....', left='L..L.L....')
def work(g, mode, at=PHONE, tilt=24, turn=16, **k):
    """Her hands doing something with the phone: one of BEAT, or hover, press, delete, rest."""
    n = now.n; up = .35; reach = ((0, 7, -6, 3)[n % 4], (4, -6, 0, 7)[n % 4]); hit = 0
    if mode in BEAT: c = BEAT[mode][n % len(BEAT[mode])]; tap, hit = (1 if c == 'R' else up, 1 if c == 'L' else up), c != '.'
    else: tap, reach = dict(hover=(0, 0), press=(1, 0), delete=(1 - .12 * (n % 3 == 0), 0), rest=(.9, .9))[mode], (0, 0)
    return g.hold(V(at) + V((0, .0012, -.0012)) * hit, tilt - 1.4 * hit, turn, tap, reach, **k)


def drop(t, at): return (t - at) * 12                     # poses since something began
def land(o, p, home, out=.070):
    """A message that drops onto the screen: in the air, there in 3 poses, then still. home = its place."""
    i = min(4, max(0, int(p + .01))); y, sx, sz, roll = ((-out, 1.2, 1.2, -9), (-.4 * out, 1.08, 1.08, -4), (-.001, 1.07, .92, 2), (-.005, .98, 1.03, 0), (-.002, 1, 1, 0))[i]
    o.root.matrix_world = home @ M.Translation((0, y, 0)) @ M.Rotation(R(roll), 4, 'Y') @ M.Diagonal((sx, 1, sz, 1))
    for q in o.parts: q.hide_render = p < -.01 or q.hide_viewport


def screen(who, chat, warm=0, prop='prop_phone_chat'):
    """A close-up of her phone as she sees it, held in her left hand. The same picture every time."""
    at = M.Translation((0, 0, .5)); s = SimpleNamespace(at=at, phone=Thing(prop, at, **(dict(who=who, chat=chat) if who else {}))); s.g = Grip(None, s.phone)
    things.sheet('floor', [(-1, .5, -.4), (1, .5, -.4), (1, .5, 1.4), (-1, .5, 1.4)], [(0, 1, 2, 3)], 'floor')
    for e in (-1, 1): things.hull('knee', [(e * .075 + a, .36 + b, .5 + c) for a in (-.076, .076) for b, c in ((.06, -.3), (.06, .02), (0, -.3), (0, -.02))], 'jeans')
    area('key', (-.5, -.9, 1.15), at.translation, (.5, .5), 9 if warm else 7, (1, .90, .76) if warm else (1, .84, .68)); area('fill', (.5, -1, .5), at.translation, (.6, .6), 3, (.86, .9, 1)); glow((.9, .84, .78) if warm else (.5, .52, .8), .45 if warm else .3)
    camera((0, -1.6, .512), (0, 0, .506), lens=36 * 1.6 / .215, fstop=5, focus=(0, -.004, .5)); return s


def lit(parts):
    """Our paper words glow a little, or the night light turns them grey."""
    m = bpy.data.materials.new('lit cream'); m.use_nodes = True; n = m.node_tree.nodes; n.clear(); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (1, .85, .58, 1); e.inputs[1].default_value = 1.25; m.node_tree.links.new(e.outputs[0], n.new('ShaderNodeOutputMaterial').inputs[0])
    for o in parts:
        if o.type == 'MESH' and o.material_slots[0].material.name.startswith('white'): o.material_slots[0].material = m


# ---------- the shots
def frame(x, z, h, f=6, y=0, fx=None, up=.08): camera((x, -4.6, z + up), (x if fx is None else fx, y, z), lens=36 * (4.6 + y) / h, fstop=f, focus=(x, y - .08, z + .05))      # h = metres of the room from top to bottom at depth y
def eyes(t, lid='wide', every=3.1, first=1.3): return blink(t, lid, every, first)
def speak(t, name, rest): return talk(name) or ('calm' if L[name].a < t < L[name].b - .1 else rest)      # no smile flashes up between two words


def ask():
    """1. She types, loses her nerve after "Sorry to ask...", goes on, and winces as she names the amount."""
    s = bedroom(); g = Grip(s.her, s.phone); camera((.050, -4.6, .822), (.035, 0, .727), lens=36 * 4.6 / .69, fstop=5, focus=(0, -.10, .74)); f, o, a, z = B.falter, B.on, B.amount, B.send
    def pose(t):
        off = ss(f, f + .25, t) * (1 - ss(o, o + .25, t)); w = ss(a, a + .25, t) * (1 - ss(a + .55, a + .9, t)); sent = ss(z - .08, z, t); mode = 'press' if sent > .5 else 'hover' if f < t < o or t > z - .25 else 'type'
        arms = work(g, mode, PHONE + V((0, 0, .012 - .010 * off - .006 * sent)))
        s.her.pose(lean=7 - 2.5 * off - 2 * w, yaw=-10 + 12 * off, pitch=13 - 7 * off + 3 * w, roll=5 - 6 * off + 3 * w, tip=2, shrug=.022 + .012 * off + .026 * w, **arms)
        lid = steps(t, a, ('wide', 'shut', 'shut', 'shut', 'wide')) if t >= a else eyes(t, 'wide', 9, 2.9)
        s.her.face('plead', brow='worried' if 0 < off and t < o else 'hurt', lid=lid, gaze=(2, -1) if f + .05 <= t < o + .05 else (0, -3), mouth=now.n and talk('ask', 'know') or 'worried')
    return pose


def shop_shot():
    """2. Riya at the mirror with an earring, one glance and one thumb for Meera, and back to herself."""
    s = shop(); s.phone = Thing('prop_phone_chat', who='meera', chat='incoming'); g = Grip(s.her, s.phone, 'skin_colleague', 'L'); frame(-.07, .67, .92)
    ring = [cutout('earring', [(-.020, -.050), (.020, -.050), (0, 0)], things.FACE, 0, 'teal', .003), cutout('bead', things.disc(0, .004, .008, 8), things.FACE, .002, 'mustard', .003)]
    def pose(t):
        p = drop(t, B.shop); us = ss(1, 4, p) * (1 - ss(25, 29, p)); nod = ss(25, 27, p) * (1 - ss(28, 30, p)); look = 1 - us; hand = V((-.150, -.16, .60)) + V((-.02, -.05, -.05)) * us
        arms = work(g, 'left' if 6 < p < 24 else 'rest', (.105, -.33, .44 + .03 * us), 24, -12)
        s.her.pose(lean=3 + 2 * us, yaw=mix(-26, 17, us), pitch=mix(-1, 6, us) + 2 * nod, roll=mix(-7, 4, us), R_=(hand, (.28, .10, 1), (-.4, -1, .1), (-.8, -.1, -1), 'hold'), **arms)
        for o in ring: o.matrix_world = s.her.root @ M.Translation(hand + V((.035, -.035, .085)))
        s.her.face('glee', gaze=(1, -2) if .6 < us else (-2, 0), lid=eyes(t, 'open', 2.6, 6.6), brow='raised' if us > .5 else 'happy', mouth=speak(t, 'tomorrow', 'smile'))
    return pose


def ask_kitchen():
    """3. Two days later. One hand puts the cup down and joins in; the polite smile drops after "sorry"."""
    s = kitchen(); g = Grip(s.her, s.phone); cup = Thing('prop_cup_tea', steam='none'); frame(-.01, .645, .92, 7)
    def pose(t):
        p = drop(t, B.ask2); join = p >= 11; rise = ss(6, 11, p); z = L['check'].a; sad = ss(z + 2.6, z + 2.9, t); end = L['check'].b; down = ss(0, 5, p); arms = work(g, 'press' if t > end + .08 else 'hover' if t > end - .1 else 'type' if join else 'one', PHONE + V((0, 0, .006)), 24, 10)
        for o in g.parts['L'] + [g.thumbs['L'][0]]: o.hide_render = not join
        if not join: w = V((.175, -.28, .46 - .30 * down)); arms['L_'] = (w.lerp(arms['L_'][0], rise), (-.25, -1, .05), (1, -.25, .1), (.8, .2, -1), 'hold'); cup.root.matrix_world = s.her.root @ M.Translation(w + V((-.066, -.046, -.04)))
        for o in cup.parts: o.hide_render = p >= 6 or o.hide_viewport
        s.her.pose(lean=5 + sad, yaw=-8 + 3 * sad, pitch=10 + 3 * sad, roll=4 - 7 * sad, tip=-1, shrug=.010 + .018 * sad, **arms)
        s.her.face('plead', brow='hurt' if sad > .5 else 'worried', lid=eyes(t, 'wide', 2.7, 9.3), gaze=(0, -3), mouth=speak(t, 'check', 'worried' if sad > .5 else 'forced'))
    return pose


def auto_shot():
    """4. Riya, looking at the street. The eyes drop to the phone and leave again before she has finished."""
    s = auto(); s.phone.swap('who', 'meera'); s.phone.swap('chat', 'incoming'); g = Grip(s.her, s.phone, 'skin_colleague', 'L'); frame(-.02, .66, 1.04)
    at = s.her.root.copy()
    def pose(t):
        p = drop(t, B.auto); out = 13 <= p < 18; look = ss(2, 4, p) * (1 - ss(28, 31, p)) * (.25 if out else 1); bump = (.014, -.006)[int(p) - 12] if 12 <= p < 14 else 0; low = ss(30, 38, p); j = lambda k: .0016 * sin(now.n * k) + .0010 * sin(now.n * 2.7 * k); s.her.root = M.Translation((j(1.9), 0, j(2.3) * 1.3 + bump)) @ at; s.her.arm.matrix_world = s.her.root
        arms = work(g, 'left' if 8 < p < 28 else 'rest', (.070, -.33, .43 - .10 * low), 26, -8)
        s.her.pose(lean=-2 + j(1.1) * 300, yaw=26 - 12 * look, pitch=3 + 6 * look, roll=6 - 4 * look + j(1.4) * 500, **arms)
        s.her.face('neutral', lid=eyes(t, 'soft', 2.4, 13.9), gaze=(0, -3) if .4 < look else (2, 0), brow='raised' if 3 < p < 12 else 'neutral', mouth=talk('week') or 'flat')
    return pose


def ask_sitting():
    """5. Ten days later. She writes, takes some back, writes again, and ends up waiting. Behind her a page turns."""
    s = sitting('char_lead_lavender', 10); g = Grip(s.her, s.phone); frame(0, .655, 1.02, 8); a, z = L['mind'].a, L['mind'].b
    def pose(t):
        live(s, page=drop(t, a + 1.7)); hard = ss(a + 2.6, a + 2.9, t) * (1 - ss(a + 4.4, a + 4.7, t)); wait = ss(z + .1, z + .6, t); undo = a + 1.75 < t < a + 2.4; mode = 'press' if z < t < z + .17 else 'rest' if t > z else 'delete' if undo else 'hover' if hard > .5 and t < a + 3.3 else 'type'
        arms = work(g, mode, PHONE + V((0, .03 * wait, .012 * wait - .006 * hard)), 24, 12)
        s.her.pose(lean=5 - 2 * hard + 3 * wait, yaw=-8 + 13 * hard, pitch=12 - 6 * hard, roll=5 - 9 * hard, tip=2 - 3 * hard, shrug=.014 + .024 * hard, **arms)
        s.her.face('plead', brow='hurt' if hard > .4 or wait > .5 else 'worried', lid=eyes(t, 'wide', 3.3, 17.2), gaze=(2, -1) if .5 < hard and t < a + 3.6 else (0, -3), mouth=talk('mind') or 'worried')
    return pose


def thumbs_up(start, who, mine):
    """6 and 21. The thumbs-up lands on her screen. The same picture both times; only the name, the colour behind it and her own thumb differ."""
    def build():
        s = screen(who, 'incoming' if mine else 'message', mine); up = Thing('prop_peace' if mine else 'prop_thumb'); mine or up.swap('from', 'them'); home = s.at @ M.Translation((0, -.0025, -.034)) @ M.Scale(.80, 4)
        def pose(t):
            p = drop(t, start); tip = ss(0, 2, p) * (1 - ss(4, 8, p)) if mine else 0; kick = .002 * (p >= 5) * (1 - ss(5, 7, p))
            s.g.put(s.at @ M.Translation((0, kick, 0)), (1 if 2 <= p < 4 else .3, 1), (-62, 4), (mix(.11, .028, tip), mix(-.10, -.015, tip))); land(up, p - 3, home)
        return pose
    return build


def ask_night():
    """7. A month later. Angry, fast; then the thumbs stop above the glass, she takes it all back and writes politely."""
    s = sitting('char_lead_mint', 30, 1); g = Grip(s.her, s.phone); f, u, a, z = B.freeze, B.undo, L['month'].a, B.sent4
    def pose(t):
        live(s); near_ = f <= t < u; frame(-.10 if near_ else .02, .735 if near_ else .675, .72 if near_ else .98, 8); stop = ss(f, f + .25, t); soft = ss(u, u + .5, t); mode = 'press' if t > z else 'hover' if t > z - .2 or f < t < u else 'fast' if t <= f else 'delete' if t < a else 'type'
        arms = work(g, mode, PHONE + V((0, 0, -.008 * stop * (1 - soft))), 24, 12)
        s.her.pose(lean=9 - 5 * stop, yaw=-7 + 3 * stop, pitch=12 - 3 * stop + 2 * soft, roll=-3 + 8 * soft, tip=2 * soft, shrug=.020 * stop, **arms)
        mouth = ('pressed' if t < f else 'worried' if t < a else talk('month') or 'worried')      # the thought is heard with her mouth shut
        s.her.face('plead' if stop > .5 else 'firm', brow='vexed' if stop < .5 else 'hurt' if soft > .5 else 'worried', lid=eyes(t, 'wide' if stop > .5 else 'open', 3.7, 24.3), gaze=(2, -1) if f + .5 < t < u - .3 else (0, -3), mouth=mouth)
    return pose


def dinner_shot():
    """8a. The message lights up on the table. Her friends see it, then she does; she covers it, picks it up and turns away."""
    s = dinner(); s.phone.swap('who', 'meera'); g = Grip(s.her, s.phone, 'skin_colleague', 'R'); flat = s.phone.root.matrix_world.copy(); lamp = area('phone light', flat.translation + V((0, 0, .05)), flat.translation + V((0, .5, .5)), (.08, .14), 0, (.70, .84, 1))
    camera((0, -4.0, 2.6), (0, -.08, .50), lens=36 * 4.5 / 1.24, fstop=9, focus=(0, -.15, .7))
    def pose(t):
        p = drop(t, B.dinner); on = p >= 2; s.phone.swap('chat', 'incoming' if on else 'none'); lamp.data.energy = .9 * on * (1 - ss(8, 10, p)); take = p >= 11; i = min(3, max(0, int(p - 10.99))); cover = ss(6, 9, p); turn = ss(11, 15, p)
        buzz = (-1.5, 1.5)[now.n % 2] * (2 <= p < 6); arms = {}
        for o in g.parts['R'] + [g.thumbs['R'][0]]: o.hide_render = not take
        if take: arms = work(g, 'rest', ((.02, -.46, .325), (.01, -.42, .365), (-.01, -.36, .42), (-.02, -.32, .44))[i], (68, 50, 32, 24)[i], 10)
        else: s.phone.root.matrix_world = flat @ M.Rotation(R(buzz), 4, 'Y'); arms = dict(R_=(V((-.17, -.36, .30)).lerp(V((-.015, -.42, .300)), cover), (.1, -1, -.15), (0, 0, 1), (-.8, .3, -1), 'rest'))
        s.her.pose(lean=5 + 9 * cover - 14 * turn, yaw=mix(12 if p < 9 else -10, -34, turn), pitch=mix(6 if p < 8 else 12, 7, turn), roll=-5 * (1 - turn), shrug=.03 * cover, twist=-16 * turn, **arms)
        s.her.face('smile' if p < 8 else 'embarrassed', gaze=(1, 0) if p < 7 else (0, -3) if p < 9 else (2, 0) if p < 11 else (-2, -1), lid='wide' if p >= 8 else 'open', mouth='smile' if p < 8 else 'forced')
        for who, e, q in ((s.a, 1, 4), (s.b, -1, 6)):
            d = ss(q, q + 3, p); who.pose(lean=6 + 8 * d, yaw=-4 * e, pitch=4 + 13 * d); who.face('startled' if d > .5 else 'smile', gaze=(e, -3) if p >= q else (e, 0), lid='wide' if d > .5 else 'open', mouth='um' if d > .5 else 'smile')
    return pose


def snap():
    """8b. Turned away from the table, thumbs hammering. Only her."""
    s = dinner(); s.phone.swap('who', 'meera'); s.phone.swap('chat', 'incoming'); g = Grip(s.her, s.phone, 'skin_colleague')
    for o in s.a.parts + s.b.parts + s.table.parts: o.hide_render = True
    s.her.root = s.her.root @ M.Rotation(R(-26), 4, 'Z'); s.her.arm.matrix_world = s.her.root; a = L['why'].a
    def pose(t):
        x = t - a; frame(-.03, .745 if x < 4.1 else .785, .74 if x < 4.1 else .60, 6); hit = max(ss(at - .15, at, x) * (1 - ss(at + .35, at + .6, x)) for at in (.55, 2.5, 5.0, 7.2)); rest = any(b <= x < b + .2 for b in (2.05, 3.95, 6.0)); side = 2.8 < x < 3.4; jab = ss(4.85, 5.0, x) * (1 - ss(5.2, 5.5, x))
        arms = work(g, 'hover' if rest or x > 7.75 else 'hard', PHONE + V((0, .01 - .045 * jab, .012 - .008 * hit + .02 * jab)), 24, 8)
        s.her.pose(lean=9 + 3 * hit, yaw=6 + (15 if side else 0) - 4 * hit, pitch=9 - 3 * hit, roll=(3, -3, 2, -2)[sum(x >= b for b in (2.1, 4.1, 6.1))] , shrug=.012 + .014 * hit, **arms)
        s.her.face('angry', brow='vexed' if rest else 'angry', lid='shut' if rest and now.n % 3 == 1 else 'glare' if hit > .5 else 'open', gaze=(2, 0) if side else (0, -3), mouth=talk('why') or 'pressed')
    return pose


def quiet():
    """9. The closest shot so far. Two slow blinks and one swallow."""
    s = sitting('char_lead_mint', 30, 1); g = Grip(s.her, s.phone); frame(-.165, .765, .50, 5)
    def pose(t):
        p = drop(t, B.frozen); live(s, page=p - 8); arms = work(g, 'hover', turn=12); gulp = ss(13, 14, p) * (1 - ss(15, 17, p))
        s.her.pose(lean=5 + .5 * sin(2 * pi * p / 20), yaw=-4, pitch=9 + 1.2 * gulp, roll=3, shrug=.016 + .004 * sin(2 * pi * p / 20), **arms)
        lid = 'shut' if 6 <= p < 8 or 17 <= p < 19 else 'wide'; s.her.face('plead', brow='hurt', lid=lid, gaze=(0, -3), mouth='pressed' if gulp > .3 else 'sad')
    return pose


STAND = (88, 60, 18, -7, 3, 0); FOOT = V((-.165, -.43, .476))
def sorry_scene():
    """10 and 14 share this: her face, and "Sorry..." in front of her, standing on her thumbs."""
    s = sitting('char_lead_mint', 30, 1); s.g = Grip(s.her, s.phone); s.word = Thing('prop_sorry', M.Translation(FOOT) @ M.Scale(1.10, 4)); lit(s.word.parts); frame(-.165, .575, .80, 6); return s
def letter(s, i, angle, seen, sink=0):
    for o in s.word.parts:
        if o.get('letter') == i: o.matrix_basis = M.Translation((0, 0, -sink)) @ M.Rotation(R(angle), 4, 'X'); o.hide_render = not seen


def habit():
    """10. Her eyes don't move. Her thumbs begin on their own, and a letter stands up at each tap."""
    s = sorry_scene(); start = (0, 2, 4, 6, 8, 11, 12, 13)
    def pose(t):
        p = drop(t, B.sorry); live(s); k = [i for i, a in enumerate(start) if a - 1 == int(p + .01)]; arms = s.g.hold(PHONE, turn=12, tap=(1, 0) if k and k[0] % 2 == 0 else (0, 1) if k else (.2, .2))
        for i, a in enumerate(start): letter(s, i, STAND[min(5, max(0, int(p - a + .01)))], p >= a)
        s.her.pose(lean=5, yaw=-4, pitch=9, roll=3, shrug=.016, **arms); s.her.face('plead', brow='hurt', lid='shut' if int(p) == 15 else 'wide', gaze=(0, -3), mouth='sad')
    return pose


def read_shot():
    """11. Past Meera's shoulder, dark and soft: Dadi tells it from the Ramayana, and Chintu leans in. Closer on them for the promise."""
    s = sitting('char_lead_mint', 30, 1, up=True); g = Grip(s.her, s.phone); s.her.root = M.Translation((-.055, -.25, -.045)) @ M.Rotation(R(26), 4, 'Z'); s.her.arm.matrix_world = s.her.root; s.chintu.root = M.Translation((-.08, 0, 0)) @ s.chintu.root; s.chintu.arm.matrix_world = s.chintu.root
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.name in ('lamp', 'front', 'rim'): o.data.energy *= .60
        if o.type == 'LIGHT' and o.name == 'their lamp': o.data.energy *= 1.7
    def pose(t):
        x = t - L['story'].a; close = t >= B.tell - .01; frame(*((.27, .778, .90) if close else (.29, .760, 1.06)), 3.2, 2.05); up = ss(3.7, 4.0, x); sad = ss(6.1, 6.4, x)
        for o in s.her.parts + s.phone.parts + [q for h in g.parts.values() for q in h] + [q[0] for q in g.thumbs.values()]: o.hide_render = close or o.hide_viewport
        live(s, dadi=(dict(lean=5, yaw=-4 - 24 * up, pitch=18 - 6 * up + 3 * sad, roll=3 - 7 * up - 4 * sad), dict(name='smile', gaze=(0, -3) if up < .5 else (-2, -2), brow='worried' if sad > .5 else 'raised' if 1.0 < x < 3.2 else 'happy', mouth=talk('story') or 'calm')), boy=(dict(tip=12, yaw=22 + 8 * up, pitch=12 - 14 * up, roll=-3 * up), dict(gaze=(1, -2) if up < .5 else (2, 1), mouth='um' if sad > .5 else 'calm')))
        s.her.pose(lean=5, yaw=-4, pitch=9, roll=3, shrug=.016, **work(g, 'hover', turn=12)); s.her.face('neutral', gaze=(0, -3))
    return pose


def near(s):
    for o in s.her.parts + s.phone.parts: o.hide_render = True
    next(o for o in bpy.data.objects if o.name == 'their lamp').data.energy *= 1.7
def boy_shot():
    """12. He thinks about it, looks up, and asks."""
    s = sitting('char_lead_mint', 30, 1, up=True); near(s); frame(.13, .625, .62, 7, 2.0)
    def pose(t):
        p = drop(t, B.boy); up = ss(1, 5, p); tilt = ss(18, 21, p)
        live(s, boy=(dict(lean=5, yaw=mix(22, 36, up), pitch=mix(12, -10, up), roll=mix(6, -5, up) - 5 * tilt), dict(name='smile', brow='raised', gaze=(2, 1) if p > 2 else (2, -2), lid='shut' if int(p) in (2, 24) else 'wide', mouth=talk('asked') or ('calm' if p < 30 else 'smile'))))
    return pose


def dadi_shot():
    """13a. Dadi looks at him and laughs."""
    s = sitting('char_lead_mint', 30, 1, up=True); near(s); frame(.30, .69, .80, 7, 2.08)
    def pose(t):
        p = drop(t, B.dadi); down = ss(0, 3, p); ha = ss(2, 4, p); shake = (0, 1.6)[now.n // 2 % 2] * ha
        live(s, dadi=(dict(lean=7 - 4 * ha, yaw=mix(-4, -28, down), pitch=mix(21, 4, down) + shake, roll=mix(3, -6, down), shrug=.012 * ha), dict(name='glee' if p >= 2 else 'smile', gaze=(-2, -2), lid='soft' if p >= 3 else 'open', brow='happy', mouth='smile' if p < 2 else None)),
             boy=(dict(lean=5, yaw=36, pitch=-10, roll=-9), dict(name='smile', brow='raised', gaze=(2, 1), lid='wide', mouth='calm')))
    return pose


def reach():
    """13b. "Sorry?" Meera's eyes leave the phone. The promise reaches her. Behind her the two of them are still in their story."""
    s = sitting('char_lead_mint', 30, 1, up=True); g = Grip(s.her, s.phone); frame(-.12, .785, .53, 5.5); hit = L['answer'].a + 3.5
    def pose(t):
        p = drop(t, B.reach); live(s, dadi=(dict(yaw=-24, pitch=10), dict(name='smile', gaze=(-2, -2), mouth=talk('answer') or 'smile')), boy=(dict(yaw=34, pitch=-8), dict(gaze=(2, 1)))); off = ss(2, 5, p); got = ss(hit, hit + .3, t)
        s.her.pose(lean=5 - 1.5 * got + .6 * sin(2 * pi * p / 26), yaw=-4 + 7 * off, pitch=9 - 5 * off - 2 * got, roll=3 - 3 * off, shrug=.016 - .008 * got, **work(g, 'hover', turn=12))
        s.her.face('plead', brow='hurt' if p < 3 else 'raised' if got < .5 else 'neutral', lid='shut' if int(p) in (3, 27, 48) else 'wide', gaze=(0, -3) if p < 3 else (2, -1), mouth='sad' if p < 3 else 'um' if p < 14 or 0 < got and p < 50 else 'flat')
    return pose


def fold_down():
    """14a. She looks at the word she was about to send. It folds down from the end; the S goes last."""
    s = sorry_scene(); start = (10, 8, 7, 6, 5, 4, 4, 4); DOWN = (0, -4, 25, 65, 92, 88)
    def pose(t):
        p = drop(t, B.fold); live(s); k = ss(0, 2, p)
        for i, a in enumerate(start): letter(s, i, DOWN[min(5, max(0, int(p - a + .01)))], p < a + 5, .015 * max(0, int(p - a + .01) - 2))
        s.her.pose(lean=5, yaw=3 - 7 * k, pitch=2 + 9 * k, roll=3 * k, shrug=.008, **work(s.g, 'delete' if p > 3 else 'hover', turn=12))
        s.her.face('plead' if p < 8 else 'neutral', brow='neutral', lid='shut' if int(p) == 1 else 'wide', gaze=(2, -1) if p < 1 else (0, -3), mouth='flat')
    return pose


def answer():
    """14b. What she writes instead. Level head, shoulders down: calm, not angry. Then she sends it."""
    s = sitting('char_lead_mint', 30, 1); g = Grip(s.her, s.phone); frame(-.150, .740, .64, 5)
    def pose(t):
        live(s); a, z = L['promise'].a, B.sent5; p = drop(t, z); rest = a + 1.45 < t < a + 1.9; out = ss(2, 7, p); nod = ss(a + 2.2, a + 2.4, t) * (1 - ss(a + 2.7, a + 3.0, t))
        s.her.pose(lean=4, yaw=-6 + 2 * out, pitch=9 - 2 * out + 2 * nod, roll=1, shrug=.004 - .008 * out, **work(g, 'press' if 0 <= p < 2 else 'hover' if rest or p >= -2 else 'type', PHONE + V((0, 0, -.006)), 24, 12))
        s.her.face('neutral', brow='raised' if nod > .5 else 'neutral', lid='shut' if int(p) == 4 else eyes(t, 'open', 2.3, 62.9), gaze=(0, -3), mouth=talk('promise') or 'calm')
    return pose


def card():
    """15a. Riya's contact. The thumb waits over Delete."""
    s = screen(None, None, prop='prop_phone_contact')
    def pose(t): p = drop(t, B.card); come = ss(0, 3, p); s.g.put(s.at, (.15 + .1 * (now.n // 4 % 2), 1), (-58, 14), (mix(.05, .006, come), mix(-.05, .001, come)))
    return pose


def press():
    """15b. She presses. The name peels off the number, and the photo goes with it."""
    s = screen(None, None, prop='prop_phone_contact'); TURN = (0, -8, -14, -13, -14, -24, -38, -54, -70, -86, -100, -112)
    def pose(t):
        p = drop(t, B.press); tap = 1 if 0 <= p < 2.5 else .1; gone = ss(4, 9, p); s.g.put(s.at, (tap, 1), (-58, 14), (mix(.006, .09, gone), mix(.001, -.09, gone))); q = p - 2
        for o in s.phone.parts:
            if 'peel' in o: a = TURN[min(11, max(0, int(q + .01)))]; f = max(0, q - 10) / 4; o.matrix_basis = M.Translation((-.032, -.03 * f, -.13 * f * f)) @ M.Rotation(R(25 * f), 4, 'Y') @ M.Rotation(R(a), 4, 'Z') @ M.Rotation(R(-8 * min(1, max(0, q - 2) / 3)), 4, 'X') @ M.Translation((.032, 0, 0)); o.hide_render = f > 1
            for key, late, side in (('photo', 10, 0), ('delete', 1, 1)):
                if key in o: f = max(0, q - late) / 6; o.matrix_basis = M.Translation((side * .01 * f, -.02 * f, -.19 * f * f)) @ M.Rotation(R(side * 18 * f), 4, 'Y') @ M.Translation((0, .001 if key == 'delete' and tap == 1 else 0, 0)); o.hide_render = f > 1
    return pose


def riya_cafe():
    """Shots 17 and 19: Riya at a cafe table in the same warm light."""
    s = SimpleNamespace(room=Thing('room_cafe'), her=person('char_riya', (0, 0, 0), -14, stands=False), phone=Thing('prop_phone_chat', who='meera', chat='none'), clock=Thing('prop_clock', M.Translation((.27, 1.36, 1.02)) @ M.Scale(.72, 4))); s.g = Grip(s.her, s.phone, 'skin_colleague')
    area('key', (-1.5, -2.0, 1.9), (0, 0, .65), (1, 1), 72, (1, .88, .72)); area('front', (.6, -2.6, 1.1), (0, 0, .6), (1.4, 1.4), 28, (1, .95, .88)); area('rim', (1.0, .8, 1.6), (0, 0, .7), (.5, .8), 16, (1, .90, .78)); glow((.95, .88, .82), .45); return s


def sweet():
    """17. Three months later. The sweetest smile she has."""
    s = riya_cafe(); a = L['hi'].a
    def pose(t):
        x = t - a; frame(.0, (.70 if x < 3.55 else .755), .84 if x < 3.55 else .70, 6); ask = ss(2.4, 2.7, x); urgent = ss(4.8, 5.1, x); nod = ss(7.95, 8.1, x) * (1 - ss(8.2, 8.35, x)); count = 3.5 < x < 4.6
        s.her.pose(lean=5 + 3 * ask, yaw=-6 + 9 * ask - 6 * urgent, pitch=7 - 2 * urgent + 3 * nod, roll=7 - 13 * ask + 15 * urgent, tip=2, shrug=.012 * urgent, **work(s.g, 'type' if x < 8.1 else 'press', PHONE + V((0, .01, .018)), 24, 4))
        s.her.face('smile', brow='worried' if 4.8 < x < 6.2 else 'raised', lid=eyes(t, 'open', 2.9, 70.3), gaze=(1, -1) if count and x > 4.2 else (0, -2), mouth=speak(t, 'hi', 'smile'))
    return pose


def cant():
    """18. As close as in shot 1, but her head is level and her shoulders are down."""
    s = sitting('char_lead_yellow', 90); g = Grip(s.her, s.phone); frame(-.145, .727, .69, 5)
    def pose(t):
        live(s); x = t - L['cant'].a; say = ss(-.1, .1, x); sent = L['cant'].b + .08; s.her.pose(lean=3, yaw=-7, pitch=6 - 2 * say, roll=0, **work(g, 'type' if -.15 < x < .25 else 'press' if sent < t < sent + .2 else 'rest', PHONE + V((0, 0, -.018)), 24, 12))
        s.her.face('neutral', brow='neutral' if x < 0 else 'firm', lid='shut' if int(drop(t, B.cant)) == 3 else 'open', gaze=(0, -2), mouth=talk('cant') or 'calm')
    return pose


def dropped():
    """19. The smile goes in steps: eyes, mouth, then the head. Hurt first, accusing at the end."""
    s = riya_cafe(); a = L['serious'].a
    def pose(t):
        p = drop(t, B.drop); x = t - a; frame(.0, .70 if x < 2.0 else .76, .84 if x < 2.0 else .68, 6); back = ss(1, 5, p); near_ = ss(1.2, 1.6, x); chin = ss(4.6, 4.9, x); arms = work(s.g, 'hover' if p < 16 else 'hard' if x < 5.9 else 'press', PHONE + V((0, .01, .018 - .03 * back * (1 - near_))), 24, 4)
        s.her.pose(lean=8 - 7 * back + 6 * near_, yaw=-3 + 3 * near_, pitch=6 + 3 * near_ - 5 * chin, roll=8 * (1 - back) - 3 * near_ + 4 * chin, shrug=.016 * near_, **arms)
        s.her.face('smile' if p < 2 else 'hurt', brow='happy' if p < 1 else 'raised' if p < 14 else 'angry' if x > 4.6 else 'hurt', lid=eyes(t, 'open' if x > 4.6 else 'wide', 2.6, 81), gaze=(0, -2), mouth=talk('serious') or ('smile' if p < 2 else 'flat' if x < 5.5 else 'pressed'))
    return pose


def promises():
    """20. The same picture as "I can't." A still moment, then two words, and a small smile that stays."""
    s = sitting('char_lead_yellow', 90); g = Grip(s.her, s.phone); frame(-.145, .727, .69, 5)
    def pose(t):
        live(s); x = t - L['are'].a; say = ss(-.15, .1, x); warm = ss(.5, .9, x); sent = L['are'].b + .08
        s.her.pose(lean=3, yaw=-7, pitch=6 - 2 * say, roll=2 * warm, **work(g, 'type' if -.15 < x < .9 else 'press' if sent < t < sent + .2 else 'rest', PHONE + V((0, 0, -.018)), 24, 12))
        s.her.face('smile' if warm > .5 else 'neutral', brow='neutral' if x < 0 else 'happy' if warm > .5 else 'firm', lid='shut' if int(drop(t, B.are)) in (3, 21) else 'open', gaze=(0, -2), mouth=talk('are') or ('smile' if x > 0 else 'calm'))
    return pose


def join():
    """22. Chintu takes the book on his knee and makes room without looking up. She is already sitting down between them, and turns the phone over."""
    s = sitting('char_lead_yellow', 90); near(s); s.seat = person('char_lead_yellow', (.33, 2.14, 0), 4, stands=False); phone = Thing('prop_phone_chat', who='number', chat='incoming'); g = Grip(s.seat, phone, hands='R'); frame(.325, .60, 1.34, 8, 2.05)
    s.dadi.root = M.Translation((-.035, 0, 0)) @ s.dadi.root; s.dadi.arm.matrix_world = s.dadi.root
    def pose(t):
        p = drop(t, B.join); move = ss(0, 6, p); sit = ss(-5, 6, p); ease = ss(5, 8, p) * (1 - ss(8, 11, p)); knee = 34 * (1 - sit); laugh = (now.n // 3 % 2) * 2
        s.chintu.root = M.Translation((mix(.61, .675, move), 2.04, 0)) @ M.Rotation(R(mix(-24, -14, move)), 4, 'Z') @ M.Scale(.74, 4); s.chintu.arm.matrix_world = s.chintu.root; x = mix(.54, .62, move)
        s.book.root.matrix_world = M.Translation((x, 1.80, .13 + .05 * sin(pi * move))) @ M.Rotation(R(22), 4, 'X') @ M.Scale(.86, 4)
        live(s, dadi=(dict(tip=-3 * ease, yaw=22 + 6 * sit, pitch=6 + laugh), dict(gaze=(2, -1))), boy=(dict(tip=5 * sin(pi * move), yaw=-6, pitch=13 + laugh, R_=((mix(-.03, -.17, move), -.34, mix(.30, .25, move)), (.3, -.9, -.1), (0, -.2, 1), (-.8, .3, -1), 'rest'), L_=((.17, -.34, .25), (-.3, -.9, -.1), (0, -.2, 1), (.8, .3, -1), 'rest')), dict(gaze=(0, -3))))
        s.seat.root = M.Translation((.345, 2.14 - .435 * (1 - cos(R(knee))), .435 * sin(R(knee)) - .012 * ease)) @ M.Rotation(R(4), 4, 'Z'); s.seat.arm.matrix_world = s.seat.root
        put = ss(14, 18, p); flip = ss(12, 17, p); away = ss(21, 26, p); held = p < 15; turn = ss(19, 25, p); at = V((-.05, -.32, .36)).lerp(V((-.100, -.33, .140)), put); tilt = mix(24, -90, flip)
        if held: arm = g.hold(at, tilt, 0, (.9, .9), elbow=.15)['R_']
        else: phone.root.matrix_world = s.seat.root @ M.Translation(at) @ M.Rotation(R(tilt), 4, 'X') @ M.Rotation(R(180), 4, 'Z'); arm = ((at + V((-.01, .09, .040))).lerp(V((-.03, -.27, .22)), away), (.05, -1, -.12), (0, -.1, 1), (-.5, .3, -1), 'rest')
        s.seat.pose(lean=12 - 7 * sit, yaw=mix(-10, 24, turn), pitch=mix(14, 8, turn), roll=6 * turn, R_=arm, L_=(V((.05, -.30, .24)).lerp(V((.12, -.32, .20)), ss(5, 10, p)), (-.1, -1, -.1), (0, -.1, 1), (.4, .3, -1), 'rest'))
        s.seat.face('smile', gaze=(0, -2) if p < 20 else (2, -2), lid='shut' if int(p) == 19 else 'open', brow='happy', mouth='calm' if p < 20 else 'smile' if p < 28 else 'grin')
        for o in g.parts['R'] + [g.thumbs['R'][0]]: o.hide_render = not held
        for side in 'RL':                                     # knees bend as she goes down; the feet stay
            for bone, a in (('thigh', knee), ('shin', -knee)): q = s.seat.arm.pose.bones[bone + side]; rest = q.bone.matrix_local.to_3x3().to_4x4(); q.matrix_basis = rest.inverted() @ M.Rotation(R(a), 4, 'X') @ rest
    return pose


liked, liked_back = thumbs_up(B.up1, 'riya', 0), thumbs_up(B.up2, 'number', 1)
def thumb():
    """Meera, afraid to ask for her own money, and Riya's temper right behind her."""
    s = SimpleNamespace(her=person('char_lead_red', (-.088, 0, 0), 12)); s.phone = Thing('prop_phone_chat', phone_at(s.her)); g = Grip(s.her, s.phone); riya = person('char_riya', (.178, .62, .030), -20)
    cutout('dark', things.rect(-4, -4, 4, 5), (V((0, 2.2, 0)), *things.FACE[1:]), 0, 'plum', .004)
    area('key', (-1.4, -2.2, 1.7), (-.09, 0, .7), (1, 1), 92, (1, .90, .80)); area('front', (.5, -2.6, 1.0), (0, 0, .65), (1.3, 1.3), 34, (.9, .88, 1)); area('red', (1.5, -.5, 1.2), (.18, .6, .8), (.5, .7), 42, (1, .45, .32)); area('rim', (-1.0, .9, 1.6), (-.05, 0, .75), (.5, .8), 26, (.7, .8, 1)); glow((.42, .30, .62), .42)
    camera((-.005, -4.6, .885), (-.005, 0, .800), lens=36 * 4.6 / .74, fstop=11, focus=(0, -.02, .74))
    s.her.pose(lean=6, yaw=-8, pitch=9, roll=-3, tip=2, shrug=.045, **work(g, 'hover', PHONE + V((0, 0, .030)))); s.her.face('plead', brow='hurt', lid='wide', gaze=(2, -1), mouth='worried')
    riya.pose(lean=6, yaw=-10, pitch=6, roll=9, shrug=.02); riya.face('angry', brow='angry', lid='glare', gaze=(-2, -1), mouth='shout')


SHOTS = [(0, ask), (B.shop, shop_shot), (B.ask2, ask_kitchen), (B.auto, auto_shot), (B.ask3, ask_sitting), (B.up1, liked), (B.ask4, ask_night), (B.dinner, dinner_shot), (B.snap, snap), (B.frozen, quiet), (B.sorry, habit), (B.read, read_shot),
         (B.boy, boy_shot), (B.dadi, dadi_shot), (B.reach, reach), (B.fold, fold_down), (B.answer, answer), (B.card, card), (B.press, press), (B.sweet, sweet), (B.cant, cant), (B.drop, dropped), (B.are, promises), (B.up2, liked_back), (B.join, join)]
