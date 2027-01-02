"""The Hand's funny thumbnail picture: she smirks and crushes a judgment plane in her fist, in front of superhero rays.  blender -b --factory-startup -P thumb_smirk.py -- OUT res samples [how far crushed 0-1]"""
import os, sys, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT, res, samples, *m = sys.argv[sys.argv.index('--') + 1:]; sys.argv = ['t', '--', OUT, res, samples]; CR = float(m[0]) if m else .42
import still, bpy, rig; from mathutils import Matrix as M; from still import P, G, V, R, Paper, sheets; SC = G.SC; her = P.her
for o in bpy.data.objects:
    if o.type == 'LIGHT' or o.name.startswith(('wall', 'floor', 'far')): o.hide_render = True
for e in G.CROWD.values(): e.show(False)
SC.world.node_tree.nodes['Background'].inputs[1].default_value = .12
P.HAND['power'] = ((-.205, -.330, .610), (.06, -.10, 1), (-.25, 1, .1), (-1, .1, -1), 'fist')
p = P.bake(P.arm(P.lean(P.head(P.stand(.4), 9, -3, -7), 6, 0), R='power')); D = her.solve(p); her.swing(D, None); her.put(D, [p.arm[s]['shape'] for s in 'RL']); her.face('sly', gaze=(0, 0), brow='sly'); e = D['head'] @ V((0, -.10, .745)); D = her.D
c = e + V((0, 2.2, .02)); n = 15
for k, (name, col) in enumerate((('ray_dark', '#0d3f8f'), ('ray_light', '#1f74d6'))):
    sheets.paper(name, col, worn=col, wear=.3, fibre=.22)
    for i in range(k, 2 * n, 2): a, b = [2 * math.pi * (i + q) / (2 * n) + .05 for q in (0, 1)]; sheets.sheet(f'ray {i}', [c, c + V((math.cos(a), 0, math.sin(a))) * 5, c + V((math.cos(b), 0, math.sin(b))) * 5], [(0, 2, 1)], name)
def area(n, at, to, size, w, c): return rig.area(n, e + V(at), e + V(to), size, w, c)
area('key', (-1.2, -2.1, 1.0), (0, 0, 0), (1, 1), 98, (1, .93, .85)); area('front', (.8, -2.5, .1), (0, 0, -.1), (1.4, 1.4), 46, (.92, .94, 1)); area('rim', (.9, .6, .8), (0, 0, 0), (.5, .8), 42, (1, .86, .55)); area('rim2', (-.9, .6, .6), (0, 0, 0), (.5, .8), 30, (1, .86, .55)); area('rays', (0, .5, 1.6), (0, 2.2, .2), (1.6, 1.6), 95, (1, 1, 1))
hand = D['handR'] @ (her.rest['handR'].translation + V((0, 0, -.065))); a = Paper('sensitive', seed=1, nose=True); size = float(m[1]) if len(m) > 1 else .30; way = V((.30, .30, -1)).normalized(); dz = float(m[2]) if len(m) > 2 else 0
place = P.fly(hand, way, size, 30); a.draw(place, a.last * CR); h = place @ a.heart; a.ob.matrix_world = M.Translation(hand + V((.016, float(m[3]) if len(m) > 3 else 0, dz)) - h) @ place
rig.camera(e + V((-.066, -1.30, -.02)), e + V((-.066, 0, .082)), 65, fstop=9, focus=e + V((0, -.08, 0))); SC.camera.data.clip_start = .02; SC.render.filepath = f'{OUT}/smirk_{CR:.2f}_{size:.2f}_{dz:.2f}_{m[3] if len(m) > 3 else 0}.png'; bpy.ops.render.render(write_still=True); print('THUMB ok')
