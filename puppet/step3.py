"""Step 3: curly hair, parted on her right and swept over her left shoulder (+X).
Guide locks fall around head and shoulders; fine strands curl around them."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from puppet import *
import bmesh
from mathutils.kdtree import KDTree

HERE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=HERE + '/step2/puppet_step2.blend')
D = bpy.data; R = np.random.default_rng(7); head = D.objects['Head']
GUIDES, STRANDS, K = 460, 44000, 96
PART = -.034
norm = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

def body_field(p):
    z = p[..., 2]; w, d = np.interp(z, STA[:, 0], STA[:, 1]), np.interp(z, STA[:, 0], STA[:, 2])
    t = (np.sqrt((p[..., 0] / w)**2 + ((p[..., 1] - .014) / d)**2) - 1) * np.minimum(w, d)
    t = np.maximum(t, z - 1.245)
    q = p.copy(); q[..., 0] = np.abs(q[..., 0])
    return smin(t, cone(q, (.115, -.018, 1.119), (.278, -.022, .973), .045, .036), .035)
def solid(p): p = p.astype(np.float32); return np.minimum(head_field(p), body_field(p))
def grad(p, h=5e-4):
    e = np.eye(3, dtype=np.float32) * h
    return norm(np.stack([solid(p + e[i]) - solid(p - e[i]) for i in range(3)], -1))
EAR = V(-.108, -.012, HZ - .014), V(.036, .040, .044)      # her right ear stays clear
def clear_face(p):
    n = (p - EAR[0]) / EAR[1]; inside = np.linalg.norm(n, axis=-1) < 1
    back = EAR[0][1] + EAR[1][1] * np.sqrt(np.clip(1 - n[..., 0]**2 - n[..., 2]**2, 0, 1))
    p[..., 1] = np.where(inside, p[..., 1] + (back - p[..., 1]) * .5, p[..., 1])
    lim = np.interp(p[..., 2] - HZ, [-.27, -.22, -.12, .03, .066, .086], [.030, .048, .066, .078, .058, 0]) * np.clip((-.005 - p[..., 1]) / .03, 0, 1)
    x = p[..., 0]; p[..., 0] = np.where(np.abs(x) < lim, x + (np.where(x > np.where(p[..., 2] > HZ + .05, PART, 0), 1, -1) * lim - x) * .6, x); return p

# ---------- where hair grows ----------
A = np.radians([0, 25, 45, 62, 80, 98, 118, 145, 180]); H = [.090, .086, .072, .046, .022, .032, -.010, -.075, -.085]
def hairline(co):                                          # > 0 inside the scalp
    ang = np.abs(np.arctan2(co[:, 0], -(co[:, 1] - .012)))
    return co[:, 2] - HZ - np.interp(ang, A, H)
me = head.data
co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
inside = hairline(co) 
at = me.attributes.new('scalp', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.clip((inside - .004) / .012, 0, 1).astype(np.float32))
me.calc_loop_triangles()
tri = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', tri); tri = tri.reshape(-1, 3)
ear = np.abs(co[:, 0]) > .0905
tri = tri[(inside[tri] > 0).all(1) & ~ear[tri].any(1)]
edge = np.clip(inside[tri].mean(1) / .010, .12, 1)              # sparser at the hairline
area = np.linalg.norm(np.cross(co[tri[:, 1]] - co[tri[:, 0]], co[tri[:, 2]] - co[tri[:, 0]]), axis=1)
def roots(n):
    t = tri[R.choice(len(tri), n, p=area * edge / (area * edge).sum())]; r = R.random((n, 2)); r[r.sum(1) > 1] = 1 - r[r.sum(1) > 1]
    return (co[t[:, 0]] + r[:, :1] * (co[t[:, 1]] - co[t[:, 0]]) + r[:, 1:] * (co[t[:, 2]] - co[t[:, 0]])).astype(np.float32)

# ---------- guide locks: grow step by step, falling and sliding over head and shoulders ----------
def grow(r):
    n = len(r); left = r[:, 0] > PART; side = np.where(left, 1, -1); high = np.clip((r[:, 2] - HZ + .08) / .23, 0, 1)
    length = .47 + .10 * high + R.uniform(-.06, .05, n) + .09 * left * np.clip((.05 - r[:, 1]) / .12, 0, 1); ds = (length / (K - 1))[:, None]
    fr = np.clip((.05 - r[:, 1]) / .12, 0, 1); parted = np.clip((.065 - r[:, 1]) / .05, 0, 1)
    v = np.stack([side * parted * (.6 + .5 * fr) + r[:, 0] * 5 * (1 - parted), np.where(left, .30, .45 + .65 * fr), -.7 + .9 * fr], -1)
    v = norm(v - (v * grad(r)).sum(-1, keepdims=True) * grad(r) + grad(r) * (.15 + .35 * high * left)[:, None])
    lay = .006 + (.012 + .030 * high) * R.uniform(.15, 1.15, n) * np.where(left, 1.15, .85)      # fills the whole volume
    forward = np.where(left, R.random(n) < .80 - .5 * (1 - fr), False)
    goal = np.where(fr > .2, side * np.where(left, R.uniform(.055, .165, n), R.uniform(.05, .135, n)), np.clip(r[:, 0] * 1.3 + R.normal(size=n) * .03, -.13, .14))
    p = r.copy(); path = [p.copy()]
    for i in range(1, K):
        t = i / (K - 1); low = np.clip((HZ - .02 - p[:, 2]) / .06, 0, 1); q = 40 / K                    # q: same fall at any step count
        pull = np.zeros_like(p); pull[:, 2] = -.24
        pull[:, 1] += np.where(left, .10, .20) * np.clip((np.where(left, .0, .045) - p[:, 1]) / .05, 0, 1) * (1 - low * ~left)
        pull[:, 1] -= .16 * np.clip((HZ - .11 - p[:, 2]) / .06, 0, 1) * (forward & (p[:, 0] > 0)) * np.clip((p[:, 1] + .085) / .05, 0, 1)
        pull[:, 0] += .13 * low * np.clip((goal - p[:, 0]) / .03, -1, 1)
        pull[:, 1] += .10 * low * (p[:, 0] < 0) * np.clip((.06 - p[:, 1]) / .04, 0, 1)
        v = norm(v * (1 - .22 * q) + pull * q); p = p + v * ds
        off = lay * np.minimum(t * 2.6, 1)
        for _ in range(2):
            d = solid(p); g = grad(p); hit = np.maximum(off - d, 0)[:, None]
            p = p + g * hit; v = norm(np.where(hit > 0, v - np.minimum((v * g).sum(-1, keepdims=True), 0) * g, v))
        p = clear_face(p); path.append(p.copy())
    return np.stack(path, 1)
t0 = time.time()
groot = roots(GUIDES * 6)                                   # spread evenly: keep the farthest points
keep = [0]; dist = np.linalg.norm(groot - groot[0], axis=1)
for _ in range(GUIDES - 1): k = int(dist.argmax()); keep.append(k); dist = np.minimum(dist, np.linalg.norm(groot - groot[k], axis=1))
groot = groot[keep]; G = grow(groot)

# ---------- strands ----------
T = np.linspace(0, 1, K, dtype=np.float32)
def smooth_noise(n, knots):                                 # one soft random curve per strand
    a = R.normal(size=(n, knots + 1, 3)).astype(np.float32); x = T * (knots - 1e-3); i = x.astype(int); f = (x - i)[None, :, None]; f = f * f * (3 - 2 * f)
    return a[:, i] * (1 - f) + a[:, i + 1] * f
def frames(P):
    t = norm(np.gradient(P, axis=1)); a = norm(np.cross(t, V(.13, .97, .2))); return a, np.cross(t, a)
SUB = 8
Ga, Gb = frames(G)
suba = R.uniform(0, 2 * np.pi, (GUIDES, SUB)); subr = np.sqrt(R.random((GUIDES, SUB))); ph = R.uniform(0, 2 * np.pi, (GUIDES, SUB)); fq = R.uniform(6.0, 8.8, (GUIDES, 1)) + R.normal(size=(GUIDES, SUB)) * 1.1
cr = R.uniform(.0075, .0135, (GUIDES, SUB)); hand = np.where(R.random((GUIDES, SUB)) < .5, 1, -1)
kd = KDTree(GUIDES)
for i, r in enumerate(groot): kd.insert(r, i)
kd.balance()
def strands(n, loose):
    r = roots(n); near = []
    for q, s in zip(r, R.integers(0, 12, n)):               # mostly the nearest lock on the same side of the parting
        c = [k for _, k, _ in kd.find_n(q, 4) if (groot[k][0] > PART) == (q[0] > PART) or q[1] > .055] or [kd.find(q)[1]]
        near.append(c[min(int(s >= 8), len(c) - 1)])
    g = np.array(near); s = R.integers(0, SUB, n)
    tie = np.clip(T / .55, 0, 1); tie = (tie * tie * (3 - 2 * tie))[None, :, None]
    P = G[g] + (r - groot[g])[:, None] * (1 - tie * (.55 if loose else .92))
    body = (np.minimum(T * 3, 1) * (1 - .45 * T**2))[None]    # locks taper at the ends
    a = suba[g, s][:, None]; rad = .0150 * subr[g, s][:, None] * body
    ang = 2 * np.pi * T[None]**R.uniform(.85, 1.2, (GUIDES, SUB))[g, s][:, None] * fq[g, s][:, None] + ph[g, s][:, None] + R.normal(size=(n, 1)) * (.9 if loose else .17)   # ringlets
    curl = cr[g, s][:, None] * np.clip(T * 3.2 - .28, 0, 1)[None] * (1 + .15 * R.normal(size=(n, 1)))
    P = P + Ga[g] * (np.cos(a) * rad + np.cos(ang) * curl)[..., None] + Gb[g] * (np.sin(a) * rad + hand[g, s][:, None] * np.sin(ang) * curl)[..., None]
    P = P + R.normal(size=(n, 1, 3)) * .0011 * body[..., None]
    f = np.clip(T * 2.2 - .06, 0, 1)[None, :, None]
    P = P + smooth_noise(n, 22) * (.0013 if loose else .0009) * f + smooth_noise(n, 9) * (.0036 if loose else .0012) * f + smooth_noise(n, 4) * (.011 if loose else .0018) * f * (T[None, :, None] * .8 + .2)
    cut = R.uniform(.45, 1.0, n) if loose else 1 - .22 * R.random(n)**2      # uneven ends
    i = T[None] * cut[:, None] * (K - 1); lo = np.minimum(i.astype(int), K - 2); w = (i - lo)[..., None]
    P = np.take_along_axis(P, lo[..., None], 1) * (1 - w) + np.take_along_axis(P, lo[..., None] + 1, 1) * w
    P[:, 0] = r
    for _ in range(2):
        d = solid(P); hit = (d < .0012) & (T[None] > .02); q = P[hit]
        P[hit] = q + grad(q) * (.0012 - d[hit])[:, None]
    P[:, 2:] = clear_face(P[:, 2:]); P[:, 0] = r
    return P.astype(np.float32)
main, fly = strands(int(STRANDS * .91), False), strands(int(STRANDS * .09), True)
# baby hairs along the hairline
r = roots(60000); hl = hairline(r); r = r[(hl < .009) & (r[:, 1] < .02)][:1800]; n = len(r)
v = norm(np.stack([np.where(r[:, 0] > PART, .8, -.8), np.full(n, .9), np.full(n, .25)], -1) + R.normal(size=(n, 3)) * .35)
v = norm(v - (v * grad(r)).sum(-1, keepdims=True) * grad(r) + grad(r) * .22); L = R.uniform(.008, .026, n)[:, None, None]
baby = (r[:, None] + v[:, None] * T[None, :, None] * L + smooth_noise(n, 3) * .0012 * T[None, :, None]).astype(np.float32); baby[:, 0] = r

P = np.concatenate([main, fly, baby]); N = len(P)
hc = D.hair_curves.new('Hair'); hc.add_curves([K] * N)
hc.attributes['position'].data.foreach_set('vector', P.ravel())
thick = np.concatenate([np.full(len(main), .00020), np.full(len(fly), .00013), np.full(n, .00011)]) * R.uniform(.75, 1.25, N)
rad = (thick[:, None] * (1 - .72 * T[None]**2)).astype(np.float32)
(hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT')).data.foreach_set('value', rad.ravel())
hair = D.objects.new('Hair', hc); bpy.context.collection.objects.link(hair); hc.surface = head; hair.parent = head
print(f'HAIR {N} strands, {N * K} points, {time.time() - t0:.1f}s')

m = D.materials.new('hair'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
o = nt.nodes.new('ShaderNodeOutputMaterial'); h = nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization = 'COLOR'; h.inputs['Color'].default_value = (.0022, .0019, .0021, 1)
for k, val in (('Roughness', .30), ('Radial Roughness', .55), ('Random Color', .05), ('Random Roughness', .3)):
    if k in h.inputs: h.inputs[k].default_value = val
nt.links.new(h.outputs[0], o.inputs[0]); hc.materials.append(m)

# dark scalp under the hair
nt = head.data.materials[0].node_tree; pb = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
src = pb.inputs['Base Color'].links[0].from_socket
at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'scalp'
mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; ca = [s for s in mx.inputs if s.type == 'RGBA']
nt.links.new(at.outputs['Fac'], mx.inputs[0]); nt.links.new(src, ca[0]); ca[1].default_value = (.012, .010, .009, 1)
nt.links.new(next(s for s in mx.outputs if s.type == 'RGBA'), pb.inputs['Base Color'])

# ---------- brow hairs: tiny cones that follow every brow slider ----------
def brow_hairs(ring, u, s, du, ds_, lift):
    c = ring.mean(1); up = (ring[:, 0] - ring[:, 6]) / 2; nn = norm((ring[:, 3] - ring[:, 9]) / 2)
    at_ = lambda A_, uu: np.stack([np.interp(uu, np.linspace(0, 1, len(A_)), A_[:, k]) for k in range(3)], -1)
    pts = []
    for t in np.linspace(0, 1, 4):
        uu = np.clip(u + du * t, 0, 1); pts.append(at_(c, uu) + at_(up, uu) * (s + ds_ * t)[:, None] + at_(nn, uu) * (.0006 + lift * np.sin(t * 2.2))[:, None])
    C = np.stack(pts, 1); w = (.00016 * np.array([.45, 1, .75, .1]))[None, :, None]
    a, b = at_(norm(up), u)[:, None], at_(nn, u)[:, None]
    return np.stack([C + w * (np.cos(q) * a + np.sin(q) * b) for q in (0, 2.1, 4.2)], 2).reshape(-1, 3)
for nm in 'LR':
    ob = D.objects['Brow.' + nm]; n = 420; u = R.random(n)**.9 * .93; s = R.uniform(-1, .9, n)
    arg = (u, s, R.uniform(.09, .17, n), R.uniform(-.1, .7, n) * (1 - u * .7), R.uniform(.0004, .0011, n))
    keys = {k.name: np.array([q.co[:] for q in k.data]).reshape(-1, 12, 3) for k in ob.data.shape_keys.key_blocks}
    F = [(h * 12 + i * 3 + j, h * 12 + i * 3 + (j + 1) % 3, h * 12 + i * 3 + 3 + (j + 1) % 3, h * 12 + i * 3 + 3 + j) for h in range(n) for i in range(3) for j in range(3)]
    mb = D.meshes.new('BrowHair.' + nm); mb.from_pydata(brow_hairs(keys['Basis'], *arg).tolist(), [], F); mb.shade_smooth()
    bh = D.objects.new(mb.name, mb); bpy.context.collection.objects.link(bh); mb.materials.append(ob.data.materials[0]); bh.shape_key_add(name='Basis')
    for k, ring in keys.items():
        if k == 'Basis': continue
        sk = bh.shape_key_add(name=k, from_mix=False); sk.slider_min = -1; sk.data.foreach_set('co', brow_hairs(ring, *arg).astype(np.float32).ravel())
        d = sk.driver_add('value').driver; d.type = 'SCRIPTED'; vv = d.variables.new(); vv.name = k
        vv.targets[0].id = D.objects['Face']; vv.targets[0].data_path = f'["{k}"]'; d.expression = k
    # the strip stays only as a thin shadow under the hairs
    for k in ob.data.shape_keys.key_blocks:
        q = np.array([c.co[:] for c in k.data]).reshape(-1, 12, 3); c = q.mean(1, keepdims=True); k.data.foreach_set('co', (c + (q - c) * .22).astype(np.float32).ravel())
    ob.data.update()

if __name__ == '__main__':
    cam, rig = D.objects['cam'], D.objects['lights']; studio_device()
    for l in D.lights:
        if l.energy > 44 and l.energy < 90: l.energy *= .55     # softer backlights for black hair
    
    for n, d in (('front', 0), ('threequarter', 35), ('side', 90), ('back', 180)):
        shoot(cam, rig, 'face_' + n, d, 1.34, .78, 760, 900)
    for n, d in (('front', 0), ('back', 150)): shoot(cam, rig, 'full_' + n, d, .83, 1.86, 800, 1200)
    shoot(cam, rig, 'close', 24, 1.52, .27, 900, 1000, (0, -.03))
    F = D.objects['Face']; look = dict(brow_inner=1, brow_raise=.35, brow_squeeze=.6, brow_outer=-.25, lid_lower=.25, lid_tilt=.5, mouth_smile=-.5, mouth_width=-.5)
    for k, v in look.items(): F[k] = float(v)
    F.update_tag(); shoot(cam, rig, 'worried', 20, 1.44, .5, 900, 1000)
    for k in look: F[k] = 0.0
    F.update_tag(); bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=OUT + '/puppet_step3.blend')
