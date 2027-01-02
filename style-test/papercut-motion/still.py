"""Any moment of the film in the real paper look (Cycles).  blender -b --factory-startup -P still.py -- OUT res samples shot:seconds ...
Same poses, faces, sheets and cameras as previs2.py; only the materials, the light and the back row are the real thing."""
import os, sys, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, previs as P, judge, rig, materials; from mathutils import Vector as V, Matrix as M; from math import radians as R, sin, cos, pi
sheets = materials.sheets; OUT, res, samples, *when = sys.argv[sys.argv.index('--') + 1:]; os.makedirs(OUT, exist_ok=True)


def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True); rig.render_setup(float(res), int(samples)); sc = P.SC = bpy.context.scene
    with bpy.data.libraries.load(f'{rig.LIB}/materials/paper.blend', link=True) as (a, b): b.materials = list(a.materials)
    sheets.MATS.clear(); sheets.MATS.update({m.name: m for m in b.materials}); judge.mats()
    n = 28; ring = [(8.2 * cos(2 * pi * i / n), 8.2 * sin(2 * pi * i / n)) for i in range(n)]
    sheets.paper('floor_deep', '#9c8f78', worn='#85795f', wear=.55, fibre=.24)      # deeper than the approved floor, so pale paper shows up on it
    sheets.sheet('floor', [(0, 0, 0)] + [(x, y, 0) for x, y in ring], [(0, 1 + i, 1 + (i + 1) % n) for i in range(0, n)], 'floor_deep')
    w = sheets.sheet('wall', [(x, y, z) for z in (0, 60) for x, y in ring], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'wall'); w.visible_diffuse = w.visible_shadow = False
    def light(*a): o = rig.area(*a); o.visible_camera = False; return o
    light('window', (-4.2, -4.6, 4.6), (0, 0, 1.0), (3.0, 3.0), 610, (1, .93, .82)); light('on the wall', (-3.0, .5, 6.0), (.8, 7.5, 2.0), (4, 4), 330, (1, .88, .74)); light('rim', (3.0, 3.2, 3.6), (0, 0, 1.4), (1.4, 1.8), 210, (.86, .92, 1)).data.spread = R(80)
    b = sc.world.node_tree.nodes['Background']; b.inputs[0].default_value = (.72, .80, 1, 1); b.inputs[1].default_value = .40

def simple(name, colour):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; c = sheets.lin(colour) if isinstance(colour, str) else colour; q = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); q.inputs['Base Color'].default_value = tuple(c[:3]) + (1,); q.inputs['Roughness'].default_value = .9; return m

class Paper(judge.Sheet):
    def __init__(s, words=None, seed=1, nose=True, colour=None, back=None, ball=.115): super().__init__(f'paper {words}', f'{HERE}/words_ink/{words}.png' if words else None, seed=seed, nose=nose, ball=ball); s.ball = ball

P.setup, P.simple, P.flatten, P.Paper = setup, simple, lambda obs: None, Paper
import previs2 as G, time; from bpy_extras.object_utils import world_to_camera_view
FAR = dict(teal='plain', teal_collar='plain', mustard='cafe_low', mustard_collar='cafe_low', olive='faint', olive_collar='faint', cafe_low='olive', faint='olive_collar', plain='stool')
def frozen(e, ang, r, dark=1):
    """One still person for the back row: the same parts in a group, in other clothes."""
    e.place(ang, r); e.draw(1.7); bpy.context.view_layer.update(); c = bpy.data.collections.new('far')
    for o in e.parts:
        if o.type != 'MESH' or o.hide_render: continue
        q = o.copy(); m = o.matrix_world.copy(); q.parent = None; q.matrix_world = m; c.objects.link(q)
        for s, z in zip(q.material_slots, o.material_slots):
            if z.material and z.material.name in FAR: s.link = 'OBJECT'; s.material = sheets.MATS[FAR[z.material.name]]
    i = bpy.data.objects.new('far', None); i.instance_type = 'COLLECTION'; i.instance_collection = c; G.SC.collection.objects.link(i); return i, ang
G.frozen, G.wall = frozen, lambda c: None
setup(); G.SC = P.SC; P.her = P.Lead('lead_standing_v2'); P.her.clear = True; G.add_wink(P.her); G.CROWD = {n: G.Extra(n) for n in G.RING}
G.BACK = [frozen(G.CROWD[n], G.RING[n] + 199, 3.45 + .25 * (i % 2)) for i, n in enumerate(G.RING)] + [frozen(G.CROWD[n], G.RING[n] + 95, 4.15 + .2 * (i % 2)) for i, n in enumerate(G.RING)]; keep = set(bpy.data.objects)
if when == ['faces']:      # everyone's face next to the lead's
    r = G.SC.render; r.resolution_x, r.resolution_y = 620, 700
    for o in bpy.data.objects: o.hide_render = o.type == 'EMPTY' or o.hide_render
    for i, (n, e) in enumerate([('lead', P.her)] + list(G.CROWD.items())):
        for q in [P.her] + list(G.CROWD.values()): q.arm.matrix_world = P.T((0, 0, -50))
        D = e.solve(P.bake(P.stand(0))); e.swing(D, None); e.put(D, ['rest', 'rest']); e.face('neutral'); e.arm.matrix_world = P.T((0, 0, 0)); h = D['head'] @ V((0, 0, .70)); rig.camera(h + V((.25, -1.55, .02)), h, 62, fstop=5.6, focus=h + V((0, -.1, 0))); r.filepath = f'{OUT}/{i}_{n}.png'; bpy.ops.render.render(write_still=True)
    when = []
for w in when:
    i, t = w.split(':'); i, t = int(i) - 1, float(t); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in keep and o.type != 'CAMERA']
    P.now.t = G.now.t = 0; at, flights = G.SHOTS[i][1](); P.now.t = G.now.t = t; [f.draw(t) for f in flights]; p, (face, kw), cam, *u = at(t)
    if u: [f.draw(u[0]) for f in flights]
    at(t); p = P.bake(p); D = P.her.solve(p); P.her.swing(D, None); P.her.put(D, [p.arm[s]['shape'] for s in 'RL']); P.her.face(face, **{k: v for k, v in kw.items() if v is not None}); [e.draw(t) for e in G.CROWD.values() if e.shown]
    eye = D['head'] @ V((0, -.10, .745)); rig.camera(cam[0], cam[1], cam[2], roll=cam[3]); bpy.context.view_layer.update(); k = world_to_camera_view(G.SC, G.SC.camera, eye)
    if not (0 < k.x < 1 and 0 < k.y < 1 and k.z > 0):      # she is not in the picture: focus on whoever is speaking
        faces = [(abs(q.x - .5), e) for e in [x.root @ V((0, -.10, 1.50)) for x in G.CROWD.values() if x.shown] for q in [world_to_camera_view(G.SC, G.SC.camera, e)] if q.z > 0 and q.z < 4 and 0 < q.x < 1]; eye = min(faces, key=lambda x: x[0])[1] if faces else V(cam[1])
    far = (V(cam[0]) - eye).length; rig.camera(cam[0], cam[1], cam[2], fstop=2.0 if far < 2.2 else 4.5, focus=eye, roll=cam[3]); G.SC.camera.data.clip_start = .02
    G.SC.render.filepath = f'{OUT}/s{i + 1:02d}_{t:05.2f}.png'; z = time.time(); bpy.ops.render.render(write_still=True); print('STILL', w, round(time.time() - z, 1), 's')
