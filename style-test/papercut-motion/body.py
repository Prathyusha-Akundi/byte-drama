"""The red lead, able to stand -> lead_standing.blend.  blender -b --factory-startup -P body.py
Same head, hair, collar and arms as char_lead_red. New: a waist that bends, standing legs with knees, feet and toes, a fist and an open palm.
A test: nothing in engine/ or assets/ is changed."""
import os, sys
TEST = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{TEST}/../../everyday-kurukshetra/engine/papercut'); sys.dont_write_bytecode = True
import people
from people import *
HIP, KNEE, ANKLE = .030, -.405, -.835                     # heights, from the seat. Floor = ANKLE - .075
FLOOR = ANKLE - .075
people.HANDS.update(fist=(1.45, None), open=(.03, None))


def skeleton(name, w):
    arm = bpy.data.objects.new(name, bpy.data.armatures.new(name)); bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
    bones = [('hips', None, (0, 0, HIP), (0, 0, .10)), ('waist', 'hips', (0, 0, .11), (0, 0, .20)), ('chest', 'waist', (0, 0, .235), (0, 0, .55)), ('neck', 'chest', (0, -.006, .555), (0, -.01, .62)), ('head', 'neck', (0, -.012, .622), (0, -.012, .90))]
    bones += [(f'hair{s}', 'head', (x, y, .755), (x, y, .60)) for s, x, y in (('R', -.09, .0), ('L', .09, .0), ('B', 0, .08))]
    for s, e in (('R', -1), ('L', 1)):
        x = e * .166 * w; y = .004; z = .531
        bones += [(f'up{s}', 'chest', (x, y, z), (x, y, z - UP)), (f'fore{s}', f'up{s}', (x, y, z - UP), (x, y, z - UP - FORE)), (f'hand{s}', f'fore{s}', (x, y, z - UP - FORE), (x, y, z - UP - FORE - .1)),
                  (f'thigh{s}', 'hips', (e * .090, 0, HIP), (e * .090, 0, KNEE)), (f'shin{s}', f'thigh{s}', (e * .090, 0, KNEE), (e * .090, .01, ANKLE)),
                  (f'foot{s}', f'shin{s}', (e * .090, .01, ANKLE), (e * .090, -.105, FLOOR + .02)), (f'toe{s}', f'foot{s}', (e * .090, -.105, FLOOR + .02), (e * .090, -.18, FLOOR + .02))]
    for n, up, a, b in bones:
        o = arm.data.edit_bones.new(n); o.head, o.tail = a, b
        if up: o.parent = arm.data.edit_bones[up]
    bpy.ops.object.mode_set(mode='OBJECT'); return arm


people.skeleton = skeleton


class Standing(Person):
    def body(s):
        super().body()
        import bmesh
        cut = bpy.data.objects['torso cut']; bpy.data.objects.remove(cut); t = bpy.data.objects['torso']; del t['swap']
        bm = bmesh.new(); bm.from_mesh(t.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, .205), plane_no=(0, 0, -1), clear_outer=True); bm.to_mesh(t.data); bm.free()
        # the lower half of the top is its own sheet, tucked up inside the upper half, so the waist can bend without a gap
        ring = lambda z, kx, yf, yb: [V(p) for p in ((0, yf, z), (.066 * kx, yf * .93, z), (.118 * kx, 0, z), (.066 * kx, yb, z), (0, yb * .9, z), (-.066 * kx, yb, z), (-.118 * kx, 0, z), (-.066 * kx, yf * .93, z))]
        rings = [ring(.290, .96, -.092, .060), ring(.200, .955, -.092, .058), ring(.150, 1.18, -.108, .084), ring(.095, 1.42, -.128, .110)]; n = 8; vs = sum(rings, [])
        fs = [f for k in range(3) for i in range(n) for a, b, c, d in [(k * n + i, k * n + (i + 1) % n, k * n + n + (i + 1) % n, k * n + n + i)] for f in ([(a, b, c), (a, c, d)] if (i + k) % 2 else [(a, b, d), (b, c, d)])]
        s.on('waist', lambda: sheet('lower top', vs, fs, s.k['top'], thick=.004, offset=-1))

    def legs(s):
        m = s.k['legs']
        s.on('hips', lambda: hull('hips', [(e * x, y, z) for e in (-1, 1) for x, y, z in ((.070, -.040, .185), (.070, .030, .185), (.106, 0, .12), (.158, 0, .03), (.10, -.108, .05), (.10, .112, .05), (.15, -.05, -.03), (.15, .06, -.03), (.03, -.06, -.07), (.03, .07, -.07))] + [(0, -.11, .05), (0, .10, .05)], m))
        for t, e in (('R', -1), ('L', 1)):
            a, k, f = V((e * .090, 0, HIP)), V((e * .090, 0, KNEE)), V((e * .090, .01, ANKLE)); o = V((e, 0, 0))
            def thigh():
                tube('thigh', a.lerp(k, .06), k, .080, .060, m, V((1, 0, 0)), (.30, .088), 1.05); q = .7; hull('hip joint', [a + V(p) * .084 for p in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, .9), (q, q, 0), (-q, q, 0), (q, -q, 0), (-q, -q, 0), (q, 0, q), (-q, 0, q), (0, q, q), (0, -q, q), (q, 0, -q), (-q, 0, -q), (0, q, -q), (0, -q, -q))], m)
                for i in range(17):
                    u = .16 + i * .048; v = (u - .06) / .94; r = .080 + .008 * v / .3 if v < .3 else .088 - .028 * (v - .3) / .7; c = a.lerp(k, u) + o * (r + .0005); d = (k - a).normalized() * .0065
                    strip('stitch', [c - d, c + d], [o, o], [.0036, .0036], 'stitch', .1, .0015)
            s.on('thigh' + t, thigh)
            def shin():
                hull('knee', [k + V(p) * .060 for p in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1.06, 0), (0, 0, 1), (0, 0, -1))], m)      # fills the joint at any bend
                tube('shin', k, f + V((0, 0, .035)), .059, .044, m, V((1, 0, 0)), (.3, .061), 1.0); tube('ankle', f + V((0, 0, .06)), f + V((0, 0, -.01)), .027, .026, s.skin, V((1, 0, 0)))
            s.on('shin' + t, shin); x = e * .090; z = FLOOR
            pair = lambda *ps: [(x + q * w, y, z + h) for w, y, h in ps for q in (-1, 1)]
            def shoe():
                hull('shoe', pair((.032, .066, .012), (.043, -.090, .012), (.027, .066, .066), (.036, -.015, .072), (.038, -.090, .050)), 'cup'); hull('sole', pair((.036, .072, .0005), (.047, -.090, .0005), (.036, .072, .014), (.047, -.090, .014)), 'cafe_low')
            def toe():
                hull('toe', pair((.043, -.080, .012), (.037, -.080, .051), (.034, -.165, .012), (.027, -.150, .036)), 'cup'); hull('toe sole', pair((.047, -.080, .0005), (.047, -.080, .014), (.036, -.172, .0005), (.036, -.172, .014)), 'cafe_low')
            s.on('foot' + t, shoe); s.on('toe' + t, toe)

if __name__ == '__main__': path = f'{TEST}/lead_standing.blend'; start(path); Standing('lead_standing', PEOPLE['char_lead_red']); save(path)
