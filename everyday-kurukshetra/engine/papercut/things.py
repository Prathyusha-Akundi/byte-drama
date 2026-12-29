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


def words(text, x, y, size, mat, on=FACE, lift=.002, font='anton.ttf', align='CENTER', thick=.0012):
    """Letters cut from paper."""
    c = bpy.data.curves.new('words', 'FONT'); c.body = text; c.size = size; c.align_x = align; c.font = bpy.data.fonts.load(f'{FONTS}/{font}', check_existing=True); c.resolution_u = 3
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


ALL = dict(room_office=room_office, prop_desk=prop_desk, prop_laptop=prop_laptop, prop_cup_tea=prop_cup_tea, prop_phone=prop_phone, prop_report=prop_report, prop_call_card=prop_call_card)
if __name__ == '__main__':
    for name in sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ALL:
        path = f'{LIB}/{name}.blend'; start(path); ALL[name]()
        root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
        for o in bpy.data.objects:
            if o != root: o.parent = root
        save(path)
