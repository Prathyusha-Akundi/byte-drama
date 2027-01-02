"""The Hand's thumbnail picture: her worried face, and planes coming at it from every side.  blender -b --factory-startup -P thumb.py -- OUT res samples   (res 2 = 2160x3840)
thumb_words.py adds the headline."""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT, res, samples = sys.argv[sys.argv.index('--') + 1:][:3]; sys.argv = ['t', '--', OUT, res, samples]
import still, bpy, rig; from still import P, G, V, R, Paper, sheets; SC = G.SC; her = P.her
for o in bpy.data.objects:
    if o.type == 'LIGHT' or o.name.startswith(('wall', 'floor', 'far')): o.hide_render = True
for e in G.CROWD.values(): e.show(False)
SC.world.node_tree.nodes['Background'].inputs[1].default_value = .10
p = P.bake(P.lean(P.head(P.stand(.4), -3, 2, 5), 0, -4)); D = her.solve(p); her.swing(D, None); her.put(D, [p.arm[s]['shape'] for s in 'RL']); her.face('startled', brow='hurt', lid='wide', gaze=(2, 1), mouth='worried'); e = D['head'] @ V((0, -.10, .745))
sheets.paper('thumb_back', '#0f4047', worn='#16525a', wear=.4, fibre=.24); b = sheets.sheet('back', [e + V(q) for q in ((-3, 2.4, -3), (3, 2.4, -3), (3, 2.4, 3), (-3, 2.4, 3))], [(0, 1, 2, 3)], 'thumb_back')
def area(n, at, to, size, w, c): return rig.area(n, e + V(at), e + V(to), size, w, c)
area('key', (-1.3, -2.1, .9), (0, 0, 0), (1, 1), 92, (1, .91, .82)); area('front', (.7, -2.5, .2), (0, 0, -.1), (1.4, 1.4), 40, (.86, .89, 1)); area('rim', (.9, .6, .8), (0, 0, 0), (.5, .8), 30, (.7, .85, 1)); area('rim2', (-.9, .6, .6), (0, 0, 0), (.5, .8), 18, (1, .8, .6)); area('halo', (0, 1.2, .1), (0, 2.4, 0), (.8, .8), 16, (.75, 1, 1))
for words, nose, way, size, bank in (('loud', (.076, -.23, .060), (-.80, .34, -.50), .36, 84), ('quiet', (-.082, -.23, .072), (.82, .34, -.46), .33, -84), ('weight', (-.066, -.25, -.058), (.90, .30, .34), .38, -74),
                                     ('changed', (.072, -.25, -.074), (-.86, .32, .42), .35, 74), ('sensitive', (.112, -.12, -.004), (-1, .16, -.08), .24, 86), ('salary', (-.118, -.10, .010), (1, .16, -.06), .23, -86)):
    a = Paper(words, seed=1); a.draw(P.fly(e + V(nose), V(way), size, bank), 0, fold=4)
rig.camera(e + V((0, -1.22, .02)), e + V((0, 0, .088)), 62, fstop=9, focus=e + V((0, -.05, 0))); SC.camera.data.clip_start = .02; SC.render.filepath = f'{OUT}/thumb.png'; bpy.ops.render.render(write_still=True); print('THUMB ok')
