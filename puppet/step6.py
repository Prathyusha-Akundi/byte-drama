"""Step 6: skeleton. Attaches every part of the step 5 model and saves the reusable puppet.blend."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from puppet import *
from mathutils import Matrix
HERE = os.path.dirname(os.path.abspath(__file__))
norm = lambda v: v / np.linalg.norm(v)

# ---------- hands and feet: MPFB's own joints and weights, put through the same reshaping as step 1 ----------
b, co, idx, J = body()
HS = importlib.import_module(next(m for m in sys.modules if m.endswith('.mpfb')) + '.services.humanservice').HumanService
A = HS.add_builtin_rig(b, 'game_engine'); k = 1.20 / J['neck'][2]; wrist0 = J['l-hand'] * k
F = {}
for f in ('thumb', 'index', 'middle', 'ring', 'pinky'):
    for i in (1, 2, 3):
        q = A.data.bones[f'{f}_0{i}_l']; F[f + str(i)] = [wrist0 + (np.array(p) * k - wrist0) * 1.12 for p in (q.head_local, q.tail_local)]
reshape(b, co, idx, J); names = {g.index: g.name for g in b.vertex_groups}
def rename(n):
    s = {'l': '.L', 'r': '.R'}[n[-1]]; n = n[:-2]
    return {'lowerarm': 'forearm', 'upperarm': 'forearm', 'clavicle': 'forearm', 'calf': 'shin', 'thigh': 'shin', 'ball': 'foot'}.get(n, n.replace('_0', '')) + s
HAND = [[(rename(names[g.group]), g.weight) for g in v.groups if names[g.group][-2:] in ('_l', '_r')] for v in b.data.vertices]

bpy.ops.wm.open_mainfile(filepath=HERE + '/step5/puppet_step5.blend')
D = bpy.data; S = bpy.context.scene; link = S.collection.objects.link
SH, EL, HA = V(.137, -.018, 1.125), V(.278, -.022, .973), V(.375, -.143, .865); HIP, KN, AN = V(.062, 0, .73), V(.068, -.008, .40), V(.070, 0, .06)

# ---------- bones ----------
arm = D.objects.new('Rig', D.armatures.new('Rig')); link(arm); bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
def bone(n, a, e, parent=None, z=None, deform=True):
    q = arm.data.edit_bones.new(n); q.head, q.tail = Vector(np.array(a, float)), Vector(np.array(e, float)); q.use_deform = deform
    if parent: q.parent = arm.data.edit_bones[parent]
    if z is not None: q.align_roll(Vector(np.array(z, float)))
    return q
bone('root', (0, 0, 0), (0, -.2, 0), deform=False)
for n, a, e, p in (('hips', .76, .86, 'root'), ('spine', .86, .99, 'hips'), ('chest', .99, 1.20, 'spine')): bone(n, (0, .012, a), (0, .012, e), p, (0, -1, 0))
bone('neck', (0, .024, 1.215), (0, .018, 1.335), 'chest', (0, -1, 0)); bone('head', (0, .018, 1.335), (0, .018, 1.60), 'neck', (0, -1, 0)); bone('hair', (0, .06, 1.30), (0, .06, 1.02), 'chest', (0, -1, 0), False)
for n, y, zs in (('dupattaF', -.075, (.98, .86, .72, .60)), ('dupattaB', .11, (.98, .86, .68))):
    for i in range(len(zs) - 1): bone(f'{n}{i + 1}', (-.085, y, zs[i]), (-.085, y, zs[i + 1]), ('spine', 'hips', n + '2')[i], (0, -1, 0))
palm = norm(np.cross(F['index1'][0] - F['pinky1'][0], F['middle1'][0] - HA)); bend = (F['middle3'][1] - F['middle1'][0]) - norm(F['middle1'][1] - F['middle1'][0]) * .06; palm *= np.sign(palm @ bend)
for s, m in (('.L', V(1, 1, 1)), ('.R', V(-1, 1, 1))):
    bone('upper_arm' + s, SH * m, EL * m, 'chest', (0, -1, 0)); bone('forearm' + s, EL * m, HA * m, 'upper_arm' + s, (0, -1, 0)); bone('hand' + s, HA * m, F['middle1'][0] * m, 'forearm' + s, palm * m)
    for f in ('thumb', 'index', 'middle', 'ring', 'pinky'):
        for i in (1, 2, 3):
            h, t = F[f + str(i)]; z = (F['ring1'][0] - h) if f == 'thumb' else palm
            bone(f + str(i) + s, h * m, t * m, f + str(i - 1) + s if i > 1 else 'hand' + s, z * m)
    bone('thigh' + s, HIP * m, KN * m, 'hips', (0, -1, 0)); bone('shin' + s, KN * m, AN * m, 'thigh' + s, (0, -1, 0)); bone('foot' + s, AN * m, AN * m + V(0, -.12, -.045), 'shin' + s, (0, 0, 1))
    bone('hand_ik' + s, HA * m, F['middle1'][0] * m, 'root', palm * m, False); bone('foot_ik' + s, AN * m, AN * m + V(0, -.12, -.045), 'root', (0, 0, 1), False)
bpy.ops.object.mode_set(mode='OBJECT'); arm.show_in_front = True; NAMES = [q.name for q in arm.data.bones]

# optional reach: 0 = pose the joints by hand, 1 = the hand or foot follows its *_ik bone
for limb, lower, end in (('arm', 'forearm', 'hand'), ('leg', 'shin', 'foot')):
    for s in '.L', '.R':
        prop = f'ik_{limb}{s}'; arm[prop] = 0.0; arm.id_properties_ui(prop).update(min=0, max=1)
        for owner, kind in ((lower, 'IK'), (end, 'COPY_ROTATION')):
            c = arm.pose.bones[owner + s].constraints.new(kind); c.target, c.subtarget = arm, f'{end}_ik{s}'
            if kind == 'IK': c.chain_count = 2
            d = c.driver_add('influence').driver; v = d.variables.new(); v.name = 'v'; v.targets[0].id = arm; v.targets[0].data_path = f'["{prop}"]'; d.expression = 'v'

# ---------- who follows which bone ----------
step = lambda a, b_, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b_ - a), 0, 1))
def torso(p):
    z = p[:, 2]; c = step(.93, 1.03, z); s = step(.80, .92, z) * (1 - c); return {'chest': c, 'spine': s, 'hips': 1 - c - s}
def split(w, side, frac, other):
    """Give part (frac) of the weights to other bones."""
    for n in w: w[n] = w[n] * (1 - frac)
    for n, v in other.items(): w[n + side] = w.get(n + side, 0) + v * frac
def kurta(p):
    w = torso(p); ax, z = np.abs(p[:, 0]), p[:, 2]
    q = p * V(1, 1, 1); q[:, 0] = ax; d = norm(EL - SH); fa = norm(HA - EL); bis = norm(d + fa)
    a = step(-.022, .034, ax - (.139 + .12 * (z - 1.12))) * np.maximum(step(.96, 1.04, z), step(.15, .18, ax) * step(.80, .88, z)); e = step(-.030, .030, (q - EL) @ bis)
    for s, on in (('.L', p[:, 0] > 0), ('.R', p[:, 0] <= 0)): split(w, s, a * on, {'upper_arm': 1 - e, 'forearm': e})
    return skirt(w, p)
def skirt(w, p):
    """Below the hips the cloth goes with the thighs, so it lies on her lap when she sits."""
    l = step(-.08, .08, p[:, 0]); split(w, '', step(.80, .67, p[:, 2]) * (.88 + .12 * step(.035, -.010, p[:, 1])), {'thigh.L': l, 'thigh.R': 1 - l}); return w
def trousers(p):
    z = p[:, 2]; hip = step(.70, .80, z); shin = step(.435, .365, z); L = p[:, 0] > 0; w = {'hips': hip}
    for s, on in (('.L', L), ('.R', ~L)): w['thigh' + s] = on * (1 - hip) * (1 - shin); w['shin' + s] = on * shin
    return w
def headw(p):
    z = p[:, 2]; h = np.maximum(step(1.275, 1.345, z), step(-.035, -.055, p[:, 1]) * (z > 1.28)); c = step(1.25, 1.21, z) * (1 - h); return {'head': h, 'chest': c, 'neck': 1 - h - c}
def dupatta(p):
    front = p[:, 1] < .02; z = p[:, 2]; w = {}
    for n, on, zs in (('dupattaF', front, (.98, .86, .72)), ('dupattaB', ~front, (.98, .86))):
        g = [step(a + .05, a - .05, z) for a in zs] + [np.zeros(len(p))]
        for i in range(len(zs)): w[f'{n}{i + 1}'] = on * (g[i] - g[i + 1])
    w['chest'] = np.clip(1 - sum(w.values()), 0, 1); return skirt(w, p)
shoes = lambda p: {'foot.L': (p[:, 0] > 0) * 1.0, 'foot.R': (p[:, 0] <= 0) * 1.0}
def coords(me): c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', c); return c.reshape(-1, 3)
def bind(o, w):
    for n, v in w.items():
        g = o.vertex_groups.new(name=n); v = np.round(np.broadcast_to(v, len(o.data.vertices)) * 64).astype(int)
        for u in np.unique(v[v > 0]): g.add(np.flatnonzero(v == u).tolist(), u / 64, 'REPLACE')
    md = o.modifiers.new('Rig', 'ARMATURE'); md.object = arm; o.modifiers.move(len(o.modifiers) - 1, 0)
blade = lambda o: np.repeat(coords(o.data)[::5], 5, 0)                 # each little hair moves as one piece, with its root
O = D.objects
st = O['Stitches']; bpy.ops.object.select_all(action='DESELECT'); st.select_set(True); bpy.context.view_layer.objects.active = st; bpy.ops.object.convert(target='MESH')
for n, f in (('Kurta', kurta), ('Stitches', kurta), ('Trousers', trousers), ('Shoes', shoes), ('Head', headw), ('Dupatta', dupatta)): bind(O[n], f(coords(O[n].data)))
for n, f in (('KurtaLint', kurta), ('TrouserLint', trousers), ('Fuzz', headw), ('DupattaLint', dupatta)): bind(O[n], f(blade(O[n])))
ta = O['Tassels']; c = np.empty(len(ta.data.points) * 3, np.float32); ta.data.attributes['position'].data.foreach_get('vector', c); c = c.reshape(-1, 12, 3); m = len(c)     # tassel threads become thin three-sided tubes
ring = .00030 * np.array([(np.cos(a), np.sin(a), 0) for a in (0, 2.1, 4.2)]); v = (c[:, :, None] + ring).reshape(-1, 3); i = (np.arange(m)[:, None, None] * 36 + np.arange(11)[None, :, None] * 3 + np.arange(3)).ravel(); j = i - i % 3 + (i + 1) % 3
me = D.meshes.new('TasselThreads'); me.from_pydata(v.tolist(), [], np.stack([i, j, j + 3, i + 3], 1).tolist()); me.shade_smooth(); me.materials.append(ta.data.materials[0]); O.remove(ta); ta = O.new('Tassels', me); link(ta); bind(ta, dupatta(np.repeat(c[:, 0], 36, 0)))
def table(rows):
    w = {}
    for i, r in enumerate(rows):
        t = sum(x for _, x in r) or 1
        for n, x in r: w.setdefault(n, np.zeros(len(rows)))[i] += x / t
    return w
assert len(HAND) == len(O['Body'].data.vertices); bind(O['Body'], table(HAND))
from mathutils.kdtree import KDTree
bc = coords(O['Body'].data); kd = KDTree(len(bc)); [kd.insert(c, i) for i, c in enumerate(bc)]; kd.balance()
near = [HAND[kd.find(c)[1]] for c in coords(O['ArmFuzz'].data)[::5]]; bind(O['ArmFuzz'], table([r for r in near for _ in range(5)]))

def ride(o, n):
    """Rigid parts sit on one bone."""
    q = arm.data.bones[n]; o.parent, o.parent_type, o.parent_bone = arm, 'BONE', n; o.matrix_parent_inverse = (q.matrix_local @ Matrix.Translation((0, q.length, 0))).inverted()
for o in list(O):
    if o.name.split('.')[0] in ('Brow', 'BrowHair', 'Eye', 'LidUpper', 'LidLower', 'Bindi'): ride(o, 'head')
    if o.name.startswith('Button.'): ride(o, 'chest')
    if o.name.startswith('Bangle'): ride(o, 'forearm.' + o.name[7])

# ---------- hair: strands blend between two bones ----------
def follow(a, b_):
    G = D.node_groups.new('Follow', 'GeometryNodeTree'); G.is_modifier = True
    for io in ('INPUT', 'OUTPUT'): G.interface.new_socket('Geometry', in_out=io, socket_type='NodeSocketGeometry')
    N, L = G.nodes.new, G.links.new; at = N('GeometryNodeInputNamedAttribute'); at.inputs[0].default_value = 'follow_b'
    mix = N('ShaderNodeMix'); mix.data_type = 'VECTOR'; L(at.outputs[0], mix.inputs[0]); pos = N('GeometryNodeInputPosition')
    for o, sock in zip((a, b_), [i for i in mix.inputs if i.type == 'VECTOR' and i.name in 'AB']):
        inf = N('GeometryNodeObjectInfo'); inf.inputs['Object'].default_value = o; tp = N('FunctionNodeTransformPoint')
        L(pos.outputs[0], tp.inputs[0]); L(inf.outputs['Transform'], tp.inputs[1]); L(tp.outputs[0], sock)
    sp = N('GeometryNodeSetPosition'); L(N('NodeGroupInput').outputs[0], sp.inputs['Geometry']); L(next(o for o in mix.outputs if o.type == 'VECTOR'), sp.inputs['Position']); L(sp.outputs[0], N('NodeGroupOutput').inputs[0]); return G
def anchor(n): e = O.new('follow_' + n, None); link(e); e.empty_display_size = .02; ride(e, n); return e
def strands(o, a, b_, f):
    o.parent = None; o.matrix_world = Matrix(); c = o.data; p = np.empty(len(c.points) * 3, np.float32); c.attributes['position'].data.foreach_get('vector', p)
    c.attributes.new('follow_b', 'FLOAT', 'POINT').data.foreach_set('value', f(p.reshape(-1, 3)).astype(np.float32))
    o.modifiers.new('Follow', 'NODES').node_group = follow(a, b_)
hd, hr = anchor('head'), anchor('hair')
for n in ('Hair', 'HairFrizz'): strands(O[n], hd, hr, lambda p: step(1.37, 1.10, p[:, 2]))

# ---------- one collection for her, one for the studio, everything inside a single file ----------
col = {n: D.collections.new(n) for n in ('Puppet', 'Studio')}
for c in col.values(): S.collection.children.link(c)
studio_ = {'cam', 'lights', 'Backdrop'} | {o.name for o in O if o.type == 'LIGHT'}
for o in list(O):
    for c in list(o.users_collection): c.objects.unlink(o)
    col['Studio' if o.name in studio_ else 'Puppet'].objects.link(o)
S.render.resolution_x, S.render.resolution_y, S.render.fps, S.cycles.samples, S.render.use_persistent_data = 1080, 1920, 30, 64, True
bpy.ops.file.pack_all(); bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=HERE + '/puppet.blend', compress=True); print('SAVED', len(col['Puppet'].objects), 'parts', len(NAMES), 'bones')
