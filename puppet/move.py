"""A 10s demo: she looks down, notices you, smiles and waves. Run: ./run.sh move   (FRAMES="1 60" renders only those)
12 pictures a second, then: ffmpeg -framerate 12 -i move/%04d.png ... move/puppet.mp4"""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from use import *
open_puppet(); S = bpy.context.scene; cam, lights = bpy.data.objects['cam'], bpy.data.objects['lights']; S.cycles.samples = int(os.environ.get('SAMPLES', 64))
last = {}
def pose(sec, face, nod=0, side=0, tilt=0, lean=0, up=0, swing=0, hair=0, **sliders):
    """up: 0 = left arm down, 1 = raised to wave. swing: forearm, side to side."""
    rest(); look(face, **sliders); turn('spine', 'X', lean); turn('head', 'Z', side); turn('head', 'X', nod); turn('head', 'Y', tilt); turn('hair', 'Y', hair)
    turn('upper_arm.R', 'Y', -34); turn('upper_arm.L', 'Y', 34 - 109 * up); turn('forearm.L', 'Y', -75 * up + swing); curl('L', .18 * (1 - up)); curl('R', .18)
    for b in rig().pose.bones:                                          # keep each turn on the short way round
        if b.name in last and b.rotation_quaternion.dot(last[b.name]) < 0: b.rotation_quaternion.negate()
        last[b.name] = b.rotation_quaternion.copy()
    key(round(sec * 12) + 1)
low = dict(nod=14, side=-28, lean=7)
pose(0, 'lonely', **low); pose(1.2, 'lonely', nod=16, side=-28, lean=9); pose(1.4, 'blink', nod=16, side=-28, lean=9); pose(1.6, 'lonely', nod=15, side=-28, lean=8)
pose(2.3, 'lonely', **low)
pose(2.9, 'neutral', side=4, lean=1, hair=-3, brow_raise=.7); pose(3.6, 'neutral', brow_raise=.7, hair=1)            # she notices you
pose(3.8, 'blink'); pose(4.0, 'neutral', brow_raise=.5); pose(4.6, 'smiling', tilt=5)
pose(4.9, 'smiling', tilt=7, up=.5, swing=-65); pose(5.2, 'smiling', tilt=8, up=1, hair=2)   # elbow stays bent, so the hand stays in the picture
for i, a in enumerate((20, -14, 20, -14, 18)): pose(5.6 + i * .4, 'smiling', tilt=8 - i % 2 * 3, up=1, swing=a, hair=2 - i % 2 * 3)
pose(7.75, 'smiling', tilt=6, up=.5, swing=-65); pose(8.2, 'smiling', tilt=5); pose(8.7, 'smiling', tilt=4); pose(8.9, 'blink', tilt=4, mouth_smile=.85, mouth_width=.6, brow_raise=.3); pose(9.1, 'smiling', tilt=4); pose(9.9, 'smiling', tilt=5, nod=2)
for f in map(int, os.environ.get('FRAMES', ' '.join(map(str, range(1, 121)))).split()):
    S.frame_set(f); shoot(cam, lights, f'{f:04d}', 0, 1.06, 1.62 - .12 * f / 120, 1080, 1920, (.05, 0))
