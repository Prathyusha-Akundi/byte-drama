"""blender -b --factory-startup -P animate.py -- [scale] [samples] [folder] [from] [to] [step]
One 5-second shot: 60 poses, 12 a second. Every pose is folded afresh, then photographed."""
import sys, os, time, random, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy
from scene import *

FPS, COUNT = 12, 60
RING, SAY, CREASE, FOLD, DROP = 7, 21, 32, 35, 45         # the pose where each thing starts; sound.py reads these
SMOOTH = lambda t: t * t * (3 - 2 * t)


def ramp(i, a, b): return SMOOTH(max(0, min(1, (i - a) / (b - a))))


def between(a, b, t):
    """Only the numbers slide. Mouths and hands are chosen in pose()."""
    o = dict(a)
    for k, v in a.items():
        if isinstance(v, (int, float)): o[k] = v + (b[k] - v) * t
        elif isinstance(v, tuple) and all(isinstance(x, (int, float)) for x in v): o[k] = tuple(x + (y - x) * t for x, y in zip(v, b[k]))
    return o


TALK = {0: ('round', .35), 1: ('round', .75), 2: ('round', .30), 3: (('round', 'smile', .3), .28), 4: ('round', 1.0), 5: ('round', .85),
        6: (('round', 'smile', .4), .55), 7: (('round', 'smile', .7), .35), 8: (('round', 'smile', .85), .20)}


def pose(i):
    rnd = random.Random(i)
    p = between(NEUTRAL, SMILE, ramp(i, 13, 19)); p = between(p, FOLDED, ramp(i, FOLD, FOLD + 6)); sad = ramp(i, DROP + 1, DROP + 9); p = between(p, SAD, sad)
    # she hears it: the eyes go first, then the head follows
    n = ramp(i, RING + 2, RING + 3) * (1 - ramp(i, 14, 17)); p['look'] = (p['look'][0] + .45 * n, p['look'][1] - .25 * n)
    p['yaw'] += 9 * ramp(i, RING + 3, RING + 6) * (1 - ramp(i, 14, 18)); p['pitch'] += 4 * ramp(i, RING + 3, RING + 6) * (1 - ramp(i, 14, 18))
    b = ramp(i, RING + 1, RING + 3) * (1 - ramp(i, 14, 18)); p['brow'] = (p['brow'][0] + .003 * b, p['brow'][1] + .002 * b, p['brow'][2])
    # hands
    p['off'] = 'type' if i < 9 else ('type', 'down', ramp(i, 8, 12)) if i < 13 else ('down', 'phone', ramp(i, 12, 18)) if i < DROP + 4 else ('phone', 'down', ramp(i, DROP + 4, DROP + 12))
    p['near'] = ('type', 'rest', ramp(i, FOLD, FOLD + 6))
    p['tap'] = {'r': (0, None, 2, 1, None, 3, 0, None, 2)[i], 'l': (None, 1, None, 3, 0, None, 2, 1, None)[i]} if i < 9 else {}
    p['buzz'] = (1, -1)[i % 2] if RING <= i < 12 else 0
    # the crease arrives first; then the shoulder goes, a little too far, and settles
    p['crease'] = ramp(i, CREASE - 1, CREASE + 2)
    over = {FOLD + 5: .05, FOLD + 6: .09, FOLD + 7: .04}.get(i, 0); p['fold'] += over; p['slump'] += over
    # mouth pieces, swapped
    if i < 16: p['mouth'] = 'flat'
    elif i < 19: p['mouth'] = ('flat', 'smile', (i - 15) / 4)
    elif i < SAY: p['mouth'] = 'smile'
    elif i - SAY in TALK: p['mouth'], p['open'] = TALK[i - SAY]
    elif i < DROP: p['mouth'] = 'smile'
    elif i < DROP + 4: p['mouth'] = ('smile', 'flat', (i - DROP + 1) / 4)
    elif i < DROP + 8: p['mouth'] = ('flat', 'sad', (i - DROP - 3) / 4)
    else: p['mouth'] = 'sad'
    if SAY <= i < SAY + 9: p['pitch'] += (0, 1.5, 2, 3.5, 3, 1.5, 0, -.5, 0)[i - SAY]      # a small nod on "course"
    # blinks: before she answers, and as the smile goes
    p['lid'] += {13: .30, 14: .55, 15: .20, 41: .55, 42: .25, DROP + 5: .30, DROP + 6: .45, DROP + 7: .22}.get(i, 0)
    # the last breath out, and the tiny unevenness of being moved by hand
    out = ramp(i, DROP + 10, COUNT - 1); p['lean'] += 1.0 * out; p['pitch'] += 1.5 * out
    for k, a in (('yaw', .22), ('pitch', .18), ('roll', .18), ('lean', .08)): p[k] += rnd.uniform(-a, a)
    return p


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    res, spp = float(a[0]) if a else 1, int(a[1]) if len(a) > 1 else 192
    out = a[2] if len(a) > 2 else os.path.join(HERE, 'out', 'frames'); os.makedirs(out, exist_ok=True)
    lo, hi, st = [int(x) for x in a[3:6]] if len(a) > 5 else (0, COUNT, 1)
    bpy.ops.wm.read_factory_settings(use_empty=True); materials(); set_dressing()
    light_and_camera((0, 0, .78), res, spp); keep = set(bpy.data.objects); sc = bpy.context.scene; cam = sc.camera
    times = {}
    for i in range(lo, hi, st):
        t = time.time()
        for o in [o for o in bpy.data.objects if o not in keep]:
            me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
        eye = build(pose(i)); cam.data.dof.focus_distance = -(cam.matrix_basis.inverted() @ eye).z
        sc.render.filepath = f'{out}/{i:03d}.png'; bpy.ops.render.render(write_still=True)
        times[i] = round(time.time() - t, 2); print(f'RENDERED {i} {times[i]}s', flush=True)
        json.dump(times, open(f'{out}/times_{lo}_{st}.json', 'w'))
