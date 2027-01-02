"""The office and everything in it -> assets/papercut/room_*.blend, prop_*.blend.  blender -b --factory-startup -P things.py -- [name ...]
Pieces marked swap = 'group:name' are exchanged; pieces marked at = 40 appear once the report is 40% done."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from materials import *
import bmesh
from math import sin, cos, pi, radians as R
from mathutils import Vector as V, Matrix as M
from paper import sheet, hull, box, strip, cutout, finish
FONTS = f'{ROOT}/assets/fonts'
FACE = (V((0, 0, 0)), V((1, 0, 0)), V((0, 0, 1)), V((0, -1, 0)))         # a sheet that stands and faces -Y: origin, right, up, out
FLAT = (V((0, 0, 0)), V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1)))          # a sheet that lies on the desk
rect = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
disc = lambda x, y, r, n=12: [(x + r * cos(i * 2 * pi / n), y + r * sin(i * 2 * pi / n)) for i in range(n)]


def tag(ob, **kw):
    for k, v in kw.items(): ob[k] = v
    return ob


def words(text, x, y, size, mat, on=FACE, lift=.002, font='anton.ttf', align='CENTER', thick=.0012, fat=0):
    """Letters cut from paper. fat = wider all round by that much, for a dark edge behind them."""
    c = bpy.data.curves.new('words', 'FONT'); c.offset = fat; c.body = text; c.size = size; c.align_x = align; c.font = bpy.data.fonts.load(f'{FONTS}/{font}', check_existing=True); c.resolution_u = 3
    o = bpy.data.objects.new('words', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); bm = bmesh.new(); bm.from_mesh(me); at, r, u, n = on
    for l in list(bm.loops.layers.uv): bm.loops.layers.uv.remove(l)
    for v in bm.verts: v.co = at + r * (v.co.x + x) + u * (v.co.y + y) + n * lift
    return finish('words', bm, mat, thick, 1)


def handset(x, y, s, on, lift, down):
    a = 0 if down else 2.4; pts = [(-1, -.25), (-.95, .2), (-.5, .45), (0, .52), (.5, .45), (.95, .2), (1, -.25), (.55, -.35), (.45, .0), (-.45, .0), (-.55, -.35)]
    cutout('handset', [(x + s * (p * cos(a) - q * sin(a)), y + s * (p * sin(a) + q * cos(a))) for p, q in pts], on, lift, 'white', .001)


def room_office():
    n = 21; sheet('wall', [(-3 + i * .3, 1.45 + (.07 if i % 2 else 0), z) for i in range(n) for z in (-.6, 2.6)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'wall')
    sheet('floor', [(-4, -4, -.47), (4, -4, -.47), (4, 4, -.47), (-4, 4, -.47)], [(0, 1, 2, 3)], 'floor')
    x0, x1, z0, z1 = .06, .74, .50, 1.42; at = (V((0, 1.43, 0)), *FACE[1:])
    for t in ('morning', 'afternoon', 'dusk'):
        tag(cutout('sky', rect(x0, z0, x1, z1), at, 0, f'sky_{t}', .004), swap=f'sky:{t}')
        c = dict(morning='white', afternoon='white', dusk='pot')[t]
        for x, z, w in ((x0 + .16, z1 - .22, .20), (x1 - .18, z1 - .36, .24)): tag(cutout('cloud', [(x - w/2, z), (x - w*.3, z + .04), (x, z + .055), (x + w*.32, z + .035), (x + w/2, z)], at, .008, c, .003), swap=f'sky:{t}')
    for i, (x, w, h) in enumerate(((.06, .11, .26), (.17, .09, .38), (.26, .13, .22), (.39, .10, .33), (.49, .12, .44), (.61, .13, .28))): cutout('building', rect(x, z0, x + w, z0 + h), at, .014 + .004 * (i % 2), 'city', .003)
    for r in (rect(x0 - .04, z0 - .04, x0, z1 + .04), rect(x1, z0 - .04, x1 + .04, z1 + .04), rect(x0, z1, x1, z1 + .04), rect(x0 - .06, z0 - .05, x1 + .06, z0), rect((x0+x1)/2 - .014, z0, (x0+x1)/2 + .014, z1), rect(x0, 1.10, x1, 1.126)):
        cutout('window frame', r, at, .022, 'white', .022)
    P = M.Translation((-.40, .95, -.36)); hull('pot', [(r * cos(a), r * sin(a), z) for r, z in ((.13, .55), (.17, .86)) for a in [i * pi / 3 for i in range(6)]], 'pot', P)
    hull('plant stand', [(x * .13, y * .13, z) for x in (-1, 1) for y in (-1, 1) for z in (-.11, .55)], 'stool', P); rnd = random.Random(3)
    for i in range(13):
        a = i * 2.4; l = rnd.uniform(.38, .62); t = rnd.uniform(.25, .85); d = V((cos(a), sin(a), 0))
        strip('leaf', [P @ (V((0, 0, .84)) + d * l * t * s ** 1.5 + V((0, 0, l * (s - .35 * t * s * s)))) for s in (0, .3, .65, 1)], [V((0, 0, 1)) - d * .4] * 4, (.02, .10, .11, .004), 'leaf', -.22)


def prop_desk():
    """Desk and stool; the seat is at the origin, the desk top at .27."""
    box('desk top', (-.27, -.86, .242), (.95, -.27, .27), 'desk')
    for x, y in ((-.22, -.80), (.88, -.80), (.88, -.33)): box('leg', (x - .02, y - .02, -.47), (x + .02, y + .02, .242), 'desk')
    hull('stool', [(x * s, y * s, z) for x in (-.21, .21) for y in (-.19, .19) for z, s in ((-.035, 1), (-.47, .82))], 'stool')
    for i, (m, a) in enumerate((('white', 4), ('note', -7), ('white', 10))): box('notes', (-.06, -.08, i * .008), (.06, .08, i * .008 + .006), m, M.Translation((.42, -.44, .27)) @ M.Rotation(R(a), 4, 'Z'))


def prop_laptop():
    box('base', (-.165, -.115, .001), (.165, .115, .014), 'laptop')
    for r in range(4):
        for k in range(10): x, y = -.139 + k * .0282, .010 - r * .023; box('key', (x, y, .014), (x + .0245, y + .019, .0168), 'keys')
    box('touch pad', (-.045, .040, .014), (.045, .098, .0148), 'faint')
    S = M.Translation((0, -.115, .012)) @ M.Rotation(R(17), 4, 'X')
    box('lid', (-.165, -.008, 0), (.165, 0, .215), 'laptop', S); sheet('screen', [(-.152, .002, .012), (.152, .002, .012), (.152, .002, .203), (-.152, .002, .203)], [(0, 1, 2, 3)], 'report', S, .002)
    hull('mark', [S @ V((.016 * cos(i * pi / 3), y, .108 + .016 * sin(i * pi / 3))) for i in range(6) for y in (-.008, -.0105)], 'white')


def prop_cup_tea():
    """A folded cup and saucer. steam: three strips to swap; none = cold."""
    ring = lambda r, z, n=8: [(r * cos(a * 2 * pi / n), r * sin(a * 2 * pi / n), z) for a in range(n)]
    tag(hull('saucer', ring(.030, .001) + ring(.062, .010), 'cup'), swap='saucer:on'); o = .0045
    lo, hi, i_lo, i_hi = ring(.024, .009), ring(.042, .070), ring(.024 - o, .012), ring(.042 - o, .070); q = lambda a, b: [(a + k, a + (k + 1) % 8, b + (k + 1) % 8, b + k) for k in range(8)]
    sheet('cup', lo + hi + i_lo + i_hi, [tuple(range(8)), tuple(range(16, 24))] + q(0, 8) + q(8, 24) + q(16, 24), 'cup')
    band = lambda z: .024 + (z - .009) / .061 * .018 + .0006
    sheet('band', ring(band(.054), .054) + ring(band(.060), .060), q(0, 8), 'red', thick=.0008)
    sheet('tea', ring(.0345, .060), [tuple(range(8))], 'chai', thick=.001)
    strip('handle', [V(p) for p in ((.036, 0, .058), (.060, 0, .058), (.064, 0, .038), (.032, 0, .024))], [V((.3, 0, 1)), V((1, 0, 1)), V((1, 0, -.5)), V((0, 0, -1))], [.012] * 4, 'cup', .12, .004)
    for k in range(3):
        for j, x in enumerate((-.012, .012)):
            s = 1 if (j + k) % 2 else -1; h = (0, .018, .036, .054, .070)
            tag(strip('steam', [V((x + s * .008 * sin(i * 1.6 + k * 1.1), .004 * j, .066 + z)) for i, z in enumerate(h)], [V((s * .5, -1, 0)), V((-s * .5, -1, 0))] * 2 + [V((0, -1, 0))], [.003, .009, .011, .008, .001], 'steam', .1, .0008), swap=f'steam:{k}')


def prop_phone():
    """Lying on the desk, top away from her. screen: off, or a time with the call."""
    box('phone', (-.036, -.076, 0), (.036, .076, .008), 'phone'); at = (V((0, 0, .008)), *FLAT[1:])
    tag(cutout('screen', rect(-.032, -.071, .032, .071), at, .0002, 'report', .0008), swap='call:off'); tag(cutout('screen', rect(-.032, -.071, .032, .071), at, .0002, 'blue', .0008), swap='call:on')
    was = set(bpy.data.objects)
    cutout('ring', disc(0, .004, .0215, 16), at, .0012, 'white', .0008); cutout('ring in', disc(0, .004, .0190, 16), at, .0022, 'call_colleague', .0006)
    cutout('hair', [(-.0125, -.0060), (-.0135, .006), (-.009, .0155), (0, .0185), (.009, .0155), (.0135, .006), (.0125, -.0060)], at, .003, 'brown_hair', .0008)
    cutout('shirt', [(-.0125, -.0100), (-.006, -.0045), (.006, -.0045), (.0125, -.0100), (.006, -.0135), (-.006, -.0135)], at, .004, 'mustard', .0008)
    cutout('face', [(-.0075, .008), (-.004, .0125), (.004, .0125), (.0075, .008), (.0070, .001), (.0025, -.0045), (-.0025, -.0045), (-.0070, .001)], at, .005, 'skin_colleague', .0008)
    for e in (-1, 1): cutout('eye', disc(e * .0032, .0040, .0009, 6), at, .006, 'black', .0004)
    cutout('smile', [(-.0022, .0002), (0, -.0010), (.0022, .0002), (0, -.0002)], at, .006, 'lip', .0004)
    for x, c, d in ((-.016, 'red', 1), (.016, 'green', 0)): cutout('button', disc(x, -.047, .0095), at, .0012, c, .0012); handset(x, -.047, .0056, at, .0026, d)
    for o in set(bpy.data.objects) - was: o['swap'] = 'call:on'
    for t in ('10:00', '4:00'): tag(words(t, 0, .042, .021, 'white', at, .0012, thick=.0006), swap=f'time:{t}')


def prop_report():
    """Her work, as one tall sheet: .60 wide, .80 high, standing on the origin."""
    w, h = .30, .80; box('sheet', (-w, 0, 0), (w, .008, h), 'report'); cutout('top bar', rect(-w, h - .042, w, h), FACE, .0005, 'faint', .002)
    for i, c in enumerate(('red', 'orange', 'green')): cutout('dot', disc(-w + .030 + i * .024, h - .021, .0075, 8), FACE, .0028, c, .001)
    words('My report', -w + .035, h - .105, .052, 'ink', font='cg700.ttf', align='LEFT')
    for p in range(20, 101, 10): tag(words(f'{p}%', w - .035, h - .110, .070, 'green' if p == 100 else 'orange', align='RIGHT'), swap=f'pct:{p}')
    L, S = -w + .035, 2 * w - .07; cutout('track', rect(L, h - .148, L + S, h - .128), FACE, .0005, 'faint', .0015)
    for k in range(10):
        r = rect(L + S * k / 10, h - .148, L + S * (k + 1) / 10 - .003, h - .128); tag(cutout('bar', r, FACE, .0022, 'orange', .002), at=10 * k + 10, until=100); tag(cutout('bar', r, FACE, .0022, 'green', .002), at=100)
    rnd = random.Random(4)
    def lines(z, n, first, step):
        for i in range(n):
            x = L + S * rnd.uniform(.72, .98); r = rect(L, z - i * .030, x, z - i * .030 + .012); cutout('line', r, FACE, .0005, 'faint', .0012); tag(cutout('line', r, FACE, .0018, 'ink', .0015), at=first + step * i)
    lines(h - .200, 4, 20, 10)
    cutout('axis', rect(L, .285, L + S, .289), FACE, .0005, 'ink', .001)
    for k, (z, c) in enumerate(zip((.08, .125, .10, .16, .135, .19), ('blue', 'orange', 'blue', 'orange', 'blue', 'green'))):
        r = rect(L + .010 + k * .088, .289, L + .068 + k * .088, .289 + z); cutout('column', r, FACE, .0005, 'faint', .001); tag(cutout('column', r, FACE, .0016, c, .004), at=30 + k * 11)
    lines(.235, 6, 50, 8)


def prop_call_card():
    """A frame and a wall, with room between them for one person (bust), who sits at the origin. Open at the sides to let the light in. wall: whose room it is."""
    w, z0, z1, f, back = .272, .362, .955, .026, .19; y = -.215
    for n in ('colleague', 'manager', 'lead'): tag(box('back', (-w - f, back, z0 - f - .035), (w + f, back + .01, z1 + f), 'wall' if n == 'lead' else f'call_{n}'), swap=f'wall:{n}')
    for lo, hi in (((-w - f, y, z0 - f), (-w, y + .03, z1 + f)), ((w, y, z0 - f), (w + f, y + .03, z1 + f)), ((-w, y, z1), (w, y + .03, z1 + f)), ((-w, y, z0 - f), (w, y + .03, z0))): box('frame', lo, hi, 'white')
    at = (V((0, y, 0)), *FACE[1:]); c = tag(cutout('hang up', disc(w - .030, z1 - .032, .040, 12), at, .002, 'red', .006), button=1); handset(w - .030, z1 - .032, .024, at, .010, 1)


def prop_call_card_v2():
    """prop_call_card as a dark screen, with a bar on top: microphone, camera, hang up."""
    w, z0, z1, f, back, bar = .272, .362, .955, .022, .19, .092; y = -.215; top = z1 + bar
    for n in ('colleague', 'manager', 'lead'): tag(box('back', (-w - f, back, z0 - f - .035), (w + f, back + .01, top + f), 'wall' if n == 'lead' else f'call_{n}'), swap=f'wall:{n}')
    for lo, hi in (((-w - f, y, z0 - f), (-w, y + .03, top + f)), ((w, y, z0 - f), (w + f, y + .03, top + f)), ((-w, y, z1), (w, y + .03, top + f)), ((-w, y, z0 - f), (w, y + .03, z0))): box('frame', lo, hi, 'phone')
    at, z = (V((0, y, 0)), *FACE[1:]), z1 + bar / 2 + .004; put = lambda name, pts, lift, mat, thick=.001: tag(cutout(name, pts, at, lift, mat, thick), button=1)
    a, b, c, r = -.116, -.042, .032, .029                     # a little left of the middle, so the picture's edge doesn't cut the red one
    for x, mat in ((a, 'keys'), (b, 'keys'), (c, 'hang_up')): put('round', disc(x, z, r, 16), .002, mat, .005)
    put('mic', [(a + p, z + q) for p, q in ((-.007, -.003), (-.005, -.008), (.005, -.008), (.007, -.003), (.007, .015), (.004, .019), (-.004, .019), (-.007, .015))], .008, 'white'); put('stand', rect(a - .002, z - .020, a + .002, z - .009), .008, 'white'); put('foot', rect(a - .009, z - .022, a + .009, z - .018), .008, 'white')
    put('camera', rect(b - .017, z - .011, b + .006, z + .011), .008, 'white'); put('lens', [(b + .008, z - .003), (b + .018, z - .010), (b + .018, z + .010), (b + .008, z + .003)], .008, 'white')
    handset(c, z, .020, at, .008, 1)


def room_cafe():
    """A quiet corner: panelled wall, window on the left, a shelf of cups and jars, a hanging lamp."""
    n = 25; sheet('wall', [(-3 + i * .25, 1.45 + (.05 if i % 2 else 0), z) for i in range(n) for z in (-.6, 2.6)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'cafe_wall')
    sheet('floor', [(-4, -4, -.47), (4, -4, -.47), (4, 4, -.47), (-4, 4, -.47)], [(0, 1, 2, 3)], 'floor'); at = (V((0, 1.43, 0)), *FACE[1:])
    for i in range(20): cutout('panel', rect(-2 + i * .2, -.47, -1.808 + i * .2, .46), at, .004 + .004 * (i % 2), 'cafe_low', .008)
    cutout('rail', rect(-2, .46, 2, .50), at, .016, 'wood', .02)
    x0, x1, z0, z1 = -.92, -.36, .62, 1.50; cutout('sky', rect(x0, z0, x1, z1), at, .002, 'sky_afternoon', .004)
    for i, (x, w, h) in enumerate(((0, .13, .22), (.12, .10, .36), (.21, .14, .18), (.34, .10, .30), (.43, .13, .24))): cutout('building', rect(x0 + x, z0, x0 + x + w, z0 + h), at, .008 + .004 * (i % 2), 'city', .003)
    for r in (rect(x0 - .04, z0 - .04, x0, z1 + .04), rect(x1, z0 - .04, x1 + .04, z1 + .04), rect(x0, z1, x1, z1 + .04), rect(x0 - .05, z0 - .05, x1 + .05, z0), rect((x0 + x1) / 2 - .012, z0, (x0 + x1) / 2 + .012, z1)): cutout('window frame', r, at, .020, 'white', .020)
    box('shelf', (.34, 1.24, .98), (1.0, 1.42, 1.005), 'wood')
    for i, (x, m, r, h) in enumerate(((.42, 'pot', .042, .13), (.54, 'note', .034, .10), (.64, 'cup', .036, .07), (.74, 'leaf', .040, .14), (.86, 'cup', .036, .07), (.94, 'pot', .034, .11))): hull('jar', [(x + r * k * cos(a * pi / 3), 1.33 + r * k * sin(a * pi / 3), z) for z, k in ((1.005, .8), (1.005 + h, 1)) for a in range(6)], m)
    hull('lamp', [(.62 + r * cos(a * pi / 4), .95 + r * sin(a * pi / 4), z) for r, z in ((.17, 1.40), (.05, 1.56)) for a in range(8)], 'cafe_low'); box('cord', (.617, .947, 1.55), (.623, .953, 2.6), 'black')


def prop_table():
    """A small cafe table; its top is at 0, so it can stand at any height."""
    ring = lambda r, z, n=12: [(r * 1.5 * cos(i * 2 * pi / n), r * .72 * sin(i * 2 * pi / n), z) for i in range(n)]
    hull('top', ring(.40, 0) + ring(.40, -.020) , 'wood'); hull('leg', ring(.035, -.02, 6) + ring(.05, -.80, 6), 'black')


def prop_clock():
    """Wall clock, .30 across, centred on the origin. The hands point to 12; turn one by its angle with rotation about Y."""
    for name, r, lift, m in (('rim', .150, 0, 'wood'), ('dial', .130, .006, 'white')): cutout(name, disc(0, 0, r, 24), FACE, lift, m, .006)
    for i in range(12):
        a, big = i * pi / 6, i % 3 == 0; w, l = (.007, .030) if big else (.0035, .017); u, s = V((sin(a), cos(a))), V((cos(a), -sin(a)))
        cutout('mark', [tuple(u * q + s * p) for p, q in ((-w, .120 - l), (w, .120 - l), (w, .120), (-w, .120))], FACE, .013, 'black', .001)
    for name, w, l, tail, lift, m in (('hour', .0085, .070, .016, .016, 'black'), ('minute', .0062, .104, .018, .021, 'black'), ('second', .0030, .112, .028, .026, 'red')):
        tag(cutout(name, [(-w, -tail), (w, -tail), (w * .6, l), (-w * .6, l)], FACE, lift, m, .0025), hand=name)
    cutout('pin', disc(0, 0, .010, 8), FACE, .031, 'red', .002)


def prop_envelope():
    """An envelope of money, standing on its long edge and facing us. money: fat, half, thin (one note left) or none (limp)."""
    w, h = .105, .120
    for n, d in (('fat', .034), ('half', .018), ('thin', .018), ('none', .004)):
        s = lambda ob: tag(ob, swap=f'money:{n}'); b = d if n != 'none' else .002
        s(sheet('front', [(-w, 0, 0), (w, 0, 0), (w, 0, h), (-w, 0, h), (0, -b, h * .5)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'envelope', thick=.0018)); s(sheet('back', [(-w, .006, 0), (w, .006, 0), (w, .006 + b * .5, h), (-w, .006 + b * .5, h)], [(0, 1, 2, 3)], 'envelope', thick=.0018))
        s(sheet('flap', [(-w, .008 + b * .5, h), (w, .008 + b * .5, h), (0, .022 + b, h + (.062 if n != 'none' else .030))], [(0, 1, 2)], 'envelope', thick=.0018))
        if n == 'thin': s(cutout('note', rect(-.052, .02, .040, h + .010), (V((0, .002, 0)), *FACE[1:]), 0, 'money', .0012))
        for i in range(dict(fat=5, half=2, thin=0, none=0)[n]): s(cutout('note', rect(-.086 + i * .005, .02, .078 + i * .004, h + .024 + .007 * (i % 3)), (V((0, .001 + i * .004, 0)), *FACE[1:]), 0, 'money', .0012))


def prop_notes():
    """A small fan of notes, held at the origin."""
    for i in range(4):
        a = R(-24 + i * 14); at = (V((0, .002 * i, 0)), V((cos(a), 0, sin(a))), V((-sin(a), 0, cos(a))), V((0, -1, 0)))
        cutout('note', rect(-.032, -.01, .032, .125), at, 0, 'money', .0012); cutout('panel', rect(-.020, .025, .020, .090), at, .0014, 'white', .0008); words('500', 0, .046, .026, 'ink', at, .0026, 'anton.ttf', thick=.0006)


def folded(mat, icon, toy):
    """One slip of paper in four steps, all centred on the origin. fold: 0 = open with its picture, 1 and 2 = half folded, 3 = the toy."""
    w, h = .056, .070; was = set(bpy.data.objects)
    def step(k, make):
        make(); new = [o for o in bpy.data.objects if o not in was]; was.update(new)
        for o in new: o['swap'] = f'fold:{k}'
    step(0, lambda: (cutout('slip', rect(-w, -h, w, h), FACE, 0, mat, .0016), icon()))
    step(1, lambda: sheet('half', [(-w, 0, -h * .5), (w, 0, -h * .5), (w, -.004, h * .5), (-w, -.004, h * .5), (w, -.030, -h * .30), (-w, -.030, -h * .30)], [(0, 1, 2, 3), (3, 2, 4, 5)], mat, thick=.0016))
    step(2, lambda: sheet('point', [(-w, 0, -h * .5), (w, 0, -h * .5), (0, -.004, h * .55), (0, -.018, -h * .5)], [(0, 3, 2), (3, 1, 2)], mat, thick=.0016))
    step(3, toy)


def prop_slip_boat():
    def icon():                                           # a phone, crossed out
        cutout('phone', rect(-.024, -.044, .024, .044), FACE, .002, 'black', .001); cutout('screen', rect(-.019, -.032, .019, .034), FACE, .0032, 'white', .0008)
        for e in (-1, 1): cutout('cross', [(-.046, -e * .050), (-.036, -e * .057), (.046, e * .050), (.036, e * .057)][::e], FACE, .005 + .001 * e, 'red', .0012)
    def toy():
        L, S, C = .090, .048, -.006; v = [(-L, 0, .020), (L, 0, .020), (-S, 0, -.045), (S, 0, -.045), (0, -.034, C), (0, .034, C), (0, 0, .072), (-.044, 0, C), (.044, 0, C)]
        sheet('boat', v, [(0, 2, 4), (2, 3, 4), (3, 1, 4), (0, 5, 2), (2, 5, 3), (3, 5, 1), (7, 8, 6)], 'blue', thick=.0018)
    folded('blue', icon, toy)


def prop_slip_plane():
    def icon():                                           # a page of a calendar
        cutout('page', rect(-.040, -.044, .040, .040), FACE, .002, 'white', .001); cutout('top', rect(-.040, .020, .040, .046), FACE, .0032, 'red', .001)
        for i in range(3):
            for j in range(2): cutout('day', rect(-.030 + i * .023, -.034 + j * .024, -.016 + i * .023, -.018 + j * .024), FACE, .0032, 'red' if (i, j) == (2, 0) else 'black', .001)
    def toy(): sheet('plane', [(.095, 0, .012), (-.070, -.062, .030), (-.070, -.006, .022), (-.070, .006, .022), (-.070, .062, .030), (-.070, 0, -.040)], [(0, 1, 2), (0, 2, 5), (0, 5, 3), (0, 3, 4)], 'note', thick=.0018)
    folded('note', icon, toy)


def prop_slip_flower():
    def toy():
        for i in range(6):
            a = i * pi / 3; d, s = V((sin(a), 0, cos(a))), V((cos(a), 0, -sin(a))); c = V((0, 0, .018))
            sheet('petal', [c, c + d * .034 + s * .021 + V((0, -.012, 0)), c + d * .064 + V((0, -.004, 0)), c + d * .034 - s * .021 + V((0, -.012, 0)), c + d * .034 + V((0, .004, 0))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'pot', thick=.0016)
        cutout('heart', disc(0, .018, .015, 8), FACE, .014, 'note', .003); strip('stem', [V((0, .004, .010)), V((.004, .004, -.04)), V((0, .004, -.085))], [V((0, -1, 0))] * 3, [.007] * 3, 'leaf')
    folded('pot', lambda: words('5', 0, -.052, .150, 'black', FACE, .002), toy)


def room_home():
    """Meera's bedroom seen from the terrace: the doorway is at y = 0, from x = -.58 to .175, and the room is behind it. The door is prop_door."""
    a, b, top, low, y1 = -.58, .175, 1.38, -.75, 2.6
    for x0, x1, z0, z1 in ((-3, a - .05, low, 2.4), (b + .05, 3, low, 2.4), (a - .05, b + .05, top + .05, 2.4)): box('outer wall', (x0, -.02, z0), (x1, .10, z1), 'cafe_wall')
    for x0, x1, z0, z1 in ((a - .06, a, low, top + .06), (b, b + .06, low, top + .06), (a, b, top, top + .06)): box('door frame', (x0, -.045, z0), (x1, .11, z1), 'wood')
    n = 17; sheet('room wall', [(-2.4 + i * .3, y1 + (.06 if i % 2 else 0), z) for i in range(n) for z in (low, 2.4)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'wall')
    sheet('floor', [(-4, -4, low), (4, -4, low), (4, 4, low), (-4, 4, low)], [(0, 1, 2, 3)], 'floor')
    box('cupboard', (-.10, 2.05, low), (.72, 2.5, 1.12), 'laptop')                       # the steel cupboard she presents to
    for x in (-.075, .325): box('cupboard door', (x, 2.03, low + .06), (x + .37, 2.05, 1.07), 'laptop')
    for x in (.270, .335): box('handle', (x, 2.005, .16), (x + .015, 2.03, .34), 'keys')


def prop_door():
    """Hinged at the origin, .75 wide along +x when shut, opening towards +y. Turn it about Z."""
    w, lo, hi, d = .75, -.74, 1.37, .035; box('leaf', (0, 0, lo), (w, d, hi), 'blue')
    for y, s in ((-.008, 0), (d, 1)):
        for z0, z1 in ((-.62, .10), (.24, 1.25)): box('panel', (.11, y, z0), (w - .11, y + .008, z1), 'blue')
    box('bolt', (w - .075, -.020, .155), (w - .045, 0, .205), 'laptop')


def prop_pages():
    """Her notes: a few loose pages, .15 x .21, standing on the origin and facing us."""
    rnd = random.Random(6)
    for i in range(3):
        a = R(-5 + i * 5); at = (V((0, .004 * i, 0)), V((cos(a), 0, sin(a))), V((-sin(a), 0, cos(a))), V((0, -1, 0))); cutout('page', rect(-.075, 0, .075, .21), at, 0, 'white', .0012)
        if i: continue
        for k in range(8): cutout('line', rect(-.058, .176 - k * .021, rnd.uniform(.015, .058), .181 - k * .021), at, .0016, 'faint', .0006)


def room_terrace():
    """The terrace opposite her door, in the afternoon: a low bench at the origin's height, the parapet, plants and the houses beyond."""
    sheet('floor', [(-4, -4, -.47), (4, -4, -.47), (4, 4, -.47), (-4, 4, -.47)], [(0, 1, 2, 3)], 'floor')
    box('bench', (-1.3, -.24, -.06), (1.3, .24, -.012), 'wood'); [box('bench leg', (x - .03, -.18, -.47), (x + .03, .18, -.06), 'wood') for x in (-1.1, 1.1)]
    box('parapet', (-4, 1.0, -.47), (4, 1.14, .50), 'cafe_wall'); box('coping', (-4, .97, .50), (4, 1.17, .54), 'cafe_low')
    at = (V((0, 4.0, 0)), *FACE[1:]); cutout('sky', rect(-5, -1, 5, 5), at, 0, 'sky_afternoon', .004)
    for i, (x, w, h) in enumerate(((-1.9, .6, 1.05), (-1.25, .5, 1.45), (-.70, .62, .95), (-.02, .46, 1.30), (.50, .60, 1.0), (1.15, .5, 1.5), (1.7, .7, 1.1))):
        cutout('house', rect(x, -1, x + w, h), at, .10 + .06 * (i % 2), 'city', .01)
        for k in range(4): cutout('window', rect(x + .10 + .22 * (k % 2), h - .30 - .30 * (k // 2), x + .20 + .22 * (k % 2), h - .15 - .30 * (k // 2)), at, .12 + .06 * (i % 2), 'cup', .004)
    rnd = random.Random(4)
    for x in (-.62, .60):
        P = M.Translation((x, 1.07, .54)); hull('pot', [P @ V((r * cos(a * pi / 3), r * sin(a * pi / 3), z)) for r, z in ((.060, 0), (.085, .13)) for a in range(6)], 'pot')
        for i in range(9):
            a = i * 2.4; l = rnd.uniform(.16, .26); d = V((cos(a), sin(a), 0)); strip('leaf', [P @ (V((0, 0, .12)) + d * l * .6 * q ** 1.5 + V((0, 0, l * q))) for q in (0, .35, .7, 1)], [V((0, 0, 1)) - d * .4] * 4, (.014, .06, .06, .004), 'leaf', -.22)


def prop_peas():
    """A wide steel plate, .36 across, with pea pods and shelled peas. Stands on the origin."""
    ring = lambda r, z, n=16: [(r * cos(a * 2 * pi / n), r * sin(a * 2 * pi / n), z) for a in range(n)]; n = 16; rnd = random.Random(9)
    sheet('plate', ring(.14, 0) + ring(.18, .032), [tuple(range(n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'laptop', thick=.003)
    for i in range(16): a, r = rnd.uniform(0, 6.3), rnd.uniform(.02, .10); pod(M.Translation((r * cos(a) + .03, r * sin(a), .012 + .004 * i)) @ M.Rotation(rnd.uniform(0, 6.3), 4, 'Z') @ M.Rotation(R(rnd.uniform(-14, 14)), 4, 'Y'))
    for i in range(26): a, r = rnd.uniform(0, 6.3), rnd.uniform(0, .045); c = V((r * cos(a) - .10, r * sin(a) - .04, .014 + rnd.uniform(0, .022))); hull('pea', [c + V(d) * .0085 for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (.6, .6, .5), (-.6, .6, .5), (.6, -.6, .5), (-.6, -.6, .5))], 'green')


def pod(at=M()): strip('pod', [at @ V((x, 0, z)) for x, z in ((-.045, .004), (-.02, 0), (.02, 0), (.045, .004))], [at.to_3x3() @ V((0, 0, 1))] * 4, [.004, .019, .019, .004], 'green', .30, .004)
def prop_pod(): pod()


def prop_cupboard():
    """The steel cupboard in her room, facing us. Its base is at 0, 1.75 high."""
    box('body', (-.46, .02, 0), (.46, .50, 1.75), 'laptop'); at = (V((0, .02, 0)), *FACE[1:])
    for x in (-.45, .005): box('leaf', (x, 0, .05), (x + .445, .02, 1.71), 'laptop')
    for x in (-.40, .055):
        for z in (.12, .98): cutout('panel', rect(x, z, x + .345, z + .64), at, .026, 'laptop', .006)
    for x in (-.045, .025): box('handle', (x, -.035, .80), (x + .020, 0, .98), 'keys')


def room_bedroom():
    """Inside Meera's room: pleated wall, a window with a curtain, the end of her bed and a study shelf. The floor is .75 below 0, like room_home."""
    low, y1, n = -.75, 1.5, 17; sheet('wall', [(-2.4 + i * .3, y1 + (.06 if i % 2 else 0), z) for i in range(n) for z in (low, 2.4)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'wall')
    sheet('floor', [(-4, -4, low), (4, -4, low), (4, 4, low), (-4, 4, low)], [(0, 1, 2, 3)], 'floor'); at = (V((0, 1.48, 0)), *FACE[1:]); x0, x1, z0, z1 = -.95, -.35, .35, 1.25
    cutout('sky', rect(x0, z0, x1, z1), at, 0, 'sky_afternoon', .004)
    for r in (rect(x0 - .04, z0 - .04, x0, z1 + .04), rect(x1, z0 - .04, x1 + .04, z1 + .04), rect(x0, z1, x1, z1 + .04), rect(x0, z0 - .04, x1, z0), rect(-.66, z0, -.64, z1)): cutout('window frame', r, at, .02, 'white', .02)
    k = 9; sheet('curtain', [(x0 - .12 + i * .035, 1.40 - (.03 if i % 2 else 0), z) for i in range(k) for z in (.18, 1.36)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(k - 1)], 'pot', thick=.003)
    box('shelf', (.62, 1.24, .72), (1.5, 1.46, .75), 'wood')
    for i, (m, h) in enumerate((('blue', .22), ('note', .19), ('cafe_low', .24), ('leaf', .20), ('faint', .23))): box('book', (.68 + i * .055, 1.28, .75), (.725 + i * .055, 1.42, .75 + h), m)


def room_hall():
    """The college hall seen from the seats: a stage wall, a slide screen (slide: 1 or 2) and a lectern on the right. Standing people have their hips at 0."""
    low, y1, n = -.95, 1.6, 21; sheet('wall', [(-3 + i * .3, y1 + (.05 if i % 2 else 0), z) for i in range(n) for z in (low, 2.6)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'cafe_wall')
    sheet('floor', [(-5, -8, low), (5, -8, low), (5, 4, low), (-5, 4, low)], [(0, 1, 2, 3)], 'wood'); at = (V((0, 1.55, 0)), *FACE[1:])
    cutout('wainscot', rect(-3, low, 3, .12), at, 0, 'cafe_low', .02)
    cutout('screen edge', rect(-1.20, .42, .98, 1.66), at, .01, 'trousers', .02); cutout('screen', rect(-1.16, .46, .94, 1.62), at, .034, 'white', .004)
    def slide(k, make):
        was = set(bpy.data.objects); make(); [tag(o, swap=f'slide:{k}') for o in bpy.data.objects if o not in was]
    def tap():                                            # slide 1: a dry tap over an empty bucket
        words('OUR STREET, EVERY SUMMER', -.11, 1.46, .085, 'faint', at, .04); c = -.75
        for r in (rect(c - .10, 1.18, c + .22, 1.26), rect(c - .10, 1.06, c - .03, 1.20), rect(c + .02, 1.26, c + .06, 1.33), rect(c - .03, 1.33, c + .11, 1.355)): cutout('tap', r, at, .042, 'keys', .004)
        cutout('drop', [(c - .065, 1.02), (c - .042, .965), (c - .065, .94), (c - .088, .965)], at, .042, 'blue', .003); cutout('bucket', [(c - .20, .56), (c + .07, .56), (c + .11, .80), (c - .24, .80)], at, .042, 'blue', .004)
        for i, h in enumerate((.52, .40, .27, .12)): cutout('bar', rect(.05 + i * .20, .58, .19 + i * .20, .58 + h), at, .042, 'blue', .004)
    def rain():                                           # slide 2: a roof, rain and a full tank
        words('WHAT WE TRIED', -.11, 1.46, .085, 'faint', at, .04); cutout('roof', [(-.95, .98), (-.15, .98), (-.55, 1.30)], at, .042, 'cafe_low', .004); cutout('house', rect(-.85, .56, -.25, .98), at, .040, 'note', .004); cutout('tank', rect(.20, .56, .66, 1.02), at, .042, 'green', .004); cutout('water', rect(.24, .60, .62, .92), at, .047, 'blue', .003)
        cutout('pipe', [(-.17, .96), (.20, .92), (.20, .88), (-.17, .92)], at, .044, 'keys', .003)
        for i in range(9): x, z = -.95 + i * .19, 1.36 - .05 * (i % 2); cutout('rain', [(x, z), (x + .012, z - .045), (x, z - .06), (x - .012, z - .045)], at, .043, 'blue', .003)
    slide(1, tap); slide(2, rain)


def prop_lectern():
    """A wooden lectern; its top is at 0, tilted towards the speaker behind it."""
    hull('top', [(x, y, z) for x, y, z in ((-.24, -.15, -.03), (.24, -.15, -.03), (-.24, .15, -.05), (.24, .15, -.05), (-.24, -.15, .04), (.24, -.15, .04), (-.24, .15, 0), (.24, .15, 0))], 'wood'); box('front', (-.20, -.12, -1.0), (.20, .10, -.03), 'wood'); box('panel', (-.15, -.13, -.60), (.15, -.12, -.12), 'cafe_low')


def room_seats():
    """The hall seen from the stage: the back wall, a door, and stepped rows of chair backs. Row k is at y = -k * .62, its seats at z = k * .13. People are placed by the episode."""
    low, n = -.47, 27; sheet('back wall', [(-4 + i * .3, -4.9 - (.05 if i % 2 else 0), z) for i in range(n) for z in (low, 3.4)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n - 1)], 'cafe_wall')
    box('wainscot', (-4, -4.86, low), (4, -4.80, 1.2), 'cafe_low'); sheet('floor', [(-5, -5, low), (5, -5, low), (5, 5, low), (-5, 5, low)], [(0, 1, 2, 3)], 'floor')
    for k in range(6):
        y, z = -k * .62, k * .13
        if k: box('step', (-4, y - .40, low), (4, y + .22, z + low), 'floor')
        for i in range(8): x = (i - 3.5) * .56; box('chair back', (x - .20, y - .20, z + .10), (x + .20, y - .17, z + .44), 'blue')


def prop_eye():
    """A huge cut-paper eye, 1 across, centred on the origin and facing us. Move its middle with the parts tagged iris."""
    up = lambda k, n=9: [(-.5 + i / (n - 1), k * (1 - (2 * i / (n - 1) - 1) ** 2)) for i in range(n)]; lids = up(-.24)[::1] + up(.27)[::-1][1:-1]
    cutout('white', lids, FACE, 0, 'white', .012)
    for r, l, m in ((.205, .016, 'iris'), (.110, .030, 'black')): tag(cutout('iris', disc(0, .01, r, 14), FACE, l, m, .008), iris=1)
    tag(cutout('glint', disc(.06, .08, .035, 6), FACE, .040, 'white', .004), iris=1)
    a, b = up(.27), up(.36); cutout('lid', [(x * 1.08, y) for x, y in a] + [(x * 1.08, y) for x, y in b[::-1]], FACE, .055, 'black', .012)


def room_steps():
    """College steps outside the hall, in the afternoon. People sit at 0; the wall and a notice board are behind."""
    for k in range(5): box('step', (-3, -.55 + k * .36, -.95), (3, 1.6, -.36 + k * .17), 'cafe_wall' if k % 2 else 'floor')
    sheet('ground', [(-5, -5, -.55), (5, -5, -.55), (5, 5, -.55), (-5, 5, -.55)], [(0, 1, 2, 3)], 'floor'); box('wall', (-4, 1.60, -.5), (4, 1.7, 3), 'cafe_low'); at = (V((0, 1.59, 0)), *FACE[1:])
    for x in (-1.45, 1.05): box('pillar', (x, 1.10, .3), (x + .26, 1.40, 3), 'cafe_wall')
    cutout('doorway', rect(-.75, .30, .55, 1.75), at, 0, 'wood', .02); cutout('gap', rect(-.115, .30, -.085, 1.75), at, .022, 'trousers', .003)
    cutout('board', rect(.66, .62, 1.02, 1.10), at, 0, 'leaf', .02); [cutout('notice', rect(.69 + .11 * i, .72 + .05 * (i % 2), .77 + .11 * i, .92 + .05 * (i % 2)), at, .024, m, .002) for i, m in enumerate(('white', 'note', 'white'))]


def prop_bottle():
    """A steel water bottle, .22 high, standing on the origin."""
    ring = lambda r, z, n=10: [(r * cos(i * 2 * pi / n), r * sin(i * 2 * pi / n), z) for i in range(n)]; hull('bottle', ring(.030, 0) + ring(.032, .15) + ring(.020, .178), 'blue'); hull('cap', ring(.021, .176) + ring(.020, .215), 'keys')


def prop_clicker():
    """The slide clicker: held upright at the origin, its button towards us."""
    box('clicker', (-.011, -.007, -.050), (.011, .007, .050), 'phone'); box('button', (-.0065, -.010, .016), (.0065, -.007, .032), 'red'); box('button', (-.0065, -.009, -.004), (.0065, -.007, .008), 'keys')


def prop_phone_chat():
    """A phone held upright, centred on the origin: an invented chat on the front (-Y), a camera on the back. Variant of prop_phone."""
    w, h = .038, .080; box('phone', (-w, 0, -h), (w, .008, h), 'phone'); cutout('screen', rect(-w + .003, -h + .003, w - .003, h - .003), FACE, .0002, 'white', .0008)
    cutout('top bar', rect(-w + .003, h - .021, w - .003, h - .003), FACE, .0012, 'blue', .0006); cutout('her face', disc(-.024, h - .012, .0060), FACE, .0020, 'pot', .0006)
    tag(words('Riya', -.014, h - .0160, .0110, 'black', FACE, .0020, 'anton.ttf', 'LEFT', .0004), swap='who:riya'); tag(words('+91 98••• ••210', -.014, h - .0165, .0132, 'black', FACE, .0020, 'anton.ttf', 'LEFT', .0004), swap='who:number'); tag(words('Meera', -.014, h - .0160, .0110, 'black', FACE, .0020, 'anton.ttf', 'LEFT', .0004), swap='who:meera')
    for chat, x0, x1, m, ink in (('message', -.024, .032, 'green', 'white'), ('incoming', -.032, .024, 'laptop', 'keys')):      # sent: green, on the right. incoming: pale, on the left
        was = set(bpy.data.objects); cutout('bubble', rect(x0, .004, x1, .046), FACE, .0012, m, .0008)
        for i, w_ in enumerate((.045, .037, .041)): cutout('line', rect(x0 + .005, .036 - i * .012, x0 + .005 + w_, .040 - i * .012), FACE, .0022, ink, .0004)
        for o in set(bpy.data.objects) - was: o['swap'] = 'chat:' + chat
    cutout('write here', rect(-.032, -h + .007, .020, -h + .018), FACE, .0012, 'faint', .0006); cutout('send', disc(.028, -h + .0125, .0060), FACE, .0012, 'green', .0006)
    back = (V((0, .008, 0)), V((-1, 0, 0)), V((0, 0, 1)), V((0, 1, 0))); cutout('camera', rect(.008, .046, .031, .070), back, .0005, 'keys', .0020)
    for z in (.0520, .0640): cutout('lens', disc(.0195, z, .0045), back, .0026, 'black', .0008)


# ---------- "Sorry"
def mini(x, y, k, hair, skin, top, on, lift=.001):
    """A tiny laughing face for photos."""
    p = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    cutout('hair', p([(-.8, -1.0), (-.85, .3), (-.5, .95), (0, 1.1), (.5, .95), (.85, .3), (.8, -1.0)]), on, lift, hair, .0006); cutout('top', p([(-.95, -1.5), (-.5, -.9), (.5, -.9), (.95, -1.5)]), on, lift + .0008, top, .0006)
    cutout('face', p([(-.55, .35), (-.3, .7), (.3, .7), (.55, .35), (.5, -.3), (.2, -.75), (-.2, -.75), (-.5, -.3)]), on, lift + .0016, skin, .0006); cutout('laugh', p([(-.28, -.15), (.28, -.15), (.14, -.42), (-.14, -.42)]), on, lift + .0024, 'hang_up', .0004); cutout('teeth', p([(-.25, -.15), (.25, -.15), (.2, -.24), (-.2, -.24)]), on, lift + .0030, 'white', .0003)
    for e in (-1, 1): cutout('eye', p([(e * .22 - .12, .10), (e * .22, .20), (e * .22 + .12, .10), (e * .22, .14)]), on, lift + .0024, 'black', .0003)


def prop_phone_contact():
    """The phone with Riya's contact: a photo of the two friends, and her name on a strip that lies over the number. Pieces marked peel come off together, then those marked photo and delete (the button), until only the number is left."""
    w, h = .038, .080; box('phone', (-w, 0, -h), (w, .008, h), 'phone'); cutout('screen', rect(-w + .003, -h + .003, w - .003, h - .003), FACE, .0002, 'white', .0008)
    was = set(bpy.data.objects); cutout('photo', rect(-.029, .018, .029, .068), FACE, .0012, 'note', .0008); mini(-.011, .040, .0150, 'hair', 'skin_lead', 'red', FACE, .0022); mini(.012, .041, .0150, 'brown_hair', 'skin_colleague', 'plum', FACE, .0060)
    for o in set(bpy.data.objects) - was: o['photo'] = 1
    words('+91 98', -.029, -.0060, .0125, 'faint', FACE, .0012, 'anton.ttf', 'LEFT', .0005); words('210', .029, -.0060, .0125, 'faint', FACE, .0012, 'anton.ttf', 'RIGHT', .0005)
    for i in range(5): cutout('dot', disc(-.0055 + i * .0034 + .002 * (i > 2), -.0012, .0012, 8), FACE, .0012, 'faint', .0004)
    tag(cutout('name strip', rect(-.032, -.011, .032, .010), FACE, .0024, 'blue', .0010), peel=1); tag(words('Riya', 0, -.0065, .0170, 'black', FACE, .0038, 'anton.ttf', thick=.0005), peel=1)
    tag(cutout('button', rect(-.024, -.062, .024, -.042), FACE, .0014, 'hang_up', .0016), delete=1); tag(words('Delete', 0, -.0565, .0125, 'white', FACE, .0034, 'anton.ttf', thick=.0005), delete=1)


def prop_thumb():
    """The paper thumbs-up, .06 high, centred on the origin. from: the patch behind it, pale for them, green for me."""
    for who, m in (('them', 'laptop'), ('me', 'green')): tag(cutout('patch', rect(-.034, -.030, .030, .042), FACE, -.0012, m, .0010), swap='from:' + who)
    cutout('cuff', rect(-.030, -.024, -.017, .010), FACE, 0, 'note', .003); cutout('hand', [(-.015, -.022), (.014, -.022), (.018, .010), (.006, .012), (.010, .024), (.008, .034), (.000, .036), (-.004, .022), (-.015, .008)], FACE, .001, 'mustard', .003)
    for i, (a, b) in enumerate(((.0035, .012), (-.005, .0025), (-.0135, -.006), (-.022, -.0145))): cutout('finger', [(.000, a), (.021 - .0015 * i, a), (.0235 - .0015 * i, (a + b) / 2), (.021 - .0015 * i, b), (.000, b)], FACE, .0045, 'mustard_collar', .002)


def prop_peace():
    """The paper peace sign, the same size and colours as prop_thumb: a right hand, palm to us, on a green patch."""
    def bar(a, b, w, lift, m):
        a, b = V((*a, 0)), V((*b, 0)); d = (b - a).normalized(); n = V((-d.y, d.x, 0)) * w / 2; cutout('finger', [(q.x, q.y) for q in (a - n, b - n - d * .003, b - n * .45, b + n * .45, b + n - d * .003, a + n)], FACE, lift, m, .002)
    cutout('patch', rect(-.034, -.030, .030, .042), FACE, -.0012, 'green', .0010); cutout('cuff', rect(-.013, -.027, .013, -.014), FACE, 0, 'note', .003)
    bar((.008, .004), (.017, .037), .0095, .0005, 'mustard'); bar((.001, .004), (-.008, .038), .0095, .0008, 'mustard'); cutout('palm', [(-.012, -.016), (.011, -.016), (.016, -.004), (.014, .009), (-.014, .009), (-.017, .000)], FACE, .001, 'mustard', .003)
    bar((-.0135, -.004), (-.0135, .0125), .0078, .0045, 'mustard_collar'); bar((-.0050, -.004), (-.0050, .0145), .0080, .0047, 'mustard_collar'); bar((.0155, -.008), (-.0080, .0035), .0085, .0070, 'mustard_collar')


def prop_sorry():
    """Sorry... in big letters standing on the origin, .10 high. Each is its own piece, marked letter = 0 to 7, and can fold down about its foot."""
    x, made = 0, []
    for i, c in enumerate('Sorry...'):
        o = tag(words(c, 0, 0, .125, 'white', thick=.006, align='LEFT'), letter=i); xs = [v.co.x for v in o.data.vertices]; lo, hi = min(xs), max(xs); made.append((o, x - lo)); x += hi - lo + .007
    for (o, dx), c in zip(made, 'Sorry...'):
        k = tag(words(c, 0, 0, .125, 'black', lift=-.004, thick=.004, align='LEFT', fat=.0028), letter=o['letter'])
        for v in [*o.data.vertices, *k.data.vertices]: v.co.x += dx - x / 2


def prop_slip_sorry():
    """One of her messages as a paper slip."""
    cutout('slip', rect(-.085, -.040, .085, .040), FACE, 0, 'green', .002); words('Sorry', 0, -.030, .080, 'white', FACE, .0024, 'anton.ttf')


def prop_book():
    """A thick old Ramayana, open and lying flat: spine along y, .22 wide. The piece marked page turns about the spine. The title is outside, on the front cover."""
    out = (V((0, 0, 0)), V((1, 0, 0)), V((0, -1, 0)), V((0, 0, -1)))
    cutout('border', rect(.010, -.077, .110, .077), out, .0004, 'mustard', .0004); cutout('front', rect(.014, -.073, .106, .073), out, .0010, 'hang_up', .0004); words('रामायण', .060, .012, .042, 'mustard', out, .0018, 'tiro.ttf'); cutout('sun', disc(.060, -.030, .014, 10), out, .0018, 'mustard', .0004)
    for e in (-1, 1):
        box('cover', (min(0, e * .118), -.085, 0), (max(0, e * .118), .085, .004), 'hang_up'); hull('pages', [(e * x, y, z) for y in (-.078, .078) for x, z in ((.002, .004), (.110, .004), (.108, .020), (.060, .028), (.002, .022))], 'note')
        at = (V((e * .060, 0, .0285)), V((1, 0, e * -.165)).normalized(), V((0, 1, 0)), V((e * .165, 0, 1)).normalized())
        for i in range(7): cutout('line', rect(-.006, .055 - i * .018, .038, .060 - i * .018) if e > 0 else rect(-.038, .055 - i * .018, .006, .060 - i * .018), at, .0004, 'chai', .0004)
    tag(sheet('page', [(0, -.076, 0), (.055, -.076, .004), (.106, -.076, 0), (0, .076, 0), (.055, .076, .004), (.106, .076, 0)], [(0, 1, 4, 3), (1, 2, 5, 4)], 'note', thick=.0008), page=1)


def wall_with(x0, x1, z1, y, mat, low=-.75):
    """A pleated wall with a doorway from x0 to x1, up to z1."""
    def part(a, b, lo, hi):
        n = max(2, round((b - a) / .15) + 1); q = [(a + (b - a) * i / (n - 1), y + (.03 if i % 2 else 0), z) for i in range(n) for z in (lo, hi)]; sheet('wall', q, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], mat)
    part(-2.2, x0, low, 2.4); part(x1, 2.2, low, 2.4); part(x0, x1, z1, 2.4)
    for lo, hi in (((x0 - .05, y - .04, low), (x0, y + .05, z1 + .05)), ((x1, y - .04, low), (x1 + .05, y + .05, z1 + .05)), ((x0, y - .04, z1), (x1, y + .05, z1 + .05))): box('door frame', lo, hi, 'wood')


def room_sitting():
    """Meera's sitting room. Through the open doorway on the right: the corner where Dadi and Chintu read, on a divan whose seat is at 0. The floor is .47 below."""
    low = -.47; wall_with(-.02, .70, 1.12, 1.1, 'wall', low); sheet('floor', [(-3, -3, low), (3, -3, low), (3, 4, low), (-3, 4, low)], [(0, 1, 2, 3)], 'floor')
    at = (V((0, 1.085, 0)), *FACE[1:]); cutout('frame', rect(-.60, .62, -.24, 1.06), at, .004, 'wood', .012); cutout('picture', rect(-.565, .655, -.275, 1.025), at, .018, 'sky_morning', .002)
    for x, h, m in ((-.53, .12, 'leaf'), (-.44, .18, 'green'), (-.35, .10, 'leaf')): cutout('hill', [(x - .07, .66), (x + .07, .66), (x + .01, .66 + h)], at, .022, m, .002)
    n = 13; sheet('inner wall', [(-1.5 + i * .25, 2.75 + (.05 if i % 2 else 0), z) for i in range(n) for z in (low, 2.4)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'cafe_wall')
    box('divan', (-.45, 1.75, low), (1.35, 2.60, -.06), 'wood'); box('mattress', (-.45, 1.72, -.06), (1.35, 2.60, 0), 'pot')
    for x in (-.16, .32, .80): hull('cushion', [(x + a * .22, 2.50 + b, .20 + c * .19) for a in (-1, 1) for c in (-1, 1) for b in (0, .05)] + [(x, 2.42, .20)], 'mustard' if x == .32 else 'leaf')
    at = (V((0, 2.73, 0)), *FACE[1:]); cutout('shelf', rect(.72, .98, 1.3, 1.01), at, .05, 'wood', .05)
    for i, (m, h) in enumerate((('blue', .20), ('note', .17), ('cafe_low', .22), ('leaf', .18))): cutout('book', rect(.76 + i * .06, 1.01, .81 + i * .06, 1.01 + h), at, .06, m, .03)


def room_kitchen():
    """One kitchen wall: a window, a shelf of steel jars and hanging spoons, tiles below. The floor is .75 below 0."""
    low = -.75; n = 17; sheet('wall', [(-2.4 + i * .3, 1.1 + (.04 if i % 2 else 0), z) for i in range(n) for z in (low, 2.4)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'cafe_wall'); at = (V((0, 1.08, 0)), *FACE[1:])
    for i in range(14):
        for j in range(4): cutout('tile', rect(-1.05 + i * .15, -.02 + j * .15, -.908 + i * .15, .122 + j * .15), at, .003, 'blue' if (i + j) % 2 else 'cup', .004)
    x0, x1, z0, z1 = -.62, -.10, .66, 1.24; cutout('sky', rect(x0, z0, x1, z1), at, .006, 'sky_morning', .003); cutout('tree', [(x0, z0), (x0 + .30, z0), (x0 + .24, z0 + .22), (x0 + .10, z0 + .30), (x0, z0 + .24)], at, .010, 'leaf', .003)
    for r in (rect(x0 - .04, z0 - .04, x0, z1 + .04), rect(x1, z0 - .04, x1 + .04, z1 + .04), rect(x0, z1, x1, z1 + .04), rect(x0 - .05, z0 - .05, x1 + .05, z0), rect(-.37, z0, -.35, z1)): cutout('window frame', r, at, .02, 'white', .02)
    box('shelf', (.10, .88, .98), (1.0, 1.08, 1.01), 'wood')
    for i, (m, r, h) in enumerate((('laptop', .050, .15), ('laptop', .044, .12), ('mustard', .038, .10), ('laptop', .050, .16), ('cafe_low', .040, .11))): hull('jar', [(.18 + i * .13 + r * cos(a * pi / 4), .98 + r * sin(a * pi / 4), z) for z in (1.01, 1.01 + h) for a in range(8)], m); hull('lid', [(.18 + i * .13 + r * 1.06 * cos(a * pi / 4), .98 + r * 1.06 * sin(a * pi / 4), z) for z in (1.01 + h, 1.03 + h) for a in range(8)], 'keys')
    cutout('rail', rect(.14, .88, .78, .89), at, .02, 'keys', .004)
    for i in range(4): x = .22 + i * .15; cutout('spoon', rect(x - .006, .72, x + .006, .88), at, .026, 'laptop', .003); cutout('spoon', disc(x, .70, .030, 8), at, .028, 'laptop', .003)


def room_dinner():
    """A restaurant in the evening: olive panels, pictures, a night window on the right and three hanging lamps. Sitting height, like room_cafe."""
    low = -.47; n = 25; sheet('wall', [(-3 + i * .25, 1.45 + (.05 if i % 2 else 0), z) for i in range(n) for z in (-.6, 2.6)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'olive_collar'); sheet('floor', [(-4, -4, low), (4, -4, low), (4, 4, low), (-4, 4, low)], [(0, 1, 2, 3)], 'wood'); at = (V((0, 1.43, 0)), *FACE[1:])
    cutout('bench', rect(-2, low, 2, .62), at, .05, 'olive', .08)
    for i in range(14): cutout('seam', rect(-1.9 + i * .28, .0, -1.885 + i * .28, .62), at, .135, 'olive_collar', .002)
    x0, x1, z0, z1 = .28, .86, .80, 1.50; cutout('night', rect(x0, z0, x1, z1), at, .004, 'sky_night', .003)
    for x, w, h in ((0, .16, .34), (.18, .14, .50), (.36, .20, .26)):
        cutout('building', rect(x0 + x, z0, x0 + x + w, z0 + h), at, .008, 'faint', .003)
        for j in range(int(h / .11)): cutout('lit', rect(x0 + x + .04, z0 + .04 + j * .11, x0 + x + .08, z0 + .09 + j * .11), at, .012, 'sky_afternoon', .002)
    for r in (rect(x0 - .04, z0 - .04, x0, z1 + .04), rect(x1, z0 - .04, x1 + .04, z1 + .04), rect(x0, z1, x1, z1 + .04), rect(x0, z0 - .04, x1, z0)): cutout('window frame', r, at, .02, 'wood', .02)
    for x, z, m in ((-.70, .98, 'cafe_low'), (-.28, 1.06, 'mustard')): cutout('frame', rect(x - .15, z - .19, x + .15, z + .19), at, .01, 'wood', .01); cutout('picture', rect(x - .12, z - .16, x + .12, z + .16), at, .022, 'cup', .002); cutout('shape', disc(x, z, .075, 8), at, .026, m, .002)
    for x in (-.62, .02, .64): hull('lamp', [(x + r * cos(a * pi / 4), .75 + r * sin(a * pi / 4), z) for r, z in ((.13, 1.30), (.04, 1.42)) for a in range(8)], 'mustard'); box('cord', (x - .003, .747, 1.41), (x + .003, .753, 2.6), 'black')


def room_shop():
    """An earring shop: pink wall, rows of earrings on a board, and a round mirror on a stand at the left."""
    n = 17; sheet('wall', [(-2.4 + i * .3, 1.2 + (.05 if i % 2 else 0), z) for i in range(n) for z in (-.75, 2.4)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n - 1)], 'pink_collar'); at = (V((0, 1.18, 0)), *FACE[1:])
    cutout('board', rect(-.10, .38, .86, 1.36), at, .01, 'cup', .02); cutout('sign', rect(.06, 1.42, .70, 1.56), at, .01, 'teal', .01)
    for j in range(5):
        cutout('rail', rect(-.06, 1.27 - j * .19, .82, 1.28 - j * .19), at, .034, 'wood', .006)
        for i in range(8):
            x, z, m = .0 + i * .108, 1.235 - j * .19, ('mustard', 'red', 'teal', 'mustard', 'blue')[(i + 2 * j) % 5]
            for e in (-1, 1): cutout('earring', disc(x + e * .020, z - .030, .015, 8) if (i + j) % 2 else [(x + e * .020 - .014, z - .062), (x + e * .020 + .014, z - .062), (x + e * .020, z - .008)], at, .044, m, .003)


def prop_mirror():
    """A round mirror on a stand, seen from behind and the side; its foot is on the origin."""
    box('foot', (-.09, -.05, 0), (.09, .05, .014), 'wood'); box('stem', (-.010, -.010, .014), (.010, .010, .17), 'wood'); at = (V((0, 0, .30)), *FACE[1:])
    cutout('rim', disc(0, 0, .145, 20), at, 0, 'wood', .014); cutout('glass', disc(0, 0, .125, 20), at, .015, 'sky_morning', .002)


def room_auto():
    """Inside an auto: the seat (top at 0), its yellow hood with a small back window, and the side bars. The street is behind."""
    at = (V((0, 2.6, 0)), *FACE[1:]); sheet('street', [(-4, 2.65, -1), (4, 2.65, -1), (4, 2.65, 3), (-4, 2.65, 3)], [(0, 1, 2, 3)], 'sky_afternoon')
    for i, (x, w, h, m) in enumerate(((-1.6, .5, 1.3, 'pot'), (-1.05, .45, 1.7, 'city'), (-.55, .5, 1.2, 'cafe_wall'), (0, .5, 1.6, 'blue'), (.55, .5, 1.25, 'pot'), (1.1, .5, 1.7, 'city'))):
        cutout('building', rect(x, -1, x + w, h), at, .01 * (i % 2), m, .004)
        for a in range(3):
            for b in range(4): cutout('window', rect(x + .06 + a * .14, h - .18 - b * .24, x + .13 + a * .14, h - .06 - b * .24), at, .03, 'cup', .002)
    box('seat', (-.62, -.34, -.16), (.62, .22, 0), 'faint'); box('back', (-.62, .20, -.05), (.62, .30, .56), 'faint')
    for i in range(7): box('seam', (-.50 + i * .166, .192, .02), (-.494 + i * .166, .200, .54), 'keys')
    for lo, hi in (((-.66, .26, .50), (-.20, .32, 1.10)), ((.20, .26, .50), (.66, .32, 1.10)), ((-.20, .26, .50), (.20, .32, .70)), ((-.20, .26, .96), (.20, .32, 1.10))): box('hood', lo, hi, 'mustard')
    sheet('roof', [(-.68, -.5, 1.13), (.68, -.5, 1.13), (.68, .32, 1.08), (-.68, .32, 1.08)], [(0, 1, 2, 3)], 'mustard_collar', thick=.01)
    for e in (-1, 1): box('bar', (e * .30 - .014, -.46, -.3), (e * .30 + .014, -.43, 1.14), 'keys') if e > 0 else None; box('rail', (e * .60 - .012, -.40, .24), (e * .60 + .012, .22, .27), 'keys')


ALL = dict(prop_peace=prop_peace, prop_phone_contact=prop_phone_contact, prop_thumb=prop_thumb, prop_sorry=prop_sorry, prop_slip_sorry=prop_slip_sorry, prop_book=prop_book, room_sitting=room_sitting, room_kitchen=room_kitchen, room_dinner=room_dinner, room_shop=room_shop, prop_mirror=prop_mirror, room_auto=room_auto, 
           prop_phone_chat=prop_phone_chat, prop_cupboard=prop_cupboard, room_bedroom=room_bedroom, room_hall=room_hall, prop_lectern=prop_lectern, room_seats=room_seats, prop_eye=prop_eye, room_steps=room_steps, prop_bottle=prop_bottle, prop_clicker=prop_clicker,
           room_terrace=room_terrace, prop_peas=prop_peas, prop_pod=prop_pod, room_home=room_home, prop_door=prop_door, prop_pages=prop_pages, room_cafe=room_cafe, prop_table=prop_table, prop_clock=prop_clock, prop_envelope=prop_envelope, prop_notes=prop_notes, prop_slip_boat=prop_slip_boat, prop_slip_plane=prop_slip_plane, prop_slip_flower=prop_slip_flower,
           room_office=room_office, prop_desk=prop_desk, prop_laptop=prop_laptop, prop_cup_tea=prop_cup_tea, prop_phone=prop_phone, prop_report=prop_report, prop_call_card=prop_call_card, prop_call_card_v2=prop_call_card_v2)
if __name__ == '__main__':
    for name in sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ALL:
        path = f'{LIB}/{name}.blend'; start(path); ALL[name]()
        root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
        for o in bpy.data.objects:
            if o != root: o.parent = root
        save(path)
