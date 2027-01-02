"""The Hand's third thumbnail picture: three-quarter close-up, eyes on us, smirking, while a plane shoots at her from the top right.  blender -b --factory-startup -P thumb_plane.py -- OUT res samples [turn gaze lid]"""
import os, sys, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT, res, samples, *m = sys.argv[sys.argv.index('--') + 1:]; sys.argv = ['t', '--', OUT, res, samples]; TURN = float(m[0]) if m else 34; GAZE = int(m[1]) if len(m) > 1 else -2; LID = m[2] if len(m) > 2 and m[2] != '-' else None
import still, bpy, rig; from mathutils import Matrix as M; from still import P, G, V, R, Paper, sheets; SC = G.SC; her = P.her
for o in bpy.data.objects:
    if o.type == 'LIGHT' or o.name.startswith(('wall', 'floor', 'far')): o.hide_render = True
for e in G.CROWD.values(): e.show(False)
SC.world.node_tree.nodes['Background'].inputs[1].default_value = .12
p = P.bake(P.lean(P.head(P.stand(.4), TURN * .62, -2, -6), TURN * .38, 0)); D = her.solve(p); her.swing(D, None); her.put(D, [p.arm[s]['shape'] for s in 'RL']); her.face('sly', gaze=(GAZE, 0), brow='sly', **({'lid': LID} if LID else {})); e = D['head'] @ V((0, -.10, .745)); D = her.D
c = e + V((0, 2.2, .02)); n = 15
for k, (name, col) in enumerate((('ray_dark', '#0d3f8f'), ('ray_light', '#1f74d6'))):
    sheets.paper(name, col, worn=col, wear=.3, fibre=.22)
    for i in range(k, 2 * n, 2): a, b = [2 * math.pi * (i + q) / (2 * n) + .05 for q in (0, 1)]; sheets.sheet(f'ray {i}', [c, c + V((math.cos(a), 0, math.sin(a))) * 5, c + V((math.cos(b), 0, math.sin(b))) * 5], [(0, 2, 1)], name)
def area(n, at, to, size, w, c): return rig.area(n, e + V(at), e + V(to), size, w, c)
area('key', (-1.2, -2.1, 1.0), (0, 0, 0), (1, 1), 98, (1, .93, .85)); area('front', (.8, -2.5, .1), (0, 0, -.1), (1.4, 1.4), 46, (.92, .94, 1)); area('rim', (.9, .6, .8), (0, 0, 0), (.5, .8), 42, (1, .86, .55)); area('rim2', (-.9, .6, .6), (0, 0, 0), (.5, .8), 30, (1, .86, .55)); area('rays', (0, .5, 1.6), (0, 2.2, .2), (1.6, 1.6), 95, (1, 1, 1))
K = m[3] if len(m) > 3 else 'a'; nu, nv, tu, tv, bank, turn = [float(x) for x in (m[4].split(',') if len(m) > 4 else '.70,.55,.97,.43,50,.10'.split(','))]      # nose and tail as places in the picture (0-1 from the left and the top), how far it rolls, how much further back its tail is
rig.camera(e + V((.072, -1.24, -.01)), e + V((.072, 0, .102)), 61, fstop=10, focus=e + V((0, -.08, 0))); cam = SC.camera; cam.data.clip_start = .02; bpy.context.view_layer.update()
def spot(u, v, d):
    """The place d metres in front of the lens that lands on (u, v) in the picture."""
    f = cam.data.view_frame(scene=SC); x = [q.x for q in f]; y = [q.y for q in f]; k = -d / f[0].z; return cam.matrix_world @ V(((min(x) + (max(x) - min(x)) * u) * k, (max(y) - (max(y) - min(y)) * v) * k, -d))
BACK = 1.24 + .26; nose, tail = spot(nu, nv, BACK), spot(tu, tv, BACK + turn); way = (nose - tail).normalized(); size = (nose - tail).length / P.W; a = Paper('weight', seed=1); a.draw(P.fly(nose, way, size, bank), 0, fold=4)
side = way.cross(V((0, 1, 0))).normalized(); sheets.paper('speed', '#ffffff', worn='#ffffff', wear=.1, fibre=.1)
for i, (off, start, long, wide) in enumerate(((.050, .10, .34, .0045), (-.050, .09, .34, .0045), (.085, .16, .34, .0038), (-.085, .15, .34, .0038), (.018, .24, .30, .004), (-.016, .25, .30, .004))):      # paper speed lines streaming behind it
    q = nose - way * start + side * off + V((0, .12, 0)); sheets.sheet(f'speed {i}', [q, q - way * long + side * wide, q - way * long - side * wide], [(0, 1, 2)], 'speed')
SC.render.filepath = f'{OUT}/plane_{K}.png'; bpy.ops.render.render(write_still=True); print('THUMB ok')
