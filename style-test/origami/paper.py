"""Paper: fibre picture, paper materials, and helpers that build flat folded sheets."""
import bpy, bmesh, numpy as np, random, zlib
from mathutils import Vector, Matrix

TEX = 2048          # fibre picture, tiles in both directions
TEX_SIZE = 0.42     # how much of her one tile covers


def fibre_image():
    rng = np.random.default_rng(7)
    def layer(count, length, bend, strength):
        img = np.zeros((TEX, TEX), np.float32)
        steps = int(length * 1.3)
        x, y = rng.uniform(0, TEX, (2, count)); a = rng.uniform(0, 6.283, count)
        k = rng.normal(0, bend, count); s = rng.uniform(.35, 1, count) * strength
        ln = rng.uniform(.3, 1, count) * steps
        for i in range(steps):
            on = i < ln
            np.maximum.at(img, (y[on].astype(int) % TEX, x[on].astype(int) % TEX), s[on])
            a += k + rng.normal(0, .018, count); x += np.cos(a) * .8; y += np.sin(a) * .8
        return img
    def soft(m, n=1):
        for _ in range(n):
            m = (m * 2 + np.roll(m, 1, 0) + np.roll(m, -1, 0) + np.roll(m, 1, 1) + np.roll(m, -1, 1)) / 6
        return m
    def cloud(lo, hi):
        f = np.fft.fftfreq(TEX) * TEX; r = np.hypot(*np.meshgrid(f, f))
        spec = np.fft.fft2(rng.normal(size=(TEX, TEX))) * ((r > lo) & (r < hi)) / np.maximum(r, 1)
        m = np.real(np.fft.ifft2(spec)); return np.clip(m / m.std() * .18 + .5, 0, 1)
    light = np.clip(soft(layer(5200, 170, .006, 1.0), 2) * 1.5, 0, 1)
    dark = np.clip(soft(layer(1500, 90, .012, 1.0), 2) * 1.5, 0, 1)
    pulp = cloud(3, 300)
    px = np.ones((TEX, TEX, 4), np.float32)
    px[..., 0], px[..., 1], px[..., 2] = light, dark, pulp
    im = bpy.data.images.new('fibres', TEX, TEX, float_buffer=True, is_data=True)
    im.pixels.foreach_set(px.ravel()); im.pack(); return im


def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]


_img = None
MATS = {}
def paper(name, colour, worn=None, wear=.75, fibre=.32, crease=.0045, thin=0., bump=.35):
    """worn = the colour that shows where the sheet has been handled along its folds."""
    global _img
    _img = _img or fibre_image()
    m = bpy.data.materials.new(name); m.use_nodes = True; MATS[name] = m
    nt = m.node_tree; N, L = nt.nodes, nt.links; N.clear()
    def n(kind, **kw):
        o = N.new(kind)
        for k, v in kw.items(): setattr(o, k, v)
        return o
    def math(op, a, b=None, clamp=False):
        o = n('ShaderNodeMath', operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): o.inputs[i].default_value = v
            else: L.new(v, o.inputs[i])
        return o.outputs[0]
    def mix(f, a, b):
        o = n('ShaderNodeMix', data_type='RGBA')
        for i, v in ((0, f), (6, a), (7, b)):
            if hasattr(v, 'links') or hasattr(v, 'is_linked'): L.new(v, o.inputs[i])
            else: o.inputs[i].default_value = v
        return o.outputs[2]
    col = lin(colour); w = lin(worn) if worn else [min(1, c * 1.5 + .10) for c in col[:3]] + [1]
    uv = n('ShaderNodeUVMap', uv_map='paper')
    tex = n('ShaderNodeTexImage', image=_img); L.new(uv.outputs[0], tex.inputs[0])
    sep = n('ShaderNodeSeparateColor'); L.new(tex.outputs[0], sep.inputs[0])
    light, dark, pulp = sep.outputs
    dim = [c * .74 for c in col[:3]] + [1]; lit = [min(1, c * 1.12) for c in col[:3]] + [1]
    c = mix(pulp, dim, lit)
    c = mix(math('MULTIPLY', light, fibre), c, w)
    c = mix(math('MULTIPLY', dark, fibre * .8), c, [x * .45 for x in col[:3]] + [1])
    # Worn folds: where the rounded normal differs from the flat one, the sheet is creased.
    bev = n('ShaderNodeBevel', samples=6); bev.inputs[0].default_value = crease
    geo = n('ShaderNodeNewGeometry')
    dot = n('ShaderNodeVectorMath', operation='DOT_PRODUCT')
    L.new(bev.outputs[0], dot.inputs[0]); L.new(geo.outputs['Normal'], dot.inputs[1])
    edge = math('MULTIPLY', math('SUBTRACT', 1., dot.outputs['Value']), 9., True)
    rough = math('ADD', math('MULTIPLY', pulp, 1.5), -.15, True)
    c = mix(math('MULTIPLY', math('MULTIPLY', edge, rough), wear), c, w)
    b = n('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .0016
    L.new(math('ADD', math('MULTIPLY', light, .5), math('MULTIPLY', pulp, 1.1)), b.inputs['Height'])
    L.new(bev.outputs[0], b.inputs['Normal'])
    p = n('ShaderNodeBsdfPrincipled'); L.new(c, p.inputs['Base Color']); L.new(b.outputs[0], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = .88; p.inputs['Specular IOR Level'].default_value = .22
    out = n('ShaderNodeOutputMaterial'); sh = p.outputs[0]
    if thin:
        t = n('ShaderNodeBsdfTranslucent'); L.new(c, t.inputs[0])
        ms = n('ShaderNodeMixShader'); ms.inputs[0].default_value = thin
        L.new(sh, ms.inputs[1]); L.new(t.outputs[0], ms.inputs[2]); sh = ms.outputs[0]
    L.new(sh, out.inputs[0])
    return m


def finish(name, bm, mat, thick=0., offset=0.):
    """Lay the fibre picture flat on every facet, so each fold turns the grain like a real sheet."""
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    rnd = random.Random(zlib.crc32(name.encode())); uv = bm.loops.layers.uv.new('paper')
    for f in bm.faces:
        f.smooth = False
        o = f.verts[0].co; e = max(f.edges, key=lambda e: round(e.calc_length(), 4))
        t = (e.verts[1].co - e.verts[0].co).normalized(); b = f.normal.cross(t)
        a = Matrix.Rotation(rnd.uniform(-.5, .5), 2); ou, ov = rnd.random(), rnd.random()
        for l in f.loops:
            q = a @ Vector(((l.vert.co - o).dot(t), (l.vert.co - o).dot(b)))
            l[uv].uv = (q.x / TEX_SIZE + ou, q.y / TEX_SIZE + ov)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(MATS[mat]); ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if thick:
        s = ob.modifiers.new('thickness', 'SOLIDIFY'); s.thickness = thick; s.offset = offset
    return ob


def sheet(name, verts, faces, mat, M=Matrix(), thick=0., offset=0.):
    bm = bmesh.new(); vs = [bm.verts.new(M @ Vector(v)) for v in verts]
    for f in faces:
        try: bm.faces.new([vs[i] for i in f])
        except ValueError: pass
    return finish(name, bm, mat, thick, offset)


def hull(name, pts, mat, M=Matrix()):
    """A closed folded form: the flat facets wrapped round a few points."""
    bm = bmesh.new()
    for p in pts: bm.verts.new(M @ Vector(p))
    r = bmesh.ops.convex_hull(bm, input=bm.verts)
    bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert)}), context='VERTS')
    bmesh.ops.dissolve_limit(bm, angle_limit=.02, verts=bm.verts, edges=bm.edges)
    return finish(name, bm, mat)


def box(name, lo, hi, mat, M=Matrix()):
    return hull(name, [(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])], mat, M)


def tube(name, p0, p1, r0, r1, mat, side, mid=None, flat=.8):
    """A limb: a sheet folded into a four-sided tube. mid=(place, size) adds a fold partway."""
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized()
    u = (Vector(side) - d * d.dot(Vector(side))).normalized(); v = d.cross(u)
    rings = [(p0, r0)] + ([(p0.lerp(p1, mid[0]), mid[1])] if mid else []) + [(p1, r1)]
    vs = [c + a for c, r in rings for a in (u * r, v * r * flat, -u * r, -v * r * flat)]
    fs = [(0, 1, 2, 3), tuple(range(len(vs) - 4, len(vs)))]
    for k in range(len(rings) - 1):
        for i in range(4):
            j = (i + 1) % 4; a, b, c, e = k * 4 + i, k * 4 + j, k * 4 + 4 + j, k * 4 + 4 + i
            fs += [(a, b, c), (a, c, e)] if i % 2 else [(a, b, e), (b, c, e)]
    return sheet(name, vs, fs, mat)


def strip(name, pts, outs, widths, mat, ridge=.18, thick=.0022):
    """A long strip with one fold down its length. outs = which way it faces at each point."""
    vs = []; n = len(pts)
    for i, (p, o, w) in enumerate(zip(pts, outs, widths)):
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        o = (o - d * d.dot(o)).normalized(); s = d.cross(o)
        vs += [p - s * w / 2, p + o * w * ridge, p + s * w / 2]
    fs = [f for i in range(n - 1) for f in ((3*i, 3*i+1, 3*i+4, 3*i+3), (3*i+1, 3*i+2, 3*i+5, 3*i+4))]
    return sheet(name, vs, fs, mat, thick=thick)


def cutout(name, pts, frame, lift, mat, thick=.0022):
    """A flat piece cut with scissors, laid on a facet. frame = (origin, right, up, out)."""
    o, r, u, n = frame; k = len(pts)
    lo = [o + r * x + u * y + n * lift for x, y in pts]; hi = [p + n * thick for p in lo]
    return sheet(name, lo + hi, [tuple(range(k)), tuple(range(k, 2 * k))] +
                 [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], mat)
