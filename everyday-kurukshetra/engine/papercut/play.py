"""Draws an episode's poses, 12 a second. film.py runs it:
  blender -b --factory-startup -P play.py -- episode size samples folder pose [pose ...], or thumb for the thumbnail
The episode's scene.py gets everything below. Each function in its SHOTS builds one shot and returns pose(t)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, runpy, wave
from types import SimpleNamespace
import numpy as np
from rig import *
import things
from things import words, cutout

args = sys.argv[sys.argv.index('--') + 1:]
EP, SIZE, SAMPLES, OUT, POSES = args[0], float(args[1]), int(args[2]), args[3], [] if args[4] == 'thumb' else sorted(map(float, args[4:]))
D = json.load(open(f'{EP}/t.json')); STEP = 12
L = {k: SimpleNamespace(**v) for k, v in D['lines'].items()}; B = SimpleNamespace(**D['beats']); AT = {s['name']: s['a'] for s in D['shots']}
now = SimpleNamespace(n=0, t=0)                           # the pose being drawn; t also counts the half poses between them, for things that tremble

ss = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, (t - a) / (b - a))))
mix = lambda a, b, u: a + (b - a) * u
steps = lambda t, a, values: values[min(len(values) - 1, max(0, int((t - a) * STEP + .5)))]      # one value a pose, then the last one


def mouths():
    """How open the mouth is at every pose: 0 to 3, moving one step at a time."""
    w = wave.open(f'{EP}/vo.wav'); assert w.getsampwidth() == 2; r = w.getframerate(); v = np.frombuffer(w.readframes(w.getnframes()), '<i2') / 32768
    out = {}
    for k, l in L.items():
        a, b = int(l.a * STEP), int(l.b * STEP) + 1
        loud = np.array([np.sqrt(np.mean(v[int(n / STEP * r):int((n + 1) / STEP * r)] ** 2) + 1e-12) for n in range(a, b)]); loud /= max(np.percentile(loud, 92), .01); m = 0
        for n, x in zip(range(a, b), loud):
            want = 0 if x < .12 else 1 if x < .42 else 2 if x < .78 else 3; m += (want > m) - (want < m); out[k, n] = m
    return out


TALK = mouths()
def talk(*lines): return next((f'talk{m}' for k in lines if (m := TALK.get((k, now.n)))), None)
def blink(t, lid=None, every=2.9, first=1.2):
    x = (t - first) % every * STEP; return 'half' if x < 1 or 2 <= x < 3 else 'shut' if x < 2 else lid


def act(who, face, yaw=0, pitch=2, roll=0, lean=3, twist=0, tip=0, hands=None, still=False, **pieces):
    """Pose and face together, with the tiny changes that keep a held pose alive. still = without them: on a big face they look like shaking."""
    w = -.2 if still else (-.2, .05, .2)[now.n % 3]; who.pose(lean + w, twist, tip, yaw - w, pitch + w * .7, roll + w, **(hands or {})); who.face(face, **pieces)


def fold(m, u, foot=.336):
    """Something that stands up from its bottom edge, like a pop-up book. 0 = flat towards us, 1 = upright."""
    p = M.Translation((0, -.2, foot)); return m @ p @ M.Rotation(R(88 * (1 - u)), 4, 'X') @ p.inverted()


def spot(px, py, depth):                                  # the place in the room behind a point of the 1080x1920 picture
    c = bpy.context.scene.camera; k = 36 / c.data.lens / 1920 * depth; return c.matrix_world @ V(((px - 540) * k, (960 - py) * k, -depth))


def clear():
    for o in list(bpy.data.objects):
        if o.type != 'CAMERA': bpy.data.objects.remove(o)
    bpy.ops.outliner.orphans_purge(do_recursive=True)
    with bpy.data.libraries.load(f'{LIB}/materials/paper.blend', link=True) as (a, b): b.materials = list(a.materials)
    things.sheets.MATS.clear(); things.sheets.MATS.update({m.name: m for m in b.materials})


bpy.ops.wm.read_factory_settings(use_empty=True); render_setup(SIZE, SAMPLES); sc = bpy.context.scene
scene = runpy.run_path(f'{EP}/scene.py', init_globals=globals()); SHOTS = sorted((round(a * STEP), f) for a, f in scene['SHOTS']); last = None
if args[4] == 'thumb': clear(); scene['thumb'](); sc.render.filepath = f'{OUT}/thumb.png'; bpy.ops.render.render(write_still=True)
for n in POSES:
    shot = max((s for s in SHOTS if s[0] <= n), key=lambda s: s[0])
    now.n, now.t = int(n), n / STEP
    if shot != last: clear(); pose = shot[1](); last = shot
    pose(now.n / STEP); sc.render.filepath = f"{OUT}/{now.n:04d}{'h' if n % 1 else ''}.png"; bpy.ops.render.render(write_still=True)
