"""Step 4: colours and materials. Skin, scanned cotton, block print, seams, buttons, dupatta, bangles, bindi."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from puppet import *
import bmesh
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=HERE + '/step3/puppet_step3.blend')
D = bpy.data; R = np.random.default_rng(11); link = bpy.context.collection.objects.link
MZ, MW = HZ - .0965, .0165
SH, EL, HA = V(.115, -.018, 1.119), V(.278, -.022, .973), V(.375, -.143, .865)   # sleeve start, elbow, wrist
norm = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def srgb(h): c = np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)]) / 255; return (*np.where(c < .04045, c / 12.92, ((c + .055) / 1.055)**2.4), 1)
def coords(me): c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', c); return c.reshape(-1, 3)
def attr(me, name, v):
    a = me.attributes.get(name) or me.attributes.new(name, 'FLOAT', 'POINT'); a.data.foreach_set('value', v.astype(np.float32))

# ---------- shader shorthand ----------
class Mat:
    def __init__(s, name, rough=.8, **inputs):
        s.m = D.materials.new(name); s.m.use_nodes = True; s.nt = s.m.node_tree
        s.p = next(n for n in s.nt.nodes if n.type == 'BSDF_PRINCIPLED'); s.set(Roughness=rough, **inputs)
    def set(s, **kw):
        for k, v in kw.items(): s.put(v, s.p.inputs[k.replace('_', ' ')])
    def put(s, v, sock):
        if isinstance(v, bpy.types.NodeSocket): s.nt.links.new(v, sock)
        else: sock.default_value = v
    def node(s, kind, out=0, props={}, **inp):
        n = s.nt.nodes.new('ShaderNode' + kind)
        for k, v in props.items(): setattr(n, k, v)
        for k, v in inp.items(): s.put(v, n.inputs[int(k[1:])] if k[0] == '_' else n.inputs[k.replace('_', ' ')])
        return n.outputs[out]
    def math(s, op, a, b=0.0): return s.node('Math', props=dict(operation=op), _0=a, _1=b)
    def attr(s, n): return s.node('Attribute', 'Fac', dict(attribute_name=n))
    def ramp(s, v, lo, hi): return s.node('MapRange', props=dict(interpolation_type='SMOOTHSTEP'), _0=v, _1=lo, _2=hi)
    def mix(s, f, a, b, mode='MIX'):
        n = s.nt.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = mode
        c = [i for i in n.inputs if i.type == 'RGBA']; s.put(f, n.inputs[0]); s.put(a, c[0]); s.put(b, c[1])
        return next(o for o in n.outputs if o.type == 'RGBA')
    def bump(s, h, dist, strength=1.0, normal=None):
        kw = dict(Strength=strength, Distance=dist, Height=h)
        if normal: kw['Normal'] = normal
        return s.node('Bump', **kw)
def cotton(name, scan, color, tile, weave=1.0):
    """Scanned cotton (its weave, roughness and thread shading) dyed in our colour."""
    m = Mat(name, Sheen_Weight=.10, Sheen_Roughness=.4, Specular_IOR_Level=.2); uv = m.node('UVMap')
    v = m.node('VectorMath', props=dict(operation='SCALE'), _0=uv, Scale=1 / tile)
    def img(kind, data):
        i = D.images.load(HERE + f'/textures/{scan}_{kind}.jpg', check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'
        return m.node('TexImage', props=dict(image=i), Vector=v)
    grey = m.node('RGBToBW', _0=img('disp', True)); thread = m.node('MapRange', _0=grey, _1=.25, _2=.75, _3=.62, _4=1.25)
    m.uv, m.dye = uv, m.mix(1.0, color, m.node('CombineColor', _0=thread, _1=thread, _2=thread), 'MULTIPLY')
    m.set(Base_Color=m.dye, Roughness=m.math('MAXIMUM', m.node('RGBToBW', _0=img('rough', True)), .72))
    m.nrm = m.bump(grey, .0011 * weave, .9, m.node('NormalMap', Color=img('nor', True), Strength=1.2 * weave)); m.set(Normal=m.nrm)
    return m
def wear(o, m): o.data.materials.clear(); o.data.materials.append(m.m)

# ---------- skin ----------
head = D.objects['Head']; co = coords(head.data); q = co - V(0, 0, HZ); ax = np.abs(q[:, 0])
spot = lambda x, z, rx, rz: np.exp(-((ax - x) / rx)**2 - ((q[:, 2] - z) / rz)**2) * (q[:, 1] < 0)
blush = .85 * spot(.049, -.046, .021, .019) + .8 * spot(0, -.031, .019, .015) + .35 * spot(0, -.142, .020, .012) + .40 * np.clip((ax - .088) / .010, 0, 1) * (np.abs(q[:, 2]) < .07)
attr(head.data, 'blush', np.clip(blush, 0, 1))
dz = co[:, 2] - MZ - 2.5 * co[:, 0]**2
attr(head.data, 'lips', np.clip(1.25 - np.hypot(co[:, 0] / (MW * 1.08), dz / np.where(dz > 0, .0066, .0088))**2, 0, 1) * (co[:, 1] < -.05))
def skin(name):
    m = Mat(name, .58, Subsurface_Weight=.22, Subsurface_Scale=.006, Subsurface_Radius=(1, .35, .2), Specular_IOR_Level=.32, Sheen_Weight=.12)
    pos = m.node('TexCoord', 'Object')
    mott = m.node('TexNoise', Vector=pos, Scale=38.0, Detail=4.0); fine = m.node('TexNoise', Vector=pos, Scale=900.0, Detail=3.0); soft = m.node('TexNoise', Vector=pos, Scale=90.0, Detail=2.0)
    c = m.mix(m.ramp(mott, .25, .78), srgb('A56643'), srgb('B0714D'))
    freck = m.ramp(m.node('TexNoise', Vector=pos, Scale=330.0, Detail=1.0), .66, .74); c = m.mix(m.math('MULTIPLY', freck, .10), c, srgb('5F3222'))
    c = m.mix(m.math('MULTIPLY', m.attr('blush'), .62), c, srgb('B5492F')); c = m.mix(m.math('MULTIPLY', m.attr('lips'), .85), c, srgb('9A3F38'))
    c = m.mix(m.ramp(m.attr('mouth_inside'), .05, .3), c, srgb('1E0A08')); c = m.mix(m.attr('scalp'), c, srgb('120D0B'))
    m.set(Base_Color=c, Normal=m.bump(fine, .00022, .55, m.bump(soft, .0006, .35))); return m
SK = skin('Skin')
for o in ('Head', 'Body', 'LidUpper.L', 'LidUpper.R', 'LidLower.L', 'LidLower.R'): wear(D.objects[o], SK)
brow = Mat('BrowHair', .6, Base_Color=srgb('17100D'))
for o in D.objects:
    if o.name.startswith('Brow'): wear(o, brow)
for n in 'LR': wear(D.objects['Eye.' + n], Mat('Bead', .06, Base_Color=srgb('070606'), Coat_Weight=1.0, Coat_Roughness=.03))

# peach fuzz: a mesh, so it follows the mouth sliders
me = head.data; me.calc_loop_triangles(); tri = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', tri); tri = tri.reshape(-1, 3)
sc = np.empty(len(co), np.float32); me.attributes['scalp'].data.foreach_get('value', sc); mi = np.empty(len(co), np.float32); me.attributes['mouth_inside'].data.foreach_get('value', mi)
ok = (sc[tri] < .02).all(1) & (mi[tri] < .01).all(1) & (co[tri[:, 0], 2] > 1.24); tri = tri[ok]
cr = np.cross(co[tri[:, 1]] - co[tri[:, 0]], co[tri[:, 2]] - co[tri[:, 0]]); area = np.linalg.norm(cr, axis=1); N = 26000
pick = R.choice(len(tri), N, p=area / area.sum()); t = tri[pick]; n = norm(cr[pick]); w = R.dirichlet((1, 1, 1), N)
d = norm(V(0, 0, -1) + np.stack([np.sign(co[t[:, 0], 0]) * .5, np.zeros(N), np.zeros(N)], -1) + R.normal(size=(N, 3)) * .35); d = norm(d - (d * n).sum(-1, keepdims=True) * n)
jaw = np.clip((HZ - .055 - co[t[:, 0], 2]) / .05, 0, 1) * (co[t[:, 0], 1] < 0); L = (R.uniform(.0012, .0025, N) * (1 - .55 * jaw))[:, None]; b = np.cross(n, d) * .000045
off = np.stack([-b, b, n * L * .45 + d * L * .5 + b * .7, n * L * .45 + d * L * .5 - b * .7, n * L * .60 + d * L], 1)
fuzz = lambda c: ((c[t] * w[..., None]).sum(1)[:, None] + off).reshape(-1, 3).astype(np.float32)
i = np.arange(N) * 5; fm = D.meshes.new('Fuzz'); fm.from_pydata(fuzz(co).tolist(), [], np.stack([i, i + 1, i + 2, i + 3], 1).tolist() + np.stack([i + 3, i + 2, i + 4], 1).tolist())
fo = D.objects.new('Fuzz', fm); link(fo); fo.parent = head; fo.shape_key_add(name='Basis'); wear(fo, Mat('Fuzz', .5, Base_Color=srgb('BE8A66'), Alpha=.60))
for k in me.shape_keys.key_blocks[1:]:
    c = np.empty(len(co) * 3, np.float32); k.data.foreach_get('co', c); s = fo.shape_key_add(name=k.name, from_mix=False); s.slider_min = k.slider_min
    s.data.foreach_set('co', fuzz(c.reshape(-1, 3)).ravel()); dr = s.driver_add('value').driver; vv = dr.variables.new(); vv.name = k.name
    vv.targets[0].id = D.objects['Face']; vv.targets[0].data_path = f'["{k.name}"]'; dr.expression = k.name

# ---------- kurta: soft creases, UVs, print ----------
def bake(o):
    bpy.context.view_layer.objects.active = o
    for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
def noise3(p, seed):
    g = np.random.default_rng(seed).uniform(-1, 1, (32, 32, 32)).astype(np.float32); i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f); out = 0
    for a in (0, 1):
        for b_ in (0, 1):
            for c in (0, 1):
                out = out + g[(i[:, 0] + a) % 32, (i[:, 1] + b_) % 32, (i[:, 2] + c) % 32] * np.prod(np.where([a, b_, c], f, 1 - f), 1)
    return out
crease = lambda p, seed: (1 - np.abs(noise3(p, seed)) * 2.2).clip(0, 1)**2
kurta = D.objects['Kurta']; bake(kurta); km = kurta.data; co = coords(km); ax = np.abs(co[:, 0]); sx = np.where(co[:, 0] < 0, -1, 1)
sd = ax - (.139 + .12 * (co[:, 2] - 1.12)); sleeve = (sd > 0) & ((co[:, 2] > .93) | (ax > .19))
qs = co.copy(); qs[:, 0] = ax; arm = norm(EL - SH); e1 = norm(np.cross(arm, V(0, 1, 0))); e2 = np.cross(arm, e1)
rel = qs - SH; along = rel @ arm; rad = norm(rel - along[:, None] * arm); rad[:, 0] *= sx
out = np.where(sleeve[:, None], rad, norm(co * V(1, 1, 0) - V(0, .014, 0)))
z = co[:, 2]; skirt = np.clip((.92 - z) / .3, 0, 1); calm = np.clip((1.19 - z) / .06, 0, 1) * (1 - .85 * ((ax < .03) & (co[:, 1] < 0) & (z > 1.0)))
bend = np.exp(-((qs - EL) @ arm / .05)**2); pit = np.exp(-np.linalg.norm(qs - V(.122, 0, 1.055), axis=1) / .045)
w_ = .0042 * skirt * noise3(co * V(17, 17, 3.2) + 40, 1) + .0040 * crease(co * V(9, 9, 20) + np.stack([z * 5, z * 0, ax * 45], -1) + 50, 2) * np.exp(-((z - .955) / .075)**2) * ~sleeve
w_ += .0050 * pit * crease(np.stack([co[:, 0] * 10, co[:, 1] * 12, z * 34 + ax * 30], -1) + 60, 3) + sleeve * (.0030 * crease(co * V(20, 14, 42) + 70, 4) * (.35 + bend) + .0016 * noise3(co * 24 + 30, 5))
co = co + out * (w_ * calm)[:, None]; km.vertices.foreach_set('co', co.ravel().astype(np.float32)); km.update()
attr(km, 'armhole', np.where((z > .93) & (z < 1.20), np.abs(sd), 1)); attr(km, 'front', np.where((co[:, 1] < 0) & (z > 1.0), ax, 1)); attr(km, 'height', z)
def set_uv(me, region, ang, scale, v, shift):
    f = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', f); f = f.reshape(-1, 4); reg = region[f[:, 0]]
    a = ang[reg[:, None], f]; a = a[:, :1] + (a - a[:, :1] + np.pi) % (2 * np.pi) - np.pi
    U = np.stack([a * (scale[reg][:, None] if scale.ndim == 1 else scale[reg[:, None], f]) + shift[reg][:, None], v[reg[:, None], f]], -1)
    (me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap')).data.foreach_set('uv', U.astype(np.float32).ravel())
set_uv(km, np.where(sleeve, np.where(sx > 0, 1, 2), 0), np.stack([np.arctan2(co[:, 0], -(co[:, 1] - .014)), np.arctan2(rel @ e2, rel @ e1), np.arctan2(rel @ e2, rel @ e1)]), np.stack([np.interp(z, STA[:, 0], STA[:, 1:].mean(1)), z * 0 + .038, z * 0 + .038]), np.stack([z, along, along]), np.array([0, .7, 1.4]))

RED, MUSTARD, CREAM = srgb('7E1420'), srgb('D09A1E'), srgb('E6D5B4')
K_ = cotton('KurtaCotton', 'cotton_jersey', RED, .50)
sep = K_.nt.nodes.new('ShaderNodeSeparateXYZ'); wob = K_.node('TexNoise', 'Color', Vector=K_.uv, Scale=60.0, Detail=1.0)
K_.nt.links.new(K_.node('VectorMath', props=dict(operation='ADD'), _0=K_.uv, _1=K_.node('VectorMath', props=dict(operation='SCALE'), _0=wob, Scale=.0016)), sep.inputs[0])
STEP = .021                                                       # hand-stamped dots in staggered rows
row = K_.math('DIVIDE', sep.outputs[1], STEP * .5); ri = K_.math('ROUND', row); sh = K_.math('MULTIPLY', K_.math('FLOORED_MODULO', ri, 2.0), .5)
colm = K_.math('ADD', K_.math('DIVIDE', sep.outputs[0], STEP), sh); fx = K_.math('MULTIPLY', K_.math('SUBTRACT', colm, K_.math('ROUND', colm)), STEP); fy = K_.math('MULTIPLY', K_.math('SUBTRACT', row, ri), STEP * .5)
dist = K_.math('SQRT', K_.math('ADD', K_.math('MULTIPLY', fx, fx), K_.math('MULTIPLY', fy, fy)))
ink = K_.math('SUBTRACT', 1.0, K_.ramp(dist, .0021, .0027)); patchy = K_.ramp(K_.node('TexNoise', Vector=K_.uv, Scale=420.0, Detail=2.0), .30, .52)
ink = K_.math('MULTIPLY', K_.math('MULTIPLY', ink, K_.math('ADD', K_.math('MULTIPLY', patchy, .45), .5)), K_.math('MULTIPLY', K_.ramp(K_.attr('front'), .0125, .0135), K_.ramp(K_.attr('armhole'), .014, .019)))
fade = K_.ramp(K_.node('TexNoise', Vector=K_.uv, Scale=7.0, Detail=3.0), .3, .75); dyed = K_.mix(K_.math('MULTIPLY', fade, .16), K_.dye, srgb('A62A2C'))
thr = K_.mix(1.0, CREAM, K_.node('CombineColor', _0=.95, _1=.95, _2=.95), 'MULTIPLY'); printed = K_.mix(ink, dyed, thr)
groove = K_.math('SUBTRACT', 1.0, K_.ramp(K_.attr('armhole'), .0004, .0030)); printed = K_.mix(K_.math('MULTIPLY', groove, .55), printed, srgb('2E060A'))
K_.set(Base_Color=printed, Normal=K_.bump(K_.math('MULTIPLY', groove, -1.0), .0030, 1.0, K_.nrm)); wear(kurta, K_)

# ---------- running stitches, laid on the cloth ----------
bvh = BVHTree.FromObject(kurta, bpy.context.evaluated_depsgraph_get())
def hit(o, d, far=.5):
    r = bvh.ray_cast(Vector(o), Vector(d).normalized(), far); return (np.array(r[0]), np.array(r[1])) if r[0] else None
thread = Mat('Thread', .85, Base_Color=CREAM, Sheen_Weight=.3); cu = D.curves.new('Stitches', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .00052; cu.bevel_resolution = 2; cu.use_fill_caps = True
so = D.objects.new('Stitches', cu); link(so); wear(so, thread)
def stitch(rays, dash=.0048, gap=.0030):
    runs, cur = [], []
    for r in rays:
        h = hit(*r) if r else None
        if h is None or (cur and np.linalg.norm(h[0] - cur[-1][0]) > .012): runs.append(cur); cur = []
        if h: cur.append(h)
    for run in runs + [cur]:
        if len(run) < 4: continue
        P, Nn = np.array([a for a, _ in run]), np.array([b_ for _, b_ in run]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        at = lambda A, x: np.array([np.interp(x, s, A[:, k]) for k in range(3)])
        for x in np.arange(.001, s[-1] - dash, dash + gap):
            sp = cu.splines.new('POLY'); sp.points.add(4); x += R.uniform(-.0004, .0004)
            for j, (u, h) in enumerate(((0, -.0006), (.15, .0003), (.5, .0006), (.85, .0003), (1, -.0006))): sp.points[j].co = (*(at(P, x + dash * u) + at(Nn, x) * h), 1)
A = np.linspace(-np.pi, np.pi, 700); ring = [(np.sin(a), -np.cos(a)) for a in A]
stitch([((c * .4, .014 + s * .4, HEM + .013), (-c, -s, 0)) if abs(s) > .10 else None for c, s in ring])
CUFF = EL + (HA - EL) * .30; fa = norm(HA - EL); f1 = norm(np.cross(fa, V(0, 1, 0))); f2 = np.cross(fa, f1)
for s in (1, -1):
    m = V(s, 1, 1); c = CUFF - fa * .010
    stitch([((c + (f1 * np.cos(a) + f2 * np.sin(a)) * .07) * m, -(f1 * np.cos(a) + f2 * np.sin(a)) * m) for a in A[::3]])
    stitch([((s * .0125, -.3, zz), (0, 1, 0)) for zz in np.linspace(1.018, 1.180, 160)])
    pl = lambda zz: .1345 + .12 * (zz - 1.12)
    stitch([((s * pl(1.112 + .08 * np.sin(a)), -.012 + .085 * np.cos(a), 1.112 + .08 * np.sin(a)), (0, -np.cos(a), -np.sin(a))) if np.sin(a) > -.62 else None for a in A[::2]])
    for e in (1, -1): stitch([((s * .3, .012 + e * (.0085 + .022 * (.74 - zz)), zz), (-s, 0, 0)) for zz in np.linspace(.515, .735, 200)])
stitch([((xx, -.3, 1.018), (0, 1, 0)) for xx in np.linspace(-.0125, .0125, 40)])
stitch([((c * .09, .026 + s * .09, 1.231 + TILT * s * .05), (-c, -s, 0)) if s > -.94 else None for c, s in ring])

# ---------- buttons ----------
def lathe(prof, seg=40):
    v = [(r * np.cos(a), r * np.sin(a), h) for r, h in prof for a in np.linspace(0, 2 * np.pi, seg, endpoint=False)]; n_ = len(prof)
    f = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n_ - 1) for j in range(seg)]
    me_ = D.meshes.new('lathe'); me_.from_pydata(v, [], f + [tuple(range(seg))[::-1], tuple(range((n_ - 1) * seg, n_ * seg))]); me_.shade_smooth(); return me_
bm_ = lathe([(.0052, 0), (.0063, .0005), (.0066, .0014), (.0062, .0024), (.0052, .0026), (.0045, .0019), (.0001, .0017)])
hole = lathe([(.00072, .00175), (.0006, .00195), (.0001, .00197)], 14); shell = Mat('ButtonShell', .38, Coat_Weight=.3)
nz = shell.node('TexNoise', Vector=shell.node('TexCoord', 'Object'), Scale=420.0, Detail=4.0, Distortion=1.5); shell.set(Base_Color=shell.mix(nz, srgb('3E2213'), srgb('A0703F')))
dark = Mat('ButtonHole', .9, Base_Color=srgb('140A06'))
for k, zz in enumerate((1.172, 1.130, 1.088, 1.046)):
    p, n_ = hit((0.0035, -.3, zz), (0, 1, 0)); root = D.objects.new(f'Button.{k + 1}', bm_); link(root); wear(root, shell); root.location = p + n_ * .0004
    root.rotation_euler = Vector(n_).to_track_quat('Z', 'Y').to_euler()
    for a in (45, 135, 225, 315):
        h = D.objects.new('hole', hole); link(h); h.parent = root; h.location = (.0018 * np.cos(np.radians(a)), .0018 * np.sin(np.radians(a)), 0); wear(h, dark)
    x_ = D.curves.new('ButtonThread', 'CURVE'); x_.dimensions = '3D'; x_.bevel_depth = .00038
    for a in (45, 135):
        sp = x_.splines.new('POLY'); sp.points.add(2); c, s = np.cos(np.radians(a)) * .0018, np.sin(np.radians(a)) * .0018
        for j, (g, h_) in enumerate(((-1, .0017), (0, .0025), (1, .0017))): sp.points[j].co = (c * g, s * g, h_, 1)
    xo = D.objects.new('ButtonThread', x_); link(xo); xo.parent = root; wear(xo, thread)

# ---------- dupatta over her right shoulder ----------
C, PH = np.linspace(-1, 1, 90), 1.10
path = [('f', z_) for z_ in np.linspace(.60, PH, 70)] + [('a', a) for a in np.linspace(0, np.pi, 70)[1:-1]] + [('b', z_) for z_ in np.linspace(PH, .68, 60)]
S = len(path); s01 = np.linspace(0, 1, S); mid = np.exp(-((s01 - .52) / .22)**2); hw = .064 - .030 * mid; cx = -.080 - .012 * mid
P = np.zeros((S, 90, 3)); Nn = np.zeros_like(P)
for i, (k, a) in enumerate(path):
    for j, c in enumerate(C):
        x = cx[i] + c * hw[i]
        o_, d_ = {'f': ((x, -.3, a), (0, 1, 0)), 'b': ((x, .35, a), (0, -1, 0)), 'a': ((x, -.3 * np.cos(a), PH + .3 * np.sin(a)), (0, np.cos(a), -np.sin(a)))}[k]
        h = hit(o_, d_); P[i, j] = h[0] if h else np.nan; Nn[i, j] = -np.array(d_)
    ok = np.flatnonzero(~np.isnan(P[i, :, 0]))                          # past the cloth's edge: carry on flat from the last hit
    near = ok[np.abs(ok[None] - np.arange(90)[:, None]).argmin(1)]; P[i] = P[i, near]; P[i, :, 0] = cx[i] + C * hw[i]
nf, na = 70, 138
P[:nf, :, 1] = np.minimum.accumulate(P[:nf, :, 1][::-1], 0)[::-1]; P[na:, :, 1] = np.maximum.accumulate(P[na:, :, 1], 0)      # hangs free below the chest
def blur(A_, n_, ax_):
    k = np.hanning(2 * n_ + 3)[1:-1]; k /= k.sum(); pad = [(0, 0)] * 3; pad[ax_] = (n_, n_)
    return np.apply_along_axis(lambda v: np.convolve(v, k, 'valid'), ax_, np.pad(A_, pad, 'edge'))
P = blur(blur(P, 6, 0), 5, 1); Nn = norm(blur(Nn, 8, 0))
u = C[None] * 4.3 * np.pi + .9 * np.sin(s01 * 5)[:, None] + .5 * np.sin(C * 5)[None]
pl = (.5 + .5 * np.sin(u))**.8; amp = .0052 + .0050 * (1 - mid)
P = P + Nn * (.0050 + amp[:, None] * pl)[..., None]; P[..., 0] += .0035 * np.cos(u) * (.4 + mid)[:, None]
P[:, :, 0] += (.006 * np.sin(s01 * 9) * (1 - mid))[:, None]
dm = D.meshes.new('Dupatta'); dm.from_pydata(P.reshape(-1, 3).tolist(), [], [(i * 90 + j, i * 90 + j + 1, (i + 1) * 90 + j + 1, (i + 1) * 90 + j) for i in range(S - 1) for j in range(89)]); dm.shade_smooth()
ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, 45], axis=0), axis=1))]; UU = np.stack(np.broadcast_arrays(C[None] * .16, ln[:, None]), -1).reshape(-1, 2)
f = np.empty(len(dm.loops), np.int32); dm.loops.foreach_get('vertex_index', f); dm.uv_layers.new(name='UVMap').data.foreach_set('uv', UU[f].astype(np.float32).ravel())
attr(dm, 'end', np.repeat(np.minimum(ln, ln[-1] - ln), 90)); dup = D.objects.new('Dupatta', dm); link(dup)
sm = dup.modifiers.new('thick', 'SOLIDIFY'); sm.thickness = .0016; sm.offset = 0; sb = dup.modifiers.new('sub', 'SUBSURF'); sb.levels = sb.render_levels = 1
DU = cotton('DupattaCotton', 'stretch_poplin', MUSTARD, .80); e = DU.attr('end')
band = lambda a, b_: DU.math('MULTIPLY', DU.ramp(e, a, a + .0008), DU.math('SUBTRACT', 1.0, DU.ramp(e, b_, b_ + .0008)))
DU.set(Base_Color=DU.mix(DU.math('MULTIPLY', DU.math('ADD', band(.016, .030), band(.035, .038)), .9), DU.dye, RED)); wear(dup, DU)
T, pts = np.linspace(0, 1, 12), []                                  # thread tassels
for edge, dn in ((0, 0), (S - 1, 0)):
    for c in range(3, 88, 5):
        r = R.normal(size=(34, 2)) * .0011; b0 = P[edge, c]; l = R.uniform(.026, .034, 34); sw = R.normal(size=(34, 2)) * .0035
        knot = 1 - .75 * np.exp(-((T - .16) / .07)**2); q_ = np.zeros((34, 12, 3)); q_[..., 0] = b0[0] + r[:, :1] * knot + sw[:, :1] * T**2; q_[..., 1] = b0[1] + r[:, 1:] * knot + sw[:, 1:] * T**2; q_[..., 2] = b0[2] + .001 - l[:, None] * T; pts.append(q_)
pts = np.concatenate(pts).astype(np.float32); hc = D.hair_curves.new('Tassels'); hc.add_curves([12] * len(pts)); hc.attributes['position'].data.foreach_set('vector', pts.ravel())
(hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT')).data.foreach_set('value', np.full(pts.shape[0] * 12, .00026, np.float32)); to = D.objects.new('Tassels', hc); link(to); wear(to, Mat('TasselThread', .8, Base_Color=MUSTARD, Sheen_Weight=.3))

# ---------- bangles, bindi, trousers, shoes ----------
ev = D.objects['Body'].evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); bc = coords(ev); gold = Mat('BangleGold', .28, Base_Color=srgb('D8A24A'), Metallic=1.0); glass = Mat('BangleRed', .15, Base_Color=srgb('8A1022'), Coat_Weight=.6)
for s in (1, -1):
    m = V(s, 1, 1)
    for k, t_ in enumerate((.80, .845, .885, .925)):
        c = EL + (HA - EL) * t_; r = (bc * m - c); al = r @ fa; near = (np.abs(al) < .006) & (np.linalg.norm(r, axis=1) < .05); ce = (bc * m)[near].mean(0); rr = np.linalg.norm(r[near] - (ce - c) - al[near][:, None] * fa, axis=1).max()
        bpy.ops.mesh.primitive_torus_add(major_radius=rr + .0032, minor_radius=(.0011, .0015)[k % 2], major_segments=96, minor_segments=14, location=ce * m)
        o = bpy.context.object; o.name = f'Bangle.{"L" if s > 0 else "R"}.{k + 1}'; bpy.ops.object.shade_smooth(); wear(o, (gold, glass)[k % 2])
        tilt = norm(fa + V(.10, .06, -.05) * R.uniform(-1, 1)); o.rotation_euler = Vector(tilt * m).to_track_quat('Z', 'Y').to_euler()
yy = np.linspace(-.14, -.05, 2000, dtype=np.float32); z0 = HZ + .035
f_ = lambda x, z_: yy[np.argmax(head_field(np.stack([np.full_like(yy, x), yy, np.full_like(yy, z_)], -1)) < 0)]
y0 = f_(0, z0); slope = (f_(0, z0 + .004) - f_(0, z0 - .004)) / .008
bpy.ops.mesh.primitive_uv_sphere_add(radius=.0043, segments=48, ring_count=24, location=(0, y0, z0)); o = bpy.context.object; o.name = 'Bindi'; o.scale = (1, 1, .28); o.rotation_euler = Vector((0, -1, slope)).to_track_quat('Z', 'Y').to_euler(); bpy.ops.object.shade_smooth(); wear(o, Mat('Bindi', .7, Base_Color=srgb('9C0814'), Specular_IOR_Level=.2))
tr = D.objects['Trousers']; bake(tr); c = coords(tr.data); c0 = np.where(c[:, 0] > 0, .068, -.068)
set_uv(tr.data, (c[:, 0] < 0).astype(int), np.stack([np.arctan2(c[:, 0] - c0, -c[:, 1])] * 2), np.array([.045, .045]), np.stack([c[:, 2]] * 2), np.array([0, .5])); wear(tr, cotton('TrouserCotton', 'cotton_jersey', srgb('DCCDB0'), .50))
lea = Mat('ShoeLeather', .55, Coat_Weight=.08); pos = lea.node('TexCoord', 'Object'); lea.set(Base_Color=lea.mix(lea.ramp(lea.node('TexNoise', Vector=pos, Scale=45.0, Detail=5.0), .35, .7), srgb('6B3818'), srgb('804620')), Normal=lea.bump(lea.node('TexVoronoi', Vector=pos, Scale=520.0), .0005, .5)); wear(D.objects['Shoes'], lea)

if __name__ == '__main__':
    cam, rig = D.objects['cam'], D.objects['lights']; studio_device(); bpy.context.view_layer.update()
    shoot(cam, rig, 'face_front', 0, 1.36, .74, 900, 1066); shoot(cam, rig, 'face_threequarter', -32, 1.36, .74, 900, 1066); shoot(cam, rig, 'face_other', 32, 1.36, .74, 900, 1066)
    shoot(cam, rig, 'full_front', 0, .83, 1.86, 800, 1200); shoot(cam, rig, 'full_threequarter', -35, .83, 1.86, 800, 1200); shoot(cam, rig, 'full_back', 160, .83, 1.86, 800, 1200)
    shoot(cam, rig, 'skin', -14, 1.47, .20, 1000, 1000, (0, -.05)); shoot(cam, rig, 'cloth', -10, 1.12, .24, 1000, 1000, (-.02, -.06)); shoot(cam, rig, 'wrist', -30, .87, .26, 1000, 1000, (-.38, -.15))
    bpy.ops.wm.save_as_mainfile(filepath=OUT + '/puppet_step4.blend')
