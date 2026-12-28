"""Step 2: face controls. Every slider is a property on the object 'Face'."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from puppet import *
import bmesh

HERE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=HERE + '/step1/puppet_step1.blend')
D = bpy.data
head = D.objects['Head']
MZ, MW = HZ - .0965, .0165           # mouth height and half width

face = D.objects.new('Face', None); bpy.context.collection.objects.link(face)
face.empty_display_size = .05; face.location = (.25, 0, HZ)
SLIDERS = {  # name: (min, max, what it does)
    'brow_raise': (-1, 1, 'both brows up / down'), 'brow_inner': (-1, 1, 'inner ends up (worry) / down (frown)'),
    'brow_outer': (-1, 1, 'outer ends up / down'), 'brow_squeeze': (-1, 1, 'brows together / apart'),
    'lid_upper': (0, 1, 'upper lids close'), 'lid_lower': (0, 1, 'lower lids rise'), 'lid_tilt': (-1, 1, 'outer corners droop / lift'),
    'mouth_smile': (-1, 1, 'corners up / down'), 'mouth_width': (-1, 1, 'wider / narrower'), 'mouth_open': (0, 1, 'opens for speech')}
for n, (lo, hi, tip) in SLIDERS.items():
    face[n] = 0.0; face.id_properties_ui(n).update(min=lo, max=hi, description=tip)

def drive(target, path, expr, names, index=-1):
    d = (target.driver_add(path, index) if index >= 0 else target.driver_add(path)).driver
    d.type = 'SCRIPTED'
    for n in names:
        v = d.variables.new(); v.name = n; v.targets[0].id = face; v.targets[0].data_path = f'["{n}"]'
    d.expression = expr
def coords(o):
    c = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', c); return c.reshape(-1, 3)
def key(o, name, co, lo=-1):
    if not o.data.shape_keys: o.shape_key_add(name='Basis')
    k = o.shape_key_add(name=name, from_mix=False); k.slider_min, k.slider_max = lo, 1
    k.data.foreach_set('co', co.astype(np.float32).ravel()); drive(k, 'value', name, [name])
def grad(p, h=4e-4):
    e = np.eye(3, dtype=np.float32) * h
    return np.stack([head_field(p + e[i]) - head_field(p - e[i]) for i in range(3)], -1) / (2 * h)

# ---------- mouth: finer mesh around the lips, then moves ----------
bpy.context.view_layer.objects.active = head
bpy.ops.object.modifier_apply(modifier='smooth')
b = bmesh.new(); b.from_mesh(head.data)
near = [f for f in b.faces if abs(f.calc_center_median().x) < .026 and abs(f.calc_center_median().z - MZ) < .012 and f.calc_center_median().y < -.05]
bmesh.ops.subdivide_edges(b, edges=list({e for f in near for e in f.edges}), cuts=2, use_grid_fill=True)
b.to_mesh(head.data); b.free(); head.data.shade_smooth()
co = coords(head)
sel = (np.abs(co[:, 0]) < .028) & (np.abs(co[:, 2] - MZ) < .015) & (co[:, 1] < -.05)
p = co[sel]
for _ in range(6):
    g = grad(p); p = p - np.clip(head_field(p), -.001, .001)[:, None] * g / np.maximum((g * g).sum(-1), .2)[:, None] * .8
co[sel] = p; head.data.vertices.foreach_set('co', co.ravel()); head.data.update()

x, y, z = co.T; ax, sx = np.abs(x), np.sign(x); front = np.clip(-(y + .02) / .03, 0, 1)
t = np.minimum(ax / MW, 1.15); side = np.exp(-(np.maximum(ax - MW * 1.15, 0) / .017)**2) * front
band = np.exp(-((z - MZ) / .020)**2)
lift = t**2 * side * band
cheek = np.exp(-((ax - .040) / .020)**2 - ((z - (HZ - .050)) / .020)**2) * front
c = co.copy(); c[:, 2] += .0085 * lift + .004 * cheek - .0012 * (1 - np.minimum(t, 1)**2) * side * band
c[:, 0] += sx * (.0035 * lift + .001 * cheek); c[:, 1] += .0022 * lift - .0035 * cheek
key(head, 'mouth_smile', c)
c = co.copy(); c[:, 0] += sx * .0055 * np.minimum(t, 1.15) * side * band; c[:, 1] += .0015 * lift
key(head, 'mouth_width', c)
line = MZ + 2.5 * x**2
o = np.sqrt(np.clip(1 - (x / (MW * 1.02))**2, 0, 1)) * front
dz = z - line
groove = np.clip((.0015 - np.hypot(np.maximum(ax - MW * .93, 0), dz)) / .0008, 0, 1) * (y < -.05)
c = co.copy()
up, down = np.exp(-(np.maximum(dz, 0) / .008)**2), np.exp(-(np.minimum(dz, 0) / .028)**2)
s = np.clip(dz / .0007, -1, 1)
c[:, 2] += o * np.where(s > 0, .0028 * s * up, .0085 * s * down)
c[:, 1] += o * .016 * groove
key(head, 'mouth_open', c, 0)
a = head.data.attributes.new('mouth_inside', 'FLOAT', 'POINT'); a.data.foreach_set('value', groove.astype(np.float32))

m = head.data.materials[0] = head.data.materials[0].copy(); m.name = 'head'   # dark inside the mouth
nt = m.node_tree; pb = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'mouth_inside'
rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = pb.inputs['Base Color'].default_value; rp.color_ramp.elements[0].position = .05
rp.color_ramp.elements[1].color = (.03, .03, .03, 1); rp.color_ramp.elements[1].position = .30
nt.links.new(at.outputs['Fac'], rp.inputs[0]); nt.links.new(rp.outputs[0], pb.inputs['Base Color'])

# ---------- brows: thin strips that follow the forehead ----------
def on_face(px, pz):
    yy = np.linspace(-.14, -.03, 1500, dtype=np.float32)
    P = np.stack(np.broadcast_arrays(px[:, None], yy[None], pz[:, None]), -1).astype(np.float32)
    return yy[np.argmax(head_field(P) < 0, 1)]
N, M = 40, 12
u = np.linspace(0, 1, N)
def brow(sgn, raise_=0, inner=0, outer=0, squeeze=0):
    X = .024 + .037 * u - .0055 * squeeze * (1 - u * .6)
    Z = HZ + .031 + .0055 * np.sin(np.pi * u**.85) - .004 * u + .009 * raise_ + .0115 * inner * (1 - u)**1.6 + .009 * outer * u**1.6
    Y = on_face(X, Z)
    path = np.stack([X * sgn, Y - .0002, Z], -1)
    nrm = grad(path.astype(np.float32)); nrm /= np.linalg.norm(nrm, axis=-1, keepdims=True)
    tan = np.gradient(path, axis=0); tan /= np.linalg.norm(tan, axis=-1, keepdims=True); up = np.cross(tan, nrm)
    w = .0026 * np.clip(np.sin(np.pi * np.clip(u * .90 + .09, 0, 1)), 0, 1)**.6
    a = np.linspace(0, 2 * np.pi, M, endpoint=False)
    return (path[:, None] + up[:, None] * (np.cos(a)[None] * w[:, None])[..., None] + nrm[:, None] * (np.sin(a)[None] * w[:, None] * .55)[..., None]).reshape(-1, 3)
felt = clay('brow', .035, .95)
for sgn, nm in ((1, 'L'), (-1, 'R')):
    q = [(i * M + j, i * M + (j + 1) % M, (i + 1) * M + (j + 1) % M, (i + 1) * M + j) for i in range(N - 1) for j in range(M)]
    q += [tuple(range(M)), tuple(range((N - 1) * M, N * M))]
    me = D.meshes.new('Brow.' + nm); me.from_pydata(brow(sgn).tolist(), [], q); me.shade_smooth()
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ob = D.objects.new('Brow.' + nm, me); bpy.context.collection.objects.link(ob); me.materials.append(felt)
    for n, kw in (('brow_raise', 'raise_'), ('brow_inner', 'inner'), ('brow_outer', 'outer'), ('brow_squeeze', 'squeeze')):
        key(ob, n, brow(sgn, **{kw: 1}))

# ---------- eyelids: thin shells that turn around each bead ----------
skin = D.objects['Body'].data.materials[0]
for sgn, nm in ((1, 'L'), (-1, 'R')):
    eye = D.objects['Eye.' + nm]; c = np.array(eye.location, np.float32)
    g = grad(np.array([[c[0], c[1] - .006, c[2]]], np.float32))[0]; yaw = np.arctan2(g[0], -g[1]) * .8
    for part, up in (('Upper', 1), ('Lower', -1)):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=48, radius=BEAD * 1.10)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z * up < -1e-5], context='VERTS')
        me = D.meshes.new(f'Lid{part}.{nm}'); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(skin)
        lid = D.objects.new(me.name, me); bpy.context.collection.objects.link(lid); lid.location = c
        so = lid.modifiers.new('thick', 'SOLIDIFY'); so.thickness = .0009; so.offset = 1
        bv = lid.modifiers.new('round', 'BEVEL'); bv.width = .0004; bv.segments = 3
        lid.rotation_euler.z = yaw
        if up > 0: drive(lid, 'rotation_euler', '-1.45 + 1.97 * lid_upper', ['lid_upper'], 0)
        else: drive(lid, 'rotation_euler', '1.45 - 1.00 * lid_lower', ['lid_lower'], 0)
        drive(lid, 'rotation_euler', f'{.38 * sgn * (1 if up > 0 else .4)} * lid_tilt', ['lid_tilt'], 1)

# ---------- expressions ----------
LOOKS = {
    'neutral': {},
    'worried': dict(brow_inner=1, brow_raise=.35, brow_squeeze=.6, brow_outer=-.25, lid_upper=.05, lid_lower=.25, lid_tilt=.5, mouth_smile=-.5, mouth_width=-.5),
    'lonely': dict(brow_inner=.40, brow_raise=-.35, brow_outer=-.5, lid_upper=.56, lid_tilt=.6, mouth_smile=-.22, mouth_width=-.1),
    'steady': dict(brow_inner=-.25, brow_raise=-.2, brow_outer=.1, lid_upper=.30, lid_lower=.35, mouth_smile=.12, mouth_width=.2),
    'smiling': dict(brow_raise=.45, brow_inner=.15, lid_upper=.12, lid_lower=.8, mouth_smile=.85, mouth_width=.6),
    'blink': dict(lid_upper=1, lid_lower=1), 'speaking': dict(mouth_open=.8, brow_raise=.2)}
def wear(name):
    for n in SLIDERS: face[n] = float(LOOKS[name].get(n, 0))
    face.update_tag(); bpy.context.view_layer.update()
if __name__ == '__main__':
    cam, rig = D.objects['cam'], D.objects['lights']; studio_device()
    for n in LOOKS:
        wear(n)
        shoot(cam, rig, n, 0, 1.45, .46, 700, 800)
        if n in ('worried', 'lonely', 'steady', 'smiling'): shoot(cam, rig, n + '_34', 35, 1.45, .46, 700, 800)
    wear('neutral'); bpy.ops.wm.save_as_mainfile(filepath=OUT + '/puppet_step2.blend')
