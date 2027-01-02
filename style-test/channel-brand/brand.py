"""The channel's display picture and banner options, in the papercut look.  blender -b --factory-startup -P brand.py -- OUT res samples name ...   (names: see PICTURES at the end)
Uses the lead, the crowd and the paper of ../papercut-motion; nothing there is changed."""
import os, sys, math, random; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{HERE}/../papercut-motion'); OUT, res, samples, *names = sys.argv[sys.argv.index('--') + 1:]; sys.argv = ['t', '--', OUT, res, samples]
import still, bpy, rig; from mathutils import Matrix as M; from still import P, G, V, R, Paper, sheets; SC = G.SC; her = P.her; FONT = f'{HERE}/../../everyday-kurukshetra/assets/fonts/anton.ttf'
for o in bpy.data.objects:
    if o.type == 'LIGHT' or o.name.startswith(('wall', 'floor', 'far')): o.hide_render = True
for x in G.CROWD.values(): x.show(False)
C = dict(white='#ffffff', sage='#6f9a70', mist='#b7cb98', cream='#f3e8cf', pine='#12402c', deep='#0b2c1f', sun='#e8a013', gold='#d99a14', steel='#eef2ea', shade='#9fb5ab', coral='#cf3a28', mustard='#ea9410', teal='#2b7f78', sky='#e9e2bd', hill1='#a9c48d', hill2='#6f9f74', hill3='#3f7c5a', hill4='#1d563c')
for n, c in C.items(): sheets.paper('b_' + n, c, worn=c, wear=.3, fibre=.22)
for o in [o for o in bpy.data.objects if o.name.startswith('far')]: bpy.data.objects.remove(o)      # the film's back rows, never seen here
for c in [c for c in bpy.data.collections if c.name.startswith('far')]: [bpy.data.objects.remove(o) for o in list(c.objects)]; bpy.data.collections.remove(c)
QUICK = 'quick' in names; names = [n for n in names if n != 'quick']
if QUICK: SC.render.engine = 'BLENDER_EEVEE'; SC.eevee.taa_render_samples = int(samples)      # for rough loops only
# the channel's colours: emerald, marigold, her red, ivory. Little white fibre, so they stay deep
for n, c in dict(emerald='#00643a', emerald2='#00502e', marigold='#ee8400', saffron='#dd6200', ivory='#fff3da', crimson='#ae0f18', leaf='#0b8049', silver='#93a3a0', slate='#70847f').items(): sheets.paper('b_' + n, c, worn=c, wear=.12, fibre=.10)
TAG = ''
for n in [n for n in names if n.startswith('view=')]:      # view=look,exposure,tag   tries another way of turning light into colour
    look, ev, TAG = n[5:].split(','); SC.view_settings.exposure = float(ev)
    if look == 'Standard': SC.view_settings.look = 'None'; SC.view_settings.view_transform = 'Standard'
    else: SC.view_settings.look = 'AgX - ' + look.replace('_', ' ')
names = [n for n in names if not n.startswith('view=')]
RICH = 'rich' in names; names = [n for n in names if n != 'rich']
if RICH:      # the channel's look: true colours instead of the film's softer ones, and her shirt a deep red. Her file is not changed
    SC.view_settings.view_transform = 'Standard'; SC.view_settings.exposure = -.30
    try: SC.view_settings.look = 'Medium High Contrast'
    except TypeError: SC.view_settings.look = 'None'
    for o in her.parts:
        for q in o.material_slots if o.type == 'MESH' else ():
            if q.material and q.material.name == 'red': q.link = 'OBJECT'; q.material = sheets.MATS['b_crimson']
START = set(bpy.data.objects)

def sit(face, turn=(0, 0, 0), body=(0, 0, 0), look=(0, 0), arms=None, **kw):
    her.arm.matrix_world = M()      # back to the middle, wherever the last picture left her
    p = P.lean(P.head(P.stand(.4), *turn), *body); p = P.bake(P.arm(p, **arms) if arms else p); D = her.solve(p); her.swing(D, None); her.put(D, [p.arm[s]['shape'] for s in 'RL']); her.face(face, gaze=look, **kw); return D['head'] @ V((0, -.10, .745)), D

def area(e, n, at, to, size, w, c): o = rig.area(n, e + V(at), e + V(to), size, w, c); o.visible_camera = False; return o
def card(name, pts, mat, thick=.004): return sheets.sheet(name, pts, [tuple(range(len(pts)))], 'b_' + mat, thick=thick)
def disc(at, r, mat, n=40, y=0): return card('disc', [V(at) + V((r * math.cos(2 * math.pi * i / n), y, r * math.sin(2 * math.pi * i / n))) for i in range(n)], mat)
def rays(at, a, b, n=14, far=4, tilt=.05):
    for k, name in enumerate((a, b)):
        for i in range(k, 2 * n, 2): u, w = [2 * math.pi * (i + q) / (2 * n) + tilt for q in (0, 1)]; sheets.sheet('ray', [V(at), V(at) + V((math.cos(u), 0, math.sin(u))) * far, V(at) + V((math.cos(w), 0, math.sin(w))) * far], [(0, 2, 1)], 'b_' + name)

def katana(guard, along, edge, size=1., blade=.66, wide=.050, grip='pine', metal=('shade', 'steel')):
    """A folded paper katana. guard = where the blade meets the handle, along = towards the point, edge = the side that cuts."""
    x = V(along).normalized(); z = V(edge); z = (z - x * x.dot(z)).normalized(); m = M.Translation(guard) @ M((x, z.cross(x), z)).transposed().to_4x4() @ M.Scale(size, 4); n = 12; bend = lambda u: -.035 * (u / blade) ** 2
    row = []
    for i in range(n + 1):
        u = blade * i / n; w = wide * (1 if i < n - 1 else .78 if i == n - 1 else 0); b = bend(u); row.append(((u, 0, b - wide * .5), (u, -.009 if w else 0, b - wide * .5 + w * .42), (u, 0, b - wide * .5 + w), (u, .009 if w else 0, b - wide * .5 + w * .42)))
    for a, c, mat in ((0, 1, metal[0]), (1, 2, metal[1]), (2, 3, metal[1]), (3, 0, metal[0])):
        vs = [q[a] for q in row] + [q[c] for q in row]; sheets.sheet('blade', vs, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], 'b_' + mat, m)
    ring = lambda u, a, b, k=8: [(u, a * math.cos(2 * math.pi * (i + .5) / k), b * math.sin(2 * math.pi * (i + .5) / k)) for i in range(k)]
    sheets.hull('guard', ring(-.008, .050, .050) + ring(.006, .050, .050), 'b_gold', m); sheets.hull('collar', ring(.006, .014, .030) + ring(.034, .012, .029), 'b_gold', m)
    L = .24; sheets.hull('grip', ring(-.008, .019, .025) + ring(-L, .019, .025), 'b_' + grip, m); sheets.hull('end', ring(-L, .023, .029) + ring(-L - .020, .020, .026), 'b_gold', m)
    for i in range(5): c = -.032 - i * .042; [sheets.sheet('wrap', [(c - .017, s * .0200, 0), (c, s * .0200, .0135), (c + .017, s * .0200, 0), (c, s * .0200, -.0135)], [(0, 1, 2, 3)], 'b_cream', m) for s in (-1, 1)]
    return m

def word(text, at, high, mat, left=None, deep=.008):
    """Cut-out paper letters, `high` metres tall, centred on `at` (or starting there)."""
    c = bpy.data.curves.new(text, 'FONT'); c.body = text; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.extrude = deep / 2; c.materials.append(sheets.MATS['b_' + mat]); o = bpy.data.objects.new(text, c); SC.collection.objects.link(o); bpy.context.view_layer.update()
    b = [V(q) for q in o.bound_box]; x0, x1, y0, y1 = min(q.x for q in b), max(q.x for q in b), min(q.y for q in b), max(q.y for q in b); k = high / (y1 - y0)
    dx = -x0 if left == 'left' else -x1 if left == 'right' else -(x0 + x1) / 2; o.matrix_world = M.Translation(at) @ M.Rotation(R(90), 4, 'X') @ M.Scale(k, 4) @ M.Translation((dx, -(y0 + y1) / 2, 0)); return (x1 - x0) * k

def shoot(name, at, to, lens, size, focus, fstop=11):
    r = SC.render; r.resolution_x, r.resolution_y = size; r.resolution_percentage = round(float(res) * 100); rig.camera(at, to, lens, fstop=fstop, focus=focus); SC.camera.data.clip_start = .02; r.filepath = f'{OUT}/{TAG}{name}.png'; bpy.ops.render.render(write_still=True); print('DONE', name, flush=True)

def dp_light(e, back=70):
    SC.world.node_tree.nodes['Background'].inputs[1].default_value = .14
    area(e, 'key', (-1.2, -2.1, 1.0), (0, 0, 0), (1, 1), 98, (1, .93, .85)); area(e, 'front', (.8, -2.5, .1), (0, 0, -.1), (1.4, 1.4), 46, (.94, .95, 1)); area(e, 'rim', (.9, .6, .8), (0, 0, 0), (.5, .8), 40, (1, .88, .62)); area(e, 'rim2', (-.9, .6, .6), (0, 0, 0), (.5, .8), 30, (1, .88, .62)); area(e, 'back', (0, .5, 1.6), (0, 2.2, .1), (1.6, 1.6), back, (1, 1, 1))
def dp_shoot(name, e, x=0, z=.030, lens=122): shoot(name, e + V((x, -1.9, .01)), e + V((x, 0, z)), lens, (1000, 1000), e + V((0, -.08, 0)))

def back(e, mat, sun, r=.235, z=.045): card('back', [e + V(q) for q in ((-9, 2.0, -6), (9, 2.0, -6), (9, 2.0, 6), (-9, 2.0, 6))], mat, 0); disc(e + V((0, 1.0, z)), r * 1.5, sun)
def dp_calm():
    e, D = sit('smile', (0, 3, 4), lid='shut', mouth='calm', brow='neutral'); back(e, 'hill3', 'sun'); dp_light(e, 42)
    katana(e + V((-.150, .20, -.085)), (.74, 0, .67), (-.67, 0, .74), .80, wide=.072); dp_shoot('dp_calm', e)
def dp_blade():
    e, D = sit('firm', (0, 2, 0), brow='sly', lid='soft'); back(e, 'deep', 'coral'); dp_light(e, 42)
    katana(e + V((-.150, -.17, -.112)), (1, 0, .17), (-.17, 0, 1), .62, wide=.115); dp_shoot('dp_blade', e, z=.022)
def dp_smirk():
    e, D = sit('sly', (7, -2, -6), (25, 0), (-1, 0), lid='soft', brow='sly'); rays(e + V((0, 2.2, .02)), 'mustard', 'sun'); dp_light(e, 58)
    katana(e + V((.155, .20, -.105)), (-.62, 0, .78), (-.78, 0, -.62), .80, wide=.072); dp_shoot('dp_smirk', e, .004)
def dp_wink():
    e, D = sit('smile', (0, 0, 7), brow='wink', mouth='wink', lid='wink'); rays(e + V((0, 2.2, .02)), 'hill4', 'hill3'); dp_light(e, 58)
    katana(e + V((.118, .20, .060)), (-.55, 0, -.83), (.83, 0, -.55), .72); dp_shoot('dp_wink', e)

# the pair that matches the slicing banner: katana on her back, same colours. a = sun with a green ring, b = green rays, c = green with the X
def dp_scene(kind):
    if kind in 'ad': back(e_[0], 'emerald', 'marigold', .232, .032)
    if kind == 'b': rays(e_[0] + V((0, 2.2, .02)), 'emerald', 'leaf'); disc(e_[0] + V((0, 1.0, .035)), .262, 'marigold')
    if kind == 'e': rays(e_[0] + V((0, 2.2, .02)), 'saffron', 'marigold')
    if kind in 'cd':
        e = e_[0]; kind == 'c' and card('back', [e + V(q) for q in ((-9, 2.0, -6), (9, 2.0, -6), (9, 2.0, 6), (-9, 2.0, 6))], 'emerald', 0)
        for i, (a, b) in enumerate((((-.30, .30), (.30, -.24)), ((.30, .30), (-.30, -.24)))):
            a, b = V((a[0], 0, a[1])) * 1.5, V((b[0], 0, b[1])) * 1.5; d = b - a; no = V((-d.z, 0, d.x)).normalized(); f = [(a + d * j / 20, (.034 if kind == 'c' else .024) * (1 - (j / 10 - 1) ** 2) ** .6 if 0 < j < 20 else 0) for j in range(21)]; card('cut', [e + V((q.x, .96 - .02 * i, q.z + .03)) for q in [m + no * w for m, w in f] + [m - no * w for m, w in f[::-1]]], 'ivory' if kind == 'c' else 'emerald', .002)
e_ = [None]
def dp_pose(name, kind, guard, along, *a, **kw): e_[0], D = sit(*a, **kw); dp_scene(kind); dp_light(e_[0], 40); katana(e_[0] + V(guard), along, (along[2], 0, -along[0]), .74); dp_shoot(f'{name}_{kind}', e_[0], .004 if 'smirk' in name else 0)
def smirk(kind): dp_pose('dp_smirk', kind, (-.138, .20, .040), (.42, 0, -.91), 'sly', (7, -2, -6), (25, 0), (-1, 0), lid='soft', brow='sly')
def wink(kind): dp_pose('dp_wink', kind, (-.128, .20, .040), (.42, 0, -.91), 'smile', (0, 0, 7), brow='wink', mouth='wink', lid='wink')
def dp_smirk_a(): smirk('a')
def dp_smirk_b(): smirk('b')
def dp_smirk_c(): smirk('c')
def dp_smirk_d(): smirk('d')
def dp_smirk_e(): smirk('e')
def dp_wink_d(): wink('d')
def dp_wink_a(): wink('a')
def dp_wink_b(): wink('b')
def dp_wink_c(): wink('c')

# banners: 2560x1440, of which phones show about the middle 1546x423 and computers the middle 2560x423
PX = 1.09 / 1440; WIDE = (2560, 1440)
def wide_light(e, sky=95):
    SC.world.node_tree.nodes['Background'].inputs[1].default_value = .22
    area(e, 'key', (-1.6, -2.6, 1.3), (0, 0, 0), (1.4, 1.4), 190, (1, .93, .85)); area(e, 'front', (1.4, -3.0, .2), (0, 0, -.1), (2, 2), 90, (.94, .95, 1)); area(e, 'rim', (1.0, .7, .9), (0, 0, 0), (.6, .9), 40, (1, .88, .62)); area(e, 'rim2', (-1.0, .7, .7), (0, 0, 0), (.6, .9), 30, (1, .88, .62)); area(e, 'sky', (0, -.2, 2.2), (0, 2.2, .1), (4, 1.5), sky, (1, 1, 1))
def wide_shoot(name, e, z=.055, fstop=11, lens=99): shoot(name, e + V((0, -3.0, z)), e + V((0, 0, z)), lens, WIDE, e + V((0, -.08, 0)), fstop)
def hill(e, y, z, high, mat, seed, n=26, w=2.4):
    q = random.Random(seed); f = [(q.uniform(.5, 1), q.uniform(1.2, 3.4), q.uniform(0, 6.3)) for _ in range(3)]; top = lambda x: z + high * sum(a * math.sin(b * x + c) for a, b, c in f) / 2 + q.uniform(-.006, .006)
    xs = [-w + 2 * w * i / n for i in range(n + 1)]; t = [top(x) for x in xs]; card('hill', [e + V((x, y, k)) for x, k in zip(xs, t)] + [e + V((w, y, -1.4)), e + V((-w, y, -1.4))], mat, .012); return lambda x: t[min(n, max(0, round((x + w) / (2 * w) * n)))]
def pine(e, x, y, z, h, mat):
    for i in range(3): a = h * (.30 - .07 * i); b = h * .25 * i; card('pine', [e + V((x - a, y - .004 * i, z + b)), e + V((x + a, y - .004 * i, z + b)), e + V((x, y - .004 * i - .012, z + b + h * .46))], mat, .003)
def plane_at(e, words, nose, way, size, bank, seed=1, crush=0): a = Paper(words, seed=seed); a.draw(P.fly(e + V(nose), V(way), size, bank), a.last * crush, fold=4); return a

STORM = [(w, x * k, z, a, b * k) for k, row in ((-1, (('weight', .225, .098, .23, 62), ('loud', .46, .128, .22, 52), ('thin', .66, .085, .24, 70), ('quiet', .70, -.050, .22, 84), ('home', .36, .40, .30, 60), ('weight', .30, -.36, .28, 60))), (1, (('married', .225, .098, .23, 62), ('salary', .46, .128, .22, 52), ('sensitive', .66, .085, .24, 70), ('changed', .70, -.050, .22, 84), ('loud', .38, .41, .30, 60), ('quiet', .28, -.37, .28, 60)))) for w, x, z, a, b in row]
def storm_set(side=1):      # side 1 = handle over the shoulder at the top right, blade down to the bottom left; -1 = the other way round, as in the display picture
    e, D = sit('smile', (0, 3, 3), lid='shut', mouth='calm', brow='neutral'); back(e, *(('emerald', 'marigold') if RICH else ('hill4', 'sun')), .22); wide_light(e, 62 if RICH else 95)
    if RICH: SC.view_settings.exposure = -.56; area(e, 'sides', (0, -3.4, .9), (0, 0, 0), (4, .8), 75, (1, .96, .9))      # the same light as the moving banner
    word('THE CALM', e + V((-.262, .10, -.022)), 96 * PX, 'ivory' if RICH else 'cream', 'right'); word('KATANA', e + V((.262, .10, -.022)), 96 * PX, 'ivory' if RICH else 'cream', 'left'); katana(e + V((.154 * side, .20, .071)), (-.79 * side, 0, -.61), (.61 * side, 0, -.79), .95, wide=.06, metal=('slate', 'silver')) if RICH else katana(e + V((-.19, .20, -.16)), (.74, 0, .67), (-.67, 0, .74), .95, wide=.06)
    return e, [Paper(w, seed=1) for w, *_ in STORM]
def storm_draw(e, sheets_, t):
    """One moment of the loop: planes race in, stop in the air, she opens her eyes, they crumple and fall."""
    for i, (a, (w, x, z, size, bank)) in enumerate(zip(sheets_, STORM)):
        k = i % 6; come = .55 + .13 * k + .05 * (i > 5); stop = come + .42; go = 3.35 + .05 * ((i * 5) % 12); u = min(1, max(0, (t - come) / .42)); far = 1.5 * (1 - u) ** 2.2; way = V((-x, 0, (.04 - z) * .8)).normalized(); q = t - stop
        nose = e + V((x, -.02, z - .018)) - way * far + V((0, 0, .004 * math.sin(t * 2.4 + i) * (q > 0))); shiver = 11 * math.exp(-7 * q) * math.sin(46 * q) if q > 0 else 0; c = min(1, max(0, (t - go) / .22)); d = max(0, t - go - .20); a.draw(M.Translation((0, 0, -4.9 * d * d)) @ P.fly(nose, way, size, bank + shiver), a.last * (1 - (1 - c) ** 2), fold=4); a.ob.hide_render = t < come or d > .9
def banner_storm(side=1):
    """Judgments from every side stop in the air; she doesn't even open her eyes."""
    e, ps = storm_set(side); storm_draw(e, ps, 2.3); wide_shoot('banner_storm' if side > 0 else 'banner_storm_left', e, .032)
def banner_storm_left(): banner_storm(-1)
def anim_storm(t, c={}):
    if not c: c['e'], c['p'] = storm_set()
    up = P.ss(2.75, 3.0, t) * (1 - P.ss(4.9, 5.3, t)); breath = math.sin(2 * math.pi * t / 7); lid = 'shut' if up < .25 else 'half' if up < .7 else 'soft'
    sit('sly' if up > .25 else 'smile', (0, 3 - 3 * up + .6 * breath, 3 + 3 * up), (0, .5 * breath, 0), (0, 0), lid=lid, mouth='smile' if up > .5 else 'calm', brow='sly' if up > .25 else 'neutral'); storm_draw(c['e'], c['p'], t); return c['e'], .032
def banner_hills():
    """The channel's old picture, misty hills and a katana, rebuilt in paper."""
    e, D = sit('sly', (-10, 0, 4), (-8, 0), (0, 0), lid='soft', brow='sly'); her.arm.matrix_world = M.Translation((.40, 0, 0)) @ her.arm.matrix_world; f = e
    card('back', [f + V(q) for q in ((-9, 2.4, -6), (9, 2.4, -6), (9, 2.4, 6), (-9, 2.4, 6))], 'sky', 0); disc(f + V((.74, 2.0, .15)), .40, 'sun')
    for y, z, h, m, k in ((1.7, .10, .16, 'mist', 3), (1.3, -.02, .13, 'hill1', 8), (.9, -.12, .11, 'hill2', 5), (.55, -.24, .08, 'hill3', 12)):
        t = hill(f, y, z, h, m, k); q = random.Random(k)
        for i in range(7): x = q.uniform(-1.25, 1.25); pine(f, x, y - .03, t(x) - .02, q.uniform(.10, .20), {'mist': 'hill1', 'hill1': 'hill2', 'hill2': 'hill3', 'hill3': 'hill4'}[m])
    wide_light(f); katana(f + V((-.560, .05, .085)), (-.50, 0, -.86), (-.86, 0, .50), .80, wide=.058); word('THE CALM KATANA', f + V((-.470, .05, .090)), 104 * PX, 'pine', 'left'); word('SAY NO WITHOUT THE GUILT', f + V((-.470, .05, -.005)), 50 * PX, 'coral', 'left'); wide_shoot('banner_hills', f, .034)
RING = (('man', -.285, 'neutral', -12), ('aunty', -.500, 'firm', 14), ('girl', -.715, 'sly', 10), ('uncle', -.935, 'neutral', -14), ('friend', .285, 'neutral', -12), ('aunty2', .500, 'firm', 15), ('boy', .715, 'startled', -14), ('colleague', .935, 'sly', 12))      # name, place, face while staring, where the head rests. No two people in the same colour side by side: aunty and uncle both wear olive
def crowd_draw(t, c):
    """One moment of the loop: one by one they all stare and mutter, she looks left and right, winks at us, and they look away."""
    turn = lambda a, b: P.ss(a, a + .25, t) * (1 - P.ss(b, b + .25, t)); L, K = turn(1.75, 2.5), turn(2.6, 3.35); w = 3.95 <= t < 4.45; near = 3.86 <= t < 4.54; b_ = math.sin(2 * math.pi * t / 7)
    e, D = sit('smile', (-9 * L + 9 * K, .6 * b_, 5 * P.ss(3.5, 3.8, t) * (1 - P.ss(5.2, 5.8, t))), (0, 0, 0), (-2 if L > .4 else 2 if K > .4 else 0, 0), lid='wink' if w else 'winkhalf' if near else 'soft', brow='wink' if near else 'sly' if t > 1.75 else 'neutral', mouth='wink' if near else 'smile' if t > 3.4 and t < 5.6 else 'calm')
    for n, x, face, rest in RING:
        a = G.CROWD[n]; rank = abs(x) / .22 + (x > 0) * .5; s = 1 if x < 0 else -1; on = P.ss(.45 + .15 * rank, .75 + .15 * rank, t); off = P.ss(4.62 + .05 * rank, 4.90 + .05 * rank, t); k = on * (1 - off); shock = 4.15 + .03 * rank < t and k > .3; mute = (t * 7 + rank * 3) % 5
        p = P.bake(P.lean(P.head(P.stand(.3 + abs(x) + .25 * math.sin(2 * math.pi * t / 7)), s * 25 * k + rest * (1 - k), 2 + 3 * math.sin(6.28 * t * 1.5 + rank) * (k > .9 and not shock) * .4, s * -6 * k), s * 10 * k, 0)); Q = a.solve(p); a.swing(Q, None); a.put(Q, ['rest', 'rest'])
        talk = k > .9 and not shock and n in ('aunty', 'man', 'aunty2', 'colleague', 'girl') and 1.6 < t < 3.8; a.face('startled' if shock else face if k > .5 else 'neutral', gaze=(2 * s, 0) if k > .5 else (-s, 1) if off > .5 and t < 5.9 else (0, 0), mouth=('talk2', 'talk1', 'flat', 'talk1', 'um')[int(mute)] if talk else None)
        if n not in c: c[n] = (D['head'] @ V((0, 0, .745))).z - (Q['head'] @ V((0, 0, .745))).z - .035
        a.arm.matrix_world = M.Translation((x * 1.01, .36 + .10 * (abs(x) > .6), c[n]))
    return e
HERS = 62      # how strong her own light is
def crowd_set(t):
    for x in G.CROWD.values(): x.show(True)
    c = {}; e = crowd_draw(t, c); back(e, 'hill4', 'sun', .235); wide_light(e, 80)
    for o in bpy.data.objects:      # the crowd in softer light, and a light of her own for the lead
        if o not in START and o.type == 'LIGHT' and o.name.split('.')[0] in ('key', 'front'): o.data.energy *= .52
    only = bpy.data.collections.get('only her') or bpy.data.collections.new('only her'); [only.objects.link(o) for o in her.parts if o.type == 'MESH' and o.name not in only.objects]
    for at, size, w, col in (((-1.1, -2.0, .9), (.8, .8), HERS, (1, .94, .85)), ((.6, -2.2, .1), (1, 1), HERS * .45, (1, .97, .94)), ((.5, .55, .55), (.5, .6), 26, (1, .82, .45)), ((-.5, .55, .55), (.5, .6), 26, (1, .82, .45))): area(e, 'hers', at, (0, 0, .02), size, w, col).light_linking.receiver_collection = only
    return e, c
def banner_crowd():
    """Everyone has an opinion. She has a wink."""
    e, c = crowd_set(4.05); wide_shoot('banner_crowd', e, .012, 2.8); [x.show(False) for x in G.CROWD.values()]
def anim_crowd(t, c={}):
    if not c: c['e'], c['z'] = crowd_set(0)
    crowd_draw(t, c['z']); return c['e'], .012

# ---- the slash: planes stop, one wide cut, a beat of nothing, they fall in halves, she winks
import bmesh, inspect
from mathutils import Quaternion as Q
SLASH = (1.94, 2.06)      # the blade crosses the strip between these seconds
#           second   hand (x, y, height; her eyes are at .745)   fingers            back of the hand   elbow              blade points       cutting edge      body turn, lean
SWORD = ((0.00, (-.255, -.300, .590), (.45, -.85, .15), (-.1, .1, 1), (-1, .1, -.6), (1, 0, .07), (0, -.25, -1), 4, 0),
         (1.50, (-.255, -.300, .590), (.45, -.85, .15), (-.1, .1, 1), (-1, .1, -.6), (1, 0, .07), (0, -.25, -1), 4, 0),
         (1.80, (.080, -.300, .565), (.90, -.45, .15), (0, -.4, 1), (-.7, -.3, -.7), (1, .22, .16), (0, -.35, -1), 25, 3),
         (1.94, (.095, -.295, .565), (.90, -.45, .15), (0, -.4, 1), (-.7, -.3, -.7), (1, .26, .18), (0, -.35, -1), 27, 3),
         (2.00, (-.170, -.420, .560), (0, -1, .05), (0, 0, 1), (-.9, .2, -.6), (.1, -1, .02), (-1, 0, -.6), 2, 6),
         (2.06, (-.420, -.240, .580), (-1, -.4, .05), (0, -.3, 1), (-.5, .7, -.6), (-1, -.20, .04), (0, .2, -1), -20, 4),
         (2.22, (-.445, -.190, .590), (-1, -.3, .10), (0, -.3, 1), (-.4, .9, -.6), (-1, -.05, .085), (0, .2, -1), -24, 3),
         (3.10, (-.440, -.195, .592), (-1, -.3, .10), (0, -.3, 1), (-.4, .9, -.6), (-1, -.05, .095), (0, .2, -1), -23, 3),
         (3.50, (-.255, -.215, .505), (-.1, -.35, 1), (-.6, -.6, 0), (-.9, .2, -.8), (-.80, .30, .52), (-.52, 0, -.80), 0, 0),
         (4.95, (-.255, -.215, .505), (-.1, -.35, 1), (-.6, -.6, 0), (-.9, .2, -.8), (-.80, .30, .52), (-.52, 0, -.80), 0, 0),
         (5.30, (-.250, -.320, .520), (.1, -.7, .7), (-.5, -.3, .5), (-1, .1, -.7), (-.02, -.15, 1), (-1, 0, 0), 2, 0),
         (5.70, (-.255, -.300, .590), (.45, -.85, .15), (-.1, .1, 1), (-1, .1, -.6), (1, 0, .07), (0, -.25, -1), 4, 0),
         (7.00, (-.255, -.300, .590), (.45, -.85, .15), (-.1, .1, 1), (-1, .1, -.6), (1, 0, .07), (0, -.25, -1), 4, 0))
def turned(along, edge): x = V(along).normalized(); z = V(edge); z = (z - x * x.dot(z)).normalized(); return M((x, z.cross(x), z)).transposed().to_quaternion()
def sword_at(t, SWORD=SWORD, quick=(1.93, 2.05, 2.22)):
    i = max(k for k in range(len(SWORD) - 1) if SWORD[k][0] <= t + 1e-6); a, b = SWORD[i], SWORD[i + 1]; u = min(1, max(0, (t - a[0]) / (b[0] - a[0]))); u = u if quick[0] < t < quick[1] else 1 - (1 - u) ** 2 if quick[1] <= t < quick[2] else u * u * (3 - 2 * u); mid = lambda k: tuple(V(a[k]).lerp(V(b[k]), u)); q, w = turned(a[5], a[6]), turned(b[5], b[6])
    if q.dot(w) < 0: w.negate()
    return [mid(k) for k in (1, 2, 3, 4)], q.slerp(w, u), a[7] + (b[7] - a[7]) * u, a[8] + (b[8] - a[8]) * u
AIR = [(w, k * x, z, size, k * bank, cut) for k, row in ((1, (('married', .36, .078, .37, 62, 48), ('salary', .50, -.158, .35, 66, -42), ('sensitive', .80, .050, .37, 70, -50), ('changed', .94, -.165, .35, 80, 40), ('loud', 1.20, .085, .35, 66, 46), ('quiet', .50, .42, .36, 60, 40), ('home', .46, -.52, .36, 60, -40))), (-1, (('weight', .36, .078, .37, 62, 48), ('thin', .56, -.172, .35, 66, -42), ('loud', .80, .050, .37, 70, -50), ('quiet', .98, -.170, .35, 80, 40), ('home', 1.20, .085, .35, 66, 46), ('weight', .50, .42, .36, 60, 40), ('married', .46, -.52, .36, 60, -40)))) for w, x, z, size, bank, cut in row]
def half(ob, place, co, no, side):
    """One side of a folded plane, cut along a straight line."""
    o = ob.copy(); o.data = ob.data.copy(); SC.collection.objects.link(o); i = place.inverted(); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=i @ co, plane_no=(i.to_3x3() @ no).normalized(), clear_outer=side > 0, clear_inner=side < 0); b.to_mesh(o.data); b.free(); return o
class Cut:
    """A plane that races in, stops in the air, is cut, waits, and falls in two."""
    def __init__(s, e, n, w, x, z, size, bank, cut):
        s.n, s.x, s.size, s.bank = n, x, size, bank; s.p = Paper(w, seed=1); k = n % 7; s.come = .30 + .10 * k + .05 * (x < 0); s.nose = e + V((x, -.02, z)); s.way = V((-x, 0, (-.03 - z) * .6)).normalized(); s.hit = SLASH[0] + (SLASH[1] - SLASH[0]) * (1.25 - max(-1.25, min(1.25, x))) / 2.5; s.go = 2.58 + .16 * (1.3 - x); q = random.Random(n); s.spin = [(V((q.uniform(-.5, .5), 1, q.uniform(-.3, .3))).normalized(), R(d * q.uniform(70, 150)), q.uniform(1.5, 2.3)) for d in (1, -1)]
        if x > 0: uv = s.p.ob.data.uv_layers['words'].data; [setattr(l, 'uv', (1 - l.uv[0], 1 - l.uv[1])) for l in uv]      # the words the right way up on planes from the right
        s.rest = s.place(s.hit); s.p.draw(s.rest, 0, fold=4); s.mid = s.nose - s.way * size * .50; a = R(cut); s.line = V((math.cos(a), 0, math.sin(a))); s.no = V((-math.sin(a), 0, math.cos(a))); s.two = [half(s.p.ob, s.rest, s.mid, s.no, d) for d in (-1, 1)]
        s.bits = [(card('bit', [(0, 0, 0), (q.uniform(.012, .030), 0, q.uniform(-.01, .01)), (q.uniform(0, .02), 0, q.uniform(.012, .028))], 'cream', .0015), V((q.uniform(-.32, .32), q.uniform(-.25, .05), q.uniform(.05, .42))), V((q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1))).normalized(), q.uniform(3, 9), q.uniform(-.1, .1)) for _ in range(5)]
    def place(s, t):
        u = min(1, max(0, (t - s.come) / .40)); far = 1.9 * (1 - u) ** 2.2; q = t - s.come - .40; shiver = 11 * math.exp(-7 * q) * math.sin(46 * q) if q > 0 else 0; return P.fly(s.nose - s.way * far + V((0, 0, .004 * math.sin(t * 2.4 + s.n) * (q > 0))), s.way, s.size, s.bank + shiver)
    def draw(s, t):
        cut = t >= s.hit; s.p.ob.hide_render = cut or t < s.come
        if not cut: s.p.draw(s.place(t), 0, fold=4)
        q = t - s.go
        for o, d, (ax, w, g) in zip(s.two, (-1, 1), s.spin):
            o.hide_render = not cut or q > 1.5; u = max(0, q); fall = max(0, q - .14); off = s.no * d * (.004 + .035 * (1 - math.exp(-7 * u))) + s.line * d * .05 * (1 - math.exp(-5 * u)) + V((0, 0, -g * .5 * fall * fall * 1.5)); o.matrix_world = M.Translation(s.mid + off) @ M.Rotation(w * (u * .25 + fall * 1.2), 4, ax) @ M.Translation(-s.mid) @ s.rest
        for o, v, ax, w, along in s.bits: o.hide_render = q < 0 or q > 1.3; u = max(0, q); k = (1 - math.exp(-4 * u)) / 4; o.matrix_world = M.Translation(s.mid + s.line * along + V((v.x * k, v.y * k - .02, v.z * k - .42 * u * u))) @ M.Rotation(w * u, 4, ax)
def swoosh(e, t, c):
    """The path of the blade as one thin paper crescent, right to left."""
    if c.get('arc'): bpy.data.objects.remove(c.pop('arc'))
    a, b = SLASH; head = 1.35 - 2.7 * min(1, max(0, (t - a + .02) / (b - a))); tail = 1.35 - 2.7 * min(1, max(0, (t - b) / .20)) ** .8
    if t < a or tail - head < .05: return
    thin = 1 - .55 * P.ss(b, b + .2, t); n = 26; xs = [tail + (head - tail) * i / n for i in range(n + 1)]; zc = lambda x: -.158 + .085 * (x / 1.35) ** 2 + .060 * x; w = lambda i, x: thin * .050 * max(0, 1 - (x / 1.35) ** 2) ** .7 * min(1, i / 5) * min(1, (n - i) / 1.5 + .25)
    c['arc'] = card('arc', [e + V((x, -.62, zc(x) + w(i, x))) for i, x in enumerate(xs)] + [e + V((x, -.62, zc(x) - w(i, x) * .6)) for i, x in reversed(list(enumerate(xs)))], 'white', .002)
def slice_draw(t, c):
    hand, q, turn, fwd = sword_at(t); P.HAND['sword'] = (*hand, 'fist'); b_ = math.sin(2 * math.pi * t / 7); w = 3.80 <= t < 4.35; near = 3.71 <= t < 4.44; wake = P.ss(1.18, 1.34, t) * (1 - P.ss(5.85, 6.05, t)); tough = 1.3 < t < 3.25; happy = 3.35 <= t < 5.5
    lid = 'wink' if w else 'winkhalf' if near else 'shut' if wake < .3 else 'half' if wake < .75 else 'soft'
    e, D = sit('firm' if tough else 'smile', (-turn * .92, 3 * (1 - wake) - fwd * .8 + .6 * b_, 5 * P.ss(3.35, 3.7, t) * (1 - P.ss(4.9, 5.3, t))), (turn, fwd + .4 * b_, 0), (0, 0), arms=dict(R='sword'), lid=lid, brow='wink' if near else 'sly' if tough or happy else 'neutral', mouth='wink' if near else 'smile' if happy else 'calm')
    if 'sword' in c: c['sword'].matrix_world = M.Translation(P.palm_of(D, 'R')) @ q.to_matrix().to_4x4() @ M.Translation((.085, 0, 0)); [x.draw(t) for x in c['air']]; swoosh(c['e'], t, c)
    return e
P.palm_of = lambda D, s: D['hand' + s] @ (her.rest['hand' + s].translation + V((0, 0, -.065)))
def slice_set():
    c = {}; e = c['e'] = slice_draw(0, c); back(e, 'hill4', 'sun', .255); wide_light(e, 130); area(e, 'sides', (0, -3.4, .9), (0, 0, 0), (4, .8), 95, (1, .96, .9)); old = set(bpy.data.objects); katana((0, 0, 0), (1, 0, 0), (0, 0, 1), 1.06, wide=.064); h = c['sword'] = bpy.data.objects.new('sword', None); SC.collection.objects.link(h)
    for o in set(bpy.data.objects) - old - {h}: o.parent = h
    c['air'] = [Cut(e, n, *a) for n, a in enumerate(AIR)]; return c
def anim_slice(t, c={}):
    if not c: c.update(slice_set())
    slice_draw(t, c); return c['e'], -.045

# ---- the cross: katana on her back, she draws it, cuts one X on each side, puts it back and winks
DOWN = (.68, -.02, -.73); EDGE = (-.73, 0, -.68); GRIP = ((-.226, .200, .735), (.15, .75, -.55), (-.5, .45, .75), (-.8, .1, .9)); SIDE = ((-.250, -.050, .020), (0, -.15, -1), (-1, 0, 0), (-.3, 1, -.2)); HELD = (1.66, 3.90)      # she holds it between these seconds
CROSS = ((0.00, *SIDE, DOWN, EDGE, 0, 0), (1.26, *SIDE, DOWN, EDGE, 0, 0), (1.60, *GRIP, DOWN, EDGE, 0, 0), (1.76, *GRIP, DOWN, EDGE, 0, 2),
    (1.84, (-.300, .030, .900), (-.1, .2, 1), (-.4, .6, .5), (-.9, .1, .5), (.25, .95, .30), (-.9, .2, -.1), 4, 2),
    (1.92, (-.190, -.270, .790), (.1, -.5, .9), (-.5, .5, .5), (-1, 0, -.4), (-.30, -.15, 1), (.9, -.3, .25), 8, 3),                                     # right side, down to the right
    (2.00, (.120, -.340, .560), (.85, -.5, 0), (0, -.3, 1), (-.7, -.3, -.7), (1, -.45, -.32), (-.25, -.3, -1), 20, 5),
    (2.10, (.110, -.300, .660), (.80, -.5, .3), (0, -.3, 1), (-.7, -.3, -.7), (1, -.20, .48), (.35, -.4, -.9), 20, 3),                                   # right side, down to the left
    (2.20, (-.110, -.400, .530), (0, -1, -.1), (0, 0, 1), (-.9, .2, -.6), (-.10, -1, -.30), (-.8, 0, -.6), 4, 6),
    (2.30, (-.130, -.390, .530), (-.1, -1, 0), (0, 0, 1), (-.9, .2, -.6), (-.30, -1, -.35), (-.6, .3, -.8), 0, 5),                                       # left side, up to the left
    (2.40, (-.420, -.200, .690), (-1, -.3, .3), (0, -.3, 1), (-.5, .8, -.5), (-1, -.15, .45), (-.4, .1, -.9), -18, 2),
    (2.50, (-.260, -.280, .780), (-.3, -.5, .9), (-.5, .2, .7), (-1, .1, -.5), (-.15, -.20, 1), (-1, 0, -.1), -12, 2),                                   # left side, down to the left
    (2.60, (-.430, -.220, .580), (-1, -.3, .05), (0, -.3, 1), (-.4, .9, -.6), (-1, -.15, -.22), (0, .2, -1), -24, 4),
    (2.76, (-.445, -.190, .590), (-1, -.3, .10), (0, -.3, 1), (-.4, .9, -.6), (-1, -.05, .02), (0, .2, -1), -24, 3), (3.20, (-.440, -.195, .592), (-1, -.3, .10), (0, -.3, 1), (-.4, .9, -.6), (-1, -.05, .04), (0, .2, -1), -22, 3),
    (3.42, (-.350, -.060, .860), (-.2, .1, 1), (-.5, .4, .5), (-.9, .2, -.2), (-.35, .30, .95), (-.9, .1, -.3), -8, 0), (3.56, (-.300, .110, .850), (-.1, .5, .8), (-.5, .4, .6), (-.9, .1, .4), (.35, .90, .05), (-.9, .2, -.3), 0, 0),
    (3.66, (-.305, .190, .820), (.10, .75, -.3), (-.5, .45, .75), (-.8, .1, .9), DOWN, EDGE, 0, 0), (3.80, *GRIP, DOWN, EDGE, 0, 0), (3.92, *GRIP, DOWN, EDGE, 0, 0), (4.28, *SIDE, DOWN, EDGE, 0, 0), (7.00, *SIDE, DOWN, EDGE, 0, 0))
STROKES = [(1.91, (.17, .125), (1.28, -.215)), (2.10, (1.28, .125), (.17, -.215)), (2.30, (-.17, -.215), (-1.28, .125)), (2.50, (-.17, .125), (-1.28, -.215))]      # when, from, to, on the picture
LAST = .10; BREAK = 2.94      # seconds one stroke takes; when the pieces let go
AIR2 = [(w, k * x, z, size, k * bank) for k, row in ((1, (('married', .36, .048, .37, 62), ('salary', .50, -.150, .35, 66), ('sensitive', .80, .024, .37, 70), ('changed', .94, -.158, .35, 80), ('loud', 1.20, .050, .35, 66), ('quiet', .50, .42, .36, 60), ('home', .46, -.52, .36, 60))), (-1, (('weight', .36, .048, .37, 62), ('thin', .54, -.158, .35, 66), ('loud', .80, .024, .37, 70), ('quiet', .97, -.155, .35, 80), ('home', 1.20, .050, .35, 66), ('weight', .50, .42, .36, 60), ('married', .46, -.52, .36, 60)))) for w, x, z, size, bank in row]
class Crossed(Cut):
    """A plane cut twice, like an X: it hangs in the air, then bursts into four."""
    def __init__(s, e, n, w, x, z, size, bank):
        super().__init__(e, n, w, x, z, size, bank, 40); [bpy.data.objects.remove(o) for o in s.two]; a, b = STROKES[:2] if x > 0 else STROKES[2:]; near = lambda k: k[0] + LAST * min(1, max(0, (x - k[1][0]) / (k[2][0] - k[1][0]))); s.hits = near(a), near(b); s.hit = s.hits[0]; s.rest = s.place(s.hit); s.p.draw(s.rest, 0, fold=4); q = random.Random(n + 50)
        s.nos = [V((-math.sin(R(k)), 0, math.cos(R(k)))) for k in (38, -38)]; s.four = []
        for d in (-1, 1):
            h = half(s.p.ob, s.rest, s.mid, s.nos[0], d)
            for f in (-1, 1): s.four.append((half(h, s.rest, s.mid, s.nos[1], f), d, f, V((q.uniform(-.5, .5), 1, q.uniform(-.3, .3))).normalized(), R(q.choice((-1, 1)) * q.uniform(70, 170)), q.uniform(1.5, 2.4)))
            bpy.data.objects.remove(h)
        s.go = BREAK + .11 * abs(x) + .05 * (x < 0)
    def draw(s, t):
        cut = t >= s.hit; s.p.ob.hide_render = cut or t < s.come
        if not cut: s.p.draw(s.place(t), 0, fold=4)
        q = t - s.go; u = max(0, q); fall = max(0, q - .12)
        for o, d, f, ax, w, g in s.four:
            o.hide_render = not cut or q > 1.5; gap = s.nos[0] * d * .005 + s.nos[1] * f * .005 * (t >= s.hits[1]); out = (s.nos[0] * d + s.nos[1] * f).normalized(); o.matrix_world = M.Translation(s.mid + gap + out * .075 * (1 - math.exp(-7 * u)) + V((0, -.10 * u, -g * .75 * fall * fall))) @ M.Rotation(w * (u * .3 + fall * 1.2), 4, ax) @ M.Translation(-s.mid) @ s.rest
        for o, v, ax, w, along in s.bits: o.hide_render = q < 0 or q > 1.3; k = (1 - math.exp(-4 * u)) / 4; o.matrix_world = M.Translation(s.mid + s.line * along + V((v.x * k, v.y * k - .02, v.z * k - .42 * u * u))) @ M.Rotation(w * u, 4, ax)
def strokes(e, t, c):
    """Each cut is a white paper sliver: it shoots across, stays as a thin line so the X is seen whole, and goes when the pieces let go."""
    [bpy.data.objects.remove(o) for o in c.pop('cuts', [])]; c['cuts'] = []; n = 22; y = -.45; k = (3 + y) / 3
    for i, (a, p0, p1) in enumerate(STROKES):
        head = min(1, (t - a + .02) / LAST); gone = P.ss(BREAK - .06, BREAK + .10, t)
        if t < a or gone >= 1: continue
        fat = (1 - .76 * P.ss(a + LAST + .02, a + LAST + .16, t)) * (1 - gone); p0, p1 = V((p0[0], 0, p0[1])), V((p1[0], 0, p1[1])); d = p1 - p0; no = V((-d.z, 0, d.x)).normalized() * (1 if d.x < 0 else -1); up, low = [], []
        for j in range(n + 1): v = head * j / n; m = p0 + d * v + no * .022 * (1 - (2 * v - 1) ** 2); w = .040 * fat * max(0, 1 - (2 * v - 1) ** 2) ** .6 * (min(1, (n - j) / 1.5 + .2) if head < 1 else 1); up.append(m + no * w); low.append(m - no * w * .6)
        c['cuts'].append(card('cut', [e + V((q.x * k, y + .004 * i, -.045 + (q.z + .045) * k)) for q in up + low[::-1]], 'white', .002))
def cross_draw(t, c):
    hand, q, turn, fwd = sword_at(t, CROSS, (1.80, 2.60, 2.76)); held = HELD[0] <= t < HELD[1]; P.HAND['sword'] = (*hand, 'fist' if HELD[0] - .05 <= t < HELD[1] else 'open' if 1.30 < t < 4.15 else 'rest'); b_ = math.sin(2 * math.pi * t / 7); w = 4.42 <= t < 5.00; near = 4.33 <= t < 5.09; wake = P.ss(1.02, 1.18, t) * (1 - P.ss(6.0, 6.2, t)); tough = 1.14 < t < 3.5; happy = 3.7 <= t < 6.0
    lid = 'wink' if w else 'winkhalf' if near else 'shut' if wake < .3 else 'half' if wake < .75 else 'soft'
    e, D = sit('firm' if tough else 'smile', (-turn * .80, 3 * (1 - wake) - fwd * .8 + .6 * b_, 5 * P.ss(3.9, 4.3, t) * (1 - P.ss(5.4, 5.9, t))), (turn, fwd + .4 * b_, 0), (0, 0), arms=dict(R='sword'), lid=lid, brow='wink' if near else 'sly' if tough or happy else 'neutral', mouth='wink' if near else 'smile' if happy or 1.5 < t < 1.9 else 'calm')
    chest = M(D['chest']); m = M.Translation(P.palm_of(D, 'R') - (chest.to_3x3() @ V(hand[2])).normalized() * .016) @ q.to_matrix().to_4x4() @ M.Translation((.085, 0, 0)); c['now'] = chest.inverted() @ m
    if 'sword' in c: c['sword'].matrix_world = m if held else chest @ c['worn']; c['case'].matrix_world = chest @ c['worn']; [x.draw(t) for x in c['air']]; strokes(c['e'], t, c)
    return e
def group(make):
    old = set(bpy.data.objects); make(); h = bpy.data.objects.new('group', None); SC.collection.objects.link(h)
    for o in set(bpy.data.objects) - old - {h}: o.parent = h
    return h
def scabbard(size=1.06, blade=.66, n=6):
    bend = lambda u: -.035 * (u / blade) ** 2 * size; ring = lambda u, k=1.: [(u, .018 * k * math.cos(2 * math.pi * (i + .5) / 8), bend(u) + .040 * k * math.sin(2 * math.pi * (i + .5) / 8)) for i in range(8)]; us = [.045 + (blade * size - .02) * i / n for i in range(n + 1)]
    [sheets.hull('case', ring(a) + ring(b), 'b_deep', M()) for a, b in zip(us, us[1:])]; sheets.hull('mouth', ring(.040, 1.12) + ring(.075, 1.12), 'b_gold', M())
def cross_set():
    if RICH: SC.view_settings.exposure = -.42      # so the white planes keep their folds and words
    c = {}; cross_draw(1.60, c); c['worn'] = c['now']; e = c['e'] = cross_draw(0, c); back(e, *(('emerald', 'marigold') if RICH else ('hill4', 'sun')), .255); wide_light(e, 62 if RICH else 130); area(e, 'sides', (0, -3.4, .9), (0, 0, 0), (4, .8), 75 if RICH else 95, (1, .96, .9)); c['case'] = group(scabbard); c['air'] = [Crossed(e, n, *a) for n, a in enumerate(AIR2)]; c['sword'] = group(lambda: katana((0, 0, 0), (1, 0, 0), (0, 0, 1), 1.06, wide=.064)); return c
def anim_cross(t, c={}):
    if not c: c.update(cross_set())
    cross_draw(t, c); return c['e'], -.045

# ---- the cross with her whole body: studied from a sword slash (long coil, shoulders lead, the arm trails, she swings past and settles), not a copy of it.
# Two swings cross the whole strip: the first low across her front, left to right; the second back over her head. They cross on each side of her: two X's, face clear
F = 24.; WHIP = ((54 / F, 60 / F), (70 / F, 76 / F)); BURST = 86 / F; HOLD = (40 / F, 111 / F); FAR = 1.34
#        picture  body turn, lean, tip, sideways, down
BODY = ((0, 0, 0, 0, 0, 0), (30, 0, 0, 0, 0, 0), (37, -8, 0, 0, -.005, 0), (40, -12, -1, 0, -.008, .002), (46, -30, -2, -3, -.020, .008), (52, -50, 2, -5, -.050, -.025), (54, -53, 3, -5, -.055, -.030), (58, 30, 8, 4, .035, -.035), (61, 50, 7, 4, .055, -.025), (65, 57, 4, 3, .055, -.018), (70, 58, 5, 3, .060, -.030), (73, -6, 3, -3, -.010, .004),
    (76, -38, 5, -4, -.050, -.020), (80, -46, 5, -4, -.060, -.028), (86, -34, 3, -2, -.040, -.015), (96, -32, 3, -2, -.038, -.012), (103, -16, 0, 0, -.010, 0), (111, -10, 0, 0, -.005, 0), (122, 0, 0, 0, 0, 0), (168, 0, 0, 0, 0, 0))
H0, H1 = SIDE[0] + SIDE[3], GRIP[0] + GRIP[3]
#        picture  hand, from her chest        elbow
ARM2 = ((0, *H0), (28, *H0), (32, -.40, -.20, .48, -.5, .8, -.6), (34.5, -.38, -.04, .74, -1, .3, -.1), (37, *H1), (41, *H1), (45, -.27, .06, .93, -.9, .1, .5), (50, -.34, -.02, .76, -.9, .4, -.3), (54, -.37, -.03, .70, -.8, .5, -.5), (56.5, -.24, -.33, .58, -.8, -.1, -.7), (58.5, -.05, -.40, .51, -.8, -.2, -.7), (60, .09, -.40, .60, -.7, -.3, -.7), (64, .16, -.33, .665, -.7, -.3, -.6), (70, .14, -.33, .63, -.6, -.4, -.6), (71, .06, -.36, .68, -.7, -.3, -.5), (72, -.22, -.20, .95, -1, .1, .2), (73.5, -.28, -.20, .90, -1, .2, 0), (75, -.38, -.22, .74, -.7, .6, -.4),
    (77, -.43, -.20, .59, -.4, .9, -.6), (81, -.44, -.14, .57, -.4, .9, -.6), (86, -.43, -.20, .61, -.4, .9, -.6), (96, -.43, -.20, .615, -.4, .9, -.6), (101, -.35, -.06, .86, -.9, .2, -.2), (105, -.30, .11, .85, -.9, .1, .4), (108, -.305, .19, .82, -.8, .1, .9), (111, *H1), (114, *H1), (116.5, -.38, -.04, .74, -1, .3, -.1), (119.5, -.40, -.20, .48, -.5, .8, -.6), (124, *H0), (168, *H0))
G0, G1, G2, G3 = SIDE[1] + SIDE[2], (-.5, -.6, .6, -.5, -.2, .8), (.1, .1, 1, -.5, -.8, 0), GRIP[1] + GRIP[2]; HANDWAY = ((0, *G0), (28, *G0), (32, *G1), (34.5, *G2), (37, *G3), (114, *G3), (116.5, *G2), (119.5, *G1), (124, *G0), (168, *G0))      # fingers, back of the hand: out to the side on the way, so her elbow never hides it
#        picture  blade points, cutting edge, True = measured from her chest
POINT = ((0, DOWN, EDGE, True), (42, DOWN, EDGE, True), (45, (.25, .95, .30), (-.9, .2, -.1), False), (49, (-.70, .50, .50), (-.3, -.2, -.9), False), (54, (-.94, .28, .17), (.3, -.3, -.9), False), (60, (.93, -.20, .30), (.35, -.3, .85), False), (64, (.88, .35, .32), (.30, -.2, .9), False), (70, (.93, -.10, -.25), (.1, 0, 1), False),
    (76, (-.93, -.1, -.20), (-.2, .1, -1), False), (80, (-.90, .25, -.34), (.2, .1, -1), False), (86, (-.97, -.05, -.05), (0, .2, -1), False), (96, (-.97, -.05, -.02), (0, .2, -1), False), (101, (-.35, .30, .95), (-.9, .1, -.3), False), (104.5, (.35, .90, .05), (-.9, .2, -.3), False), (108, DOWN, EDGE, True), (168, DOWN, EDGE, True))
def flow(keys, f):
    """A smooth way through the keys that never swings past one and stands still where two are the same."""
    i = max(k for k in range(len(keys) - 1) if keys[k][0] <= f + 1e-6); a, b = keys[i], keys[i + 1]; h = b[0] - a[0]; u = min(1, max(0, (f - a[0]) / h)); out = []
    slope = lambda k, j: (keys[k + 1][j] - keys[k][j]) / (keys[k + 1][0] - keys[k][0]) if 0 <= k < len(keys) - 1 else 0; tan = lambda k, j: (lambda p, q: 2 * p * q / (p + q) if p * q > 0 else 0)(slope(k - 1, j), slope(k, j))
    for j in range(1, len(a)): out.append(a[j] * (1 + 2 * u) * (1 - u) ** 2 + b[j] * u * u * (3 - 2 * u) + h * (tan(i, j) * u * (1 - u) ** 2 - tan(i + 1, j) * u * u * (1 - u)))
    return out
far = lambda i, s: -FAR + 2 * FAR * s if i == 0 else FAR - 2 * FAR * s
def arc(i, x): u = (math.sqrt(x * x + .012) / 1.28) ** .8; return -.325 + .465 * u if i == 0 else .262 - .530 * u
def gone_by(i, t): return min(1, max(0, (t - WHIP[i][0]) / (WHIP[i][1] - WHIP[i][0]))) ** 1.5      # how much of the swing is done
def when(i, s): return WHIP[i][0] + s ** (1 / 1.5) * (WHIP[i][1] - WHIP[i][0])
def aim_at(i, s): x = far(i, s); mid = 1 - (x / FAR) ** 2; return V((x, -.35 - .75 * mid, arc(i, x))) if i == 0 else V((x, -.45 + .30 * mid, arc(i, x) + .60 * mid))      # where the point of the blade goes
def body2(t):
    turn, fwd, tip, dx, dz = flow(BODY, t * F); b_ = math.sin(2 * math.pi * t / 7); wake = P.ss(1.02, 1.18, t) * (1 - P.ss(6.35, 6.55, t)); roll = 5 * P.ss(4.75, 5.1, t) * (1 - P.ss(5.9, 6.3, t))
    p = P.lean(P.head(P.stand(.4), -turn * .86, 3 * (1 - wake) - fwd * .7 + .6 * b_, roll - tip * .6), turn, fwd + .4 * b_, tip); return p, V((dx, 0, dz)), wake
def place(p, by): D = her.solve(p); return {k: M.Translation(by) @ m for k, m in D.items()}
def hair2():
    """Her hair swings with her: worked out once for the whole loop, twice round so the end meets the start."""
    her.clear = True; out = {}; p, by, _ = body2(0); her.swing(place(p, by), None)
    for lap in (0, 1):
        for k in range(7 * 96):
            p, by, _ = body2(k / 96); her.swing(place(p, by), 1 / 96)
            if lap and k % 4 == 0: out[k // 4] = {b: [q.copy() for q in v] for b, v in her.hair.items()}
    return out
def blade2(t, chest, hand, e):
    f = t * F; i = max(k for k in range(len(POINT) - 1) if POINT[k][0] <= f + 1e-6); a, b = POINT[i], POINT[i + 1]; u = min(1, max(0, (f - a[0]) / (b[0] - a[0]))); u = .4 * u + .6 * u * u * (3 - 2 * u); q, w = [turned(*[(chest @ V(x) if k[3] else V(x)) for x in k[1:3]]) for k in (a, b)]
    near = lambda q, w, u: q.slerp(-w if q.dot(w) < 0 else w, u); q = near(q, w, u)
    for k, (a, b) in enumerate(WHIP):
        if a < t < b + 2.5 / F: s = max(.02, gone_by(k, t)); d = aim_at(k, min(1, s + .03)) - aim_at(k, max(0, s - .03)); q = near(q, turned(e + aim_at(k, s) - hand, d), P.ss(a, a + 1.6 / F, t) * (1 - P.ss(b, b + 2.5 / F, t)))
    return q
class Whipped(Crossed):
    """A plane hit by both swings: each one jolts it, it hangs, then bursts."""
    def __init__(s, e, n, *a):
        super().__init__(e, n, *a); x = s.mid.x - e.x; s.hits = [when(i, min(1, max(0, (x - far(i, 0)) / (far(i, 1) - far(i, 0))))) for i in (0, 1)]; s.hit = s.hits[0]; s.go = BURST + .09 * abs(x); old = s.rest; s.rest = s.place(s.hit); s.back = old.inverted() @ old; s.was = old
    def draw(s, t):
        cut = t >= s.hit; s.p.ob.hide_render = cut or t < s.come
        if not cut: s.p.draw(s.place(t), 0, fold=4)
        q = t - s.go; u = max(0, q); fall = max(0, q - .10); kick = [max(0, t - h) for h in s.hits]; way = (V((1, 0, .25)), V((-1, 0, -.2))); jolt = sum((w * .030 * math.exp(-9 * k) * math.sin(26 * k) for w, k in zip(way, kick)), V())
        for o, d, f, ax, w, g in s.four:
            o.hide_render = not cut or q > 1.5; gap = s.nos[0] * d * .008 * (1 - math.exp(-18 * kick[0])) + s.nos[1] * f * .008 * (1 - math.exp(-18 * kick[1])); out = (s.nos[0] * d + s.nos[1] * f).normalized()
            o.matrix_world = M.Translation(s.mid + gap + jolt + out * .15 * (1 - math.exp(-8 * u)) + V((0, -.16 * u, .25 * u - g * .95 * fall * fall))) @ M.Rotation(w * (u * .9 + fall * 1.3), 4, ax) @ M.Translation(-s.mid) @ s.rest
        for o, v, ax, w, along in s.bits: o.hide_render = q < 0 or q > 1.3; k = (1 - math.exp(-4 * u)) / 4; o.matrix_world = M.Translation(s.mid + s.line * along + V((v.x * 1.5 * k, v.y * k - .02, v.z * 1.3 * k - .50 * u * u))) @ M.Rotation(w * u, 4, ax)
def trails(e, t, c):
    """The path of the blade in white paper: fat just behind the point, thin where it has been. The thin lines stay as two X's until the planes burst."""
    [bpy.data.objects.remove(o) for o in c.pop('cuts', [])]; c['cuts'] = []; k = (3 - .45) / 3; n = 60; end = 1 - P.ss(BURST - 1.5 / F, BURST + 2 / F, t)
    if end <= 0: return
    def ribbon(i, s0, s1, width, push=0, y=0):
        up, low = [], []
        for j in range(n + 1): s = s0 + (s1 - s0) * j / n; x = far(i, s); d = V((far(i, 1) - far(i, 0), 0, (arc(i, x + .01) - arc(i, x - .01)) / .02 * (far(i, 1) - far(i, 0)))).normalized(); no = V((-d.z, 0, d.x)); m = V((x, 0, arc(i, x))) + no * push; w = width(s, x); up.append(m + no * w); low.append(m - no * w)
        pts = [e + V((q.x * k, -.45 + y, -.045 + (q.z + .045) * k)) for q in up + low]; c['cuts'].append(sheets.sheet('cut', pts, [(j, j + 1, n + 2 + j, n + 1 + j) for j in range(n) if max((up[q] - low[q]).length for q in (j, j + 1)) > .0012], 'b_white', thick=.002))      # where it has no width there is no paper, or a hair-thin line would cross her shirt
    for i, (a, b) in enumerate(WHIP):
        s1 = gone_by(i, t)
        if s1 < .02: continue
        age = lambda s: t - when(i, s); tip = lambda s: min(1, (s1 - s) / .06 + .02) ** .7 * min(1, s / .05 + .02) ** .7 if s1 < 1 else (min(1, s / .05 + .02) * min(1, (1 - s) / .05 + .02)) ** .7
        ribbon(i, 0, s1, lambda s, x: tip(s) * end * (.046 * math.exp(-age(s) / .070) + .0095 * P.ss(.12, .36, abs(x))) + 1e-5, y=.004 * i)
        if t < b + 2.5 / F:      # two thin slivers beside it: speed
            for z, (p0, p1) in ((.072, (.50, .08)), (-.066, (.38, .16))): lo, hi = max(.03, s1 - p0), s1 - p1; hi > lo + .05 and ribbon(i, lo, hi, lambda s, x: .009 * P.ss(.28, .46, abs(far(i, s))) * (max(0, 1 - (2 * (s - lo) / (hi - lo) - 1) ** 2)) ** .6 * math.exp(-max(0, t - b) / .04) + 1e-5, z, .01)
def whip_draw(t, c):
    f = t * F; p, by, wake = body2(t); at = flow(ARM2, f); hw = flow(HANDWAY, f); grip = HOLD[0] - 2.5 / F <= t < HOLD[1] + 2.5 / F; held = HOLD[0] <= t < HOLD[1]
    p.arm['R'] = dict(at=V(at[:3]), aim=V(hw[:3]), back=V(hw[3:]), pole=V(at[3:]), shape='open' if 29 < f < 123 else 'rest'); D = her.solve(p); D = {k: M.Translation(by) @ m for k, m in D.items()}; her.her_at = by
    if 'hair' in c: her.hair = {b: [q.copy() for q in v] for b, v in c['hair'][round(f) % 168].items()}; her.swing(D, 1e-6)
    else: her.swing(D, None)
    her.arm.matrix_world = M(); her.put(D, [p.arm[s]['shape'] for s in 'RL']); e = D['head'] @ V((0, -.10, .745))
    w = 5.20 <= t < 5.78; near = 5.11 <= t < 5.87; tough = 1.14 < t < 4.3; happy = 4.5 <= t < 6.35; lid = 'wink' if w else 'winkhalf' if near else 'shut' if wake < .3 else 'half' if wake < .75 else 'soft'
    her.face('firm' if tough else 'smile', gaze=(2, 0) if 47 <= f < 62 else (-2, 0) if 66 <= f < 80 else (0, 0), lid=lid, brow='wink' if near else 'sly' if tough or happy else 'neutral', mouth='wink' if near else 'smile' if happy or 38 <= f < 46 else 'calm')
    chest = M(D['chest']); c3 = chest.to_3x3(); wrist = D['handR'] @ her.rest['handR'].translation; fore = D['foreR'].to_3x3() @ V((0, 0, -1)); eye = c.get('e', e); q = blade2(t, c3, wrist, eye); b = q.to_matrix() @ V((1, 0, 0))
    a = fore + c3 @ V((0, -1, 0)) * .30; a = (a - b * a.dot(b)).normalized(); palm = b.cross(a); h = wrist + a * .058; m = M.Translation(h) @ q.to_matrix().to_4x4() @ M.Translation((.085, 0, 0)); c['now'] = chest.inverted() @ m      # the handle lies across her palm
    if 'sword' in c:
        c['sword'].matrix_world = m if held else chest @ c['worn']; c['case'].matrix_world = chest @ c['worn']; [x.draw(t) for x in c['air']]; trails(eye, t, c); [bpy.data.objects.remove(o) for o in c.pop('fist', [])]
        for o in c['fingers']: o.hide_render = not grip
        if grip:      # her own hand is smaller than the handle and would vanish in it, so a folded fist closes round it
            [setattr(o, 'hide_render', True) for _, o in her.swaps['handR']]; u = palm; box = lambda o, x, y, z: [o + b * i * x + u * j * y + a * l * z for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]
            c['fist'] = [sheets.hull('fist', box(wrist - fore * .006, .019, .019, .010) + box(h - a * .026, .043, .024, .006), 'skin_lead'), sheets.hull('thumb', box(h - a * .024 + b * .044, .012, .012, .008) + box(h + a * .008 + b * .056 + u * .030, .010, .006, .010), 'skin_lead')]
    return e
def whip_set():
    sheets.MATS.setdefault('skin_lead', next(q.material for o in her.parts if o.type == 'MESH' for q in o.material_slots if q.material and q.material.name == 'skin_lead'))
    if RICH: SC.view_settings.exposure = -.42
    c = dict(hair=hair2()); whip_draw(38 / F, c); c['worn'] = c['now']; e = c['e'] = whip_draw(0, c); back(e, 'emerald', 'marigold', .255); wide_light(e, 62); area(e, 'sides', (0, -3.4, .9), (0, 0, 0), (4, .8), 75, (1, .96, .9)); c['case'] = group(scabbard); c['air'] = [Whipped(e, n, *a) for n, a in enumerate(AIR2)]; c['fingers'] = []
    def make():
        katana((0, 0, 0), (1, 0, 0), (0, 0, 1), 1.06, wide=.064, metal=('slate', 'silver')); ring = lambda x, k: [(x, .0275 * k * math.cos(2 * math.pi * (i + .5) / 8), .0350 * k * math.sin(2 * math.pi * (i + .5) / 8)) for i in range(8)]
        for i, x in enumerate((-.052, -.075, -.098, -.120)): c['fingers'].append(sheets.hull('finger', ring(x - .0098, .97) + ring(x, 1.08) + ring(x + .0098, .97), 'skin_lead', M.Translation((0, 0, 0))))
    c['sword'] = group(make); return c
def anim_cross2(t, c={}):
    if not c: c.update(whip_set())
    whip_draw(t, c); shake = sum((V((math.sin(150 * q), 0, math.cos(118 * q))) * k * math.exp(-15 * q) for h, k in ((WHIP[0][1], .007), (WHIP[1][1], .008), (BURST, .006)) for q in (t - h,) if q >= 0), V()); return c['e'] + shake, -.045

def banner_katana():
    """The still that goes with the moving banner (TVs show only this): both X's in the air, the planes just coming apart, her smirk."""
    c = {}; c.update(whip_set()); whip_draw(85 / F, c); [x.draw(BURST + .09 * abs(x.mid.x - c['e'].x) + 2.6 / F) for x in c['air']]; her.face('sly', gaze=(0, 0), lid='soft', brow='sly'); wide_shoot('banner_katana', c['e'], -.045, 11, 66)

PICTURES = {k: v for k, v in globals().items() if k.startswith(('dp_', 'banner_')) and k not in ('dp_light', 'dp_shoot', 'dp_scene', 'dp_pose')}
if __name__ == '__main__':
    for n in names:
        for o in list(bpy.data.objects):
            if o not in START and o.type != 'CAMERA': bpy.data.objects.remove(o)
        if ':' not in n: PICTURES[n](); continue
        n, span, fps = n.split(':'); a, b = (span.split('-') + [0])[:2]; which = [int(x) for x in span.split(',')] if ',' in span else range(int(a), int(b) + 1)      # a moving banner: anim_crowd:0-41:12 = pictures 0 to 41 at 12 a second
        for i in which: e, z = globals()[n](i / float(fps)); wide_shoot(f'{n}_{i:04d}', e, z, 2.8 if 'crowd' in n else 11, 66 if 'slice' in n or 'cross' in n else 99)
