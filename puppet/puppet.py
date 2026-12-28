"""Shared tools for building the puppet (metres, she faces -Y)."""
import bpy, importlib, sys, time
import numpy as np
import openvdb
from mathutils import Vector

OUT = sys.argv[sys.argv.index('--') + 1]

# ---------- sculpting: distance fields turned into quad meshes ----------
def V(*a): return np.array(a, np.float32)
def smin(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k / 4
def smax(a, b, k): return -smin(-a, -b, k)
def ell(p, c, r):
    q = p - V(*c); r = V(*r)
    a = np.linalg.norm(q / r, axis=-1); b = np.linalg.norm(q / r**2, axis=-1)
    return a * (a - 1) / np.maximum(b, 1e-6)
def cone(p, a, b, ra, rb):
    a, b = V(*a), V(*b); d = b - a
    t = np.clip((p - a) @ d / (d @ d), 0, 1)
    return np.linalg.norm(p - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def rot(p, c, axis, deg):
    from mathutils import Matrix
    m = np.array(Matrix.Rotation(np.radians(-deg), 3, axis), np.float32)
    return (p - V(*c)) @ m.T
def mesh(name, f, lo, hi, step, smooth=2):
    ax = [np.arange(l, h, step, dtype=np.float32) for l, h in zip(lo, hi)]
    p = np.stack(np.meshgrid(*ax, indexing='ij'), -1)
    d = np.clip(f(p), -4 * step, 4 * step).astype(np.float32)
    g = openvdb.FloatGrid(4 * step); g.copyFromArray(d)
    v, q = g.convertToQuads()
    me = bpy.data.meshes.new(name)
    me.from_pydata((v * step + np.array(lo)).tolist(), [], q[:, ::-1].tolist()); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    me.shade_smooth()
    # make sure faces point outwards
    import bmesh
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    if smooth:
        s = o.modifiers.new('smooth', 'SMOOTH'); s.factor = .5; s.iterations = smooth
    return o

# ---------- MPFB body ----------
def body():
    root = next(m for m in sys.modules if m.endswith('.mpfb'))
    HS = importlib.import_module(root + '.services.humanservice').HumanService
    TS = importlib.import_module(root + '.services.targetservice').TargetService
    m = TS.get_default_macro_info_dict()
    m.update(gender=0.0, age=.5, muscle=.35, weight=.25, height=.5, proportions=.6)
    m['race'] = dict(asian=.34, caucasian=.33, african=.33)
    o = HS.create_human(macro_detail_dict=m, scale=.1)
    TS.bake_targets(o)
    o.name = 'Body'
    co = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    grp = {g.index: g.name for g in o.vertex_groups}; idx = {}
    for v in o.data.vertices:
        for g in v.groups: idx.setdefault(grp[g.group], []).append(v.index)
    J = {k[6:]: co[i].mean(0) for k, i in idx.items() if k.startswith('joint-')}
    return o, co, idx, J

LEG = .070
def reshape(o, co, idx, J):
    """Slim puppet: small body under a large head, thin limbs, slightly large hands."""
    k = 1.20 / J['neck'][2]
    co *= k; J = {n: v * k for n, v in J.items()}
    x = np.abs(co[:, 0])
    for s, sx in (('l', 1), ('r', -1)):
        sh, el, ha = (J[f'{s}-{n}'] for n in ('shoulder', 'elbow', 'hand'))
        side = co[:, 0] * sx > abs(sh[0]) * .9
        side &= co[:, 2] > min(ha[2], el[2]) - .3
        side &= x > abs(sh[0]) * .9
        for a, b, r0, r1 in ((sh, el, .72, .70), (el, ha, .70, .84)):
            d = b - a; t = (co - a) @ d / (d @ d)
            sel = side & (t >= 0) & (t < 1)
            c = a + t[:, None] * d
            f = (r0 + (r1 - r0) * t)[:, None]
            co[sel] = (c + (co - c) * f)[sel]
        d = ha - el; t = (co - el) @ d / (d @ d)
        w = np.clip((t - 1) / .12, 0, 1)[:, None] * side[:, None]
        scale = 1 + .12 * w - .16 * (1 - w) * (t >= 1)[:, None] * side[:, None]
        co[:] = ha + (co - ha) * scale
    for s, sx in (('l', 1), ('r', -1)):
        an = J[f'{s}-ankle']; leg = (co[:, 0] * sx > 0) & (co[:, 2] < .4) & (x < .24)
        co[leg, :2] = V(LEG * sx, .0) + (co[leg, :2] - an[:2]) * .66
    el, ha = J['l-elbow'], J['l-hand']; ax = (ha - el) / np.linalg.norm(ha - el)
    m = co.copy(); m[:, 0] = np.abs(m[:, 0])
    keep = np.zeros(len(co), bool); keep[idx['body']] = True
    keep &= (((m - el) @ ax > .012) & (m[:, 0] > el[0] - .02)) | ((co[:, 2] > .012) & (co[:, 2] < .2) & (x < .24))
    J['l-upper-leg'], J['l-knee'], J['l-ankle'] = V(.062, 0, .73), V(.068, -.008, .40), V(LEG, 0, .06)
    o.data.vertices.foreach_set('co', co.ravel())
    import bmesh
    b = bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table()
    bmesh.ops.delete(b, geom=[v for v in b.verts if not keep[v.index]], context='VERTS')
    b.to_mesh(o.data); b.free()
    for md in list(o.modifiers): o.modifiers.remove(md)
    s = o.modifiers.new('sub', 'SUBSURF'); s.levels = s.render_levels = 2
    o.data.shade_smooth()
    return J

# ---------- head ----------
HZ = 1.485                       # head centre height
EYE = V(.0425, 0, .006)           # wide apart; y is found on the surface
BEAD = .0112

def head_field(p):
    p = p - V(0, 0, HZ)
    q = p.copy(); q[..., 0] = np.abs(q[..., 0])       # symmetric
    d = ell(q, (0, .012, .045), (.086, .100, .104))    # skull
    d = smin(d, ell(q, (0, -.012, -.055), (.074, .082, .104)), .07)   # long lower face
    d = smin(d, ell(q, (.040, -.056, -.050), (.030, .028, .032)), .045)  # soft cheeks
    d = smin(d, ell(q, (0, -.066, -.142), (.026, .020, .017)), .035)   # chin
    d = smin(d, cone(q, (0, .020, -.12), (0, .028, -.33), .031, .035), .022)  # neck
    d = smax(d, -ell(q, (.044, -.112, .010), (.024, .016, .017)), .022)  # shallow eye hollows
    n = cone(q, (0, -.084, .014), (0, -.1035, -.029), .0085, .0195)      # nose
    n = smin(n, ell(q, (.0165, -.095, -.033), (.0105, .013, .0105)), .010)
    d = smin(d, n, .013)
    # ears: rounded, tilted out, with a hollow
    e = rot(q, (.092, .012, -.012), 'Z', -28)
    ear = ell(e, (.010, 0, 0), (.013, .027, .038))
    ear = smin(ear, ell(e, (.006, -.006, -.028), (.009, .014, .015)), .012)
    ear = smax(ear, -ell(e, (.024, -.004, .004), (.0125, .015, .023)), .008)
    d = smin(d, ear, .010)
    # tiny mouth: two soft lips and a fine closed line
    d = smin(d, ell(q, (0, -.088, -.0915), (.017, .008, .0055)), .012)
    d = smin(d, ell(q, (0, -.086, -.1015), (.014, .009, .0060)), .012)
    line = np.sqrt((np.maximum(q[..., 0] - .0165, 0))**2 + (q[..., 2] + .0965 - 2.5 * q[..., 0]**2)**2) - .0007
    d = np.where(q[..., 1] < 0, smax(d, -np.maximum(line, -(d + .0024)), .003), d)
    return d

def eye_y():
    y = np.linspace(-.15, 0, 3001, dtype=np.float32)
    p = np.stack([np.full_like(y, EYE[0]), y, np.full_like(y, HZ + EYE[2])], -1)
    return y[np.argmax(head_field(p) < 0)]

# ---------- clothes ----------
STA = np.array([  # z, half width, half depth
    (1.260, .049, .049), (1.216, .051, .050), (1.200, .084, .056), (1.185, .118, .062), (1.15, .130, .070),
    (1.08, .124, .078), (.96, .108, .074), (.86, .126, .086), (.74, .146, .098), (.60, .160, .108), (.40, .176, .120)], np.float32)[::-1]
HEM, TILT = .50, .30

def kurta_field(J):
    L = {n: J['l-' + n] for n in ('shoulder', 'elbow', 'hand')}
    cuff = L['elbow'] + (L['hand'] - L['elbow']) * .30
    ax = (L['hand'] - L['elbow']) / np.linalg.norm(L['hand'] - L['elbow'])
    zz = np.linspace(.40, 1.26, 400); k = np.exp(-np.linspace(-2, 2, 41)**2); k /= k.sum()
    prof = [np.convolve(np.pad(np.interp(zz, STA[:, 0], STA[:, i]), 20, 'edge'), k, 'valid') for i in (1, 2)]
    def solid(p, off):
        z = p[..., 2] - TILT * (p[..., 1] - .026) * np.clip((p[..., 2] - 1.08) / .10, 0, 1); cy = .012 + .014 * np.clip((z - 1.14) / .07, 0, 1); w = np.interp(z, zz, prof[0]).astype(np.float32); dp = np.interp(z, zz, prof[1]).astype(np.float32)
        fall = np.clip((.95 - z) / .45, 0, 1)
        a = np.arctan2(p[..., 1], p[..., 0])
        fold = 1 + fall * (.026 * np.sin(7 * a + .6) + .016 * np.sin(12 * a + 2 * z * 3))
        w, dp = w * fold - off, dp * fold - off
        r = np.sqrt((p[..., 0] / w)**2 + ((p[..., 1] - cy) / dp)**2)
        t = (r - 1) * np.minimum(w, dp)
        q = p.copy(); q[..., 0] = np.abs(q[..., 0])
        s0 = L['shoulder'] + V(-.022, 0, -.006)
        s = smin(cone(q, s0, L['elbow'], .043 - off, .034 - off), cone(q, L['elbow'], cuff + ax * .06, .034 - off, .034 - off), .003)
        s = s + .0014 * np.sin(170 * ((q - L['elbow']) @ ax) + 60 * q[..., 1]) * np.exp(-(((q - L['elbow']) @ ax) / .045)**2)
        if not off: s = smax(s, (q - cuff) @ ax, .004)
        return smin(t, s, .035), q
    def f(p):
        d, q = solid(p, 0); inner, _ = solid(p, .0065)
        d = np.maximum(d, HEM - p[..., 2])
        d = smax(d, -inner, .003)
        slit = np.abs(p[..., 1] - .012) - .10 * np.clip(.74 - p[..., 2], 0, 1) * .22 - .0015   # side slits
        slit = np.maximum(slit, np.maximum(p[..., 2] - .74, .08 - np.abs(p[..., 0])))
        d = smax(d, -slit, .003)
        # low standing collar
        r = np.sqrt((p[..., 0])**2 + (p[..., 1] - .026)**2)
        tilt = TILT * (p[..., 1] - .026)
        col = smax(np.abs(r - .0480) - .0034, np.abs(p[..., 2] - 1.224 - tilt) - .019, .004)
        d = smax(d, -np.maximum(r - .044, 1.19 - p[..., 2]), .003)
        d = smax(d, p[..., 2] - 1.222 - tilt, .003)
        d = smin(d, col, .008)
        # front opening line
        cut = np.maximum(np.abs(p[..., 0]) - .0012 - .25 * np.maximum(p[..., 2] - 1.19, 0), np.maximum(p[..., 1], 1.03 - p[..., 2]))
        return smax(d, -np.where(p[..., 2] > 1.19, cut, np.maximum(cut, -(d + .0025))), .003)
    return f

def trousers_field(J):
    h, kn, an = J['l-upper-leg'], J['l-knee'], J['l-ankle']
    def f(p):
        q = p.copy(); q[..., 0] = np.abs(q[..., 0])
        def leg(o): return smin(cone(q, h, kn, .058 - o, .042 - o), cone(q, kn, an + V(0, 0, -.03), .042 - o, .037 - o), .003)
        wr = .0022 * np.sin(p[..., 2] * 150 + 3 * p[..., 0] / .05) * np.exp(-((p[..., 2] - an[2] - .07) / .05)**2)
        d = np.maximum(leg(0) + wr, an[2] + .035 - p[..., 2])
        return np.where(p[..., 2] < an[2] + .12, smax(d, -leg(.005), .003), d)
    return f

def shoe_field(J):
    an = J['l-ankle']
    def f(p):
        q = p.copy(); q[..., 0] = np.abs(q[..., 0])
        q = rot(q, (an[0], an[1], 0), 'Z', 8)
        d = ell(q, (0, .012, .030), (.031, .040, .036))
        d = smin(d, ell(q, (0, -.075, .018), (.036, .070, .030)), .04)
        d = smin(d, ell(q, (0, -.135, .020), (.016, .026, .014)), .03)        # soft pointed toe
        d = smax(d, -q[..., 2] + .002, .006)
        mouth = ell(q, (0, -.008, .062), (.027, .052, .034))                   # opening for the foot
        d = smax(d, -mouth, .005)
        sole = np.maximum(ell(q, (0, -.058, .008), (.041, .098, .05)), np.abs(q[..., 2] - .005) - .005)
        return smin(d, sole, .003)
    return f

# ---------- studio ----------
def clay(name, v, rough=.75):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (v, v, v, 1); b.inputs['Roughness'].default_value = rough
    return m
def aim(o, t): o.rotation_euler = (Vector(t) - o.location).to_track_quat('-Z', 'Y').to_euler()
def studio_device():
    pr = bpy.context.preferences.addons['cycles'].preferences
    pr.compute_device_type = 'METAL'; pr.get_devices()
    for d in pr.devices: d.use = d.type == 'METAL'
    assert any(d.use for d in pr.devices), 'no Metal GPU'
def studio():
    s = bpy.context.scene; s.render.engine = 'CYCLES'
    studio_device()
    s.cycles.device = 'GPU'; s.cycles.samples = 96; s.cycles.use_denoising = True
    s.view_settings.view_transform = 'AgX'
    s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True
    bg = next(n for n in s.world.node_tree.nodes if n.type == 'BACKGROUND')
    bg.inputs[0].default_value = (.045, .045, .048, 1)
    bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.is_shadow_catcher = True; s.render.film_transparent = True
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(c); s.camera = c
    rig = bpy.data.objects.new('lights', None); s.collection.objects.link(rig)
    for loc, e, size in (((-1.8, -2.4, 2.9), 95, 1.4), ((2.4, -1.8, 1.7), 26, 2.2), ((1.2, 2.2, 2.6), 80, 1.0), ((-1.6, 2.0, 2.2), 45, 1.0)):
        l = bpy.data.objects.new('l', bpy.data.lights.new('l', 'AREA')); s.collection.objects.link(l)
        l.data.energy = e; l.data.size = size; l.location = loc; aim(l, (0, 0, 1.15)); l.parent = rig
    return c, rig

def shoot(c, rig, name, deg, z, height, w, h, at=(0, 0)):
    a = np.radians(deg); lens = 85; dist = height / 2 / (12 / lens) if h >= w else height
    c.data.sensor_fit = 'VERTICAL'; c.data.sensor_height = 24; c.data.lens = lens
    c.location = (at[0] + np.sin(a) * dist, at[1] - np.cos(a) * dist, z); aim(c, (*at, z)); rig.rotation_euler.z = a
    r = bpy.context.scene.render; r.resolution_x, r.resolution_y = w, h; r.filepath = f'{OUT}/{name}.png'
    t = time.time(); bpy.ops.render.render(write_still=True); print(f'RENDER {name} {time.time() - t:.1f}s')
