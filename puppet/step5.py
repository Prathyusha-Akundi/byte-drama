"""Step 5: portrait lighting on a dark grey backdrop, and the five fixes that bring her closer to the reference."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from puppet import *
HERE = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=HERE + '/step4/puppet_step4.blend')
D = bpy.data; S = bpy.context.scene; link = S.collection.objects.link
cam, rig = D.objects['cam'], D.objects['lights']

# ---------- backdrop: one curved sheet of mottled dark grey paper that turns with the camera ----------
for o in [o for o in D.objects if o.is_shadow_catcher or o.type == 'LIGHT']: D.objects.remove(o)
S.render.film_transparent = False
prof = [(-6, 0), (1.2, 0)] + [(1.2 + 1.2 * np.sin(a), 1.2 - 1.2 * np.cos(a)) for a in np.linspace(.1, np.pi / 2, 16)] + [(2.4, 6)]
me = D.meshes.new('Backdrop'); n = len(prof)
me.from_pydata([(x, y, z) for x in (-6, 6) for y, z in prof], [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]); me.shade_smooth()
back = D.objects.new('Backdrop', me); link(back); back.parent = rig
m = D.materials.new('Backdrop'); m.use_nodes = True; nt = m.node_tree; p = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); p.inputs['Roughness'].default_value = .95
nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.5; nz.inputs['Detail'].default_value = 8; nz.inputs['Roughness'].default_value = .65
rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = .3, .7
rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (.017, .017, .019, 1), (.026, .026, .028, 1)
tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(nz.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], p.inputs['Base Color']); me.materials.append(m)

# ---------- lights: big soft key, gentle fill, two rims for the black hair ----------
def light(name, loc, watts, size, color, at=(0, 0, 1.3)):
    l = D.objects.new(name, D.lights.new(name, 'AREA')); link(l); l.data.energy, l.data.size, l.data.color = watts, size, color; l.location = loc; aim(l, at); l.parent = rig; return l
WARM, COOL = (1, .94, .86), (.9, .95, 1)
light('Key', (-1.6, -2.4, 2.5), 125, 2.6, WARM); light('Fill', (2.2, -2.4, 1.5), 48, 3.0, (1, .97, .94))
light('RimLeft', (-1.5, 1.3, 2.3), 26, 1.4, COOL); light('RimRight', (1.6, 1.2, 2.2), 30, 1.4, WARM); light('Wash', (0, .2, 3.4), 22, 1.5, (1, 1, 1), (0, 2.2, 1.2))
light('EyeSpark', (-1.0, -2.6, 2.3), 24, 1.1, (1, 1, 1))              # the only light the bead eyes reflect
for n_ in ('Key', 'Fill', 'Wash'): D.objects[n_].visible_glossy = False
D.lights['EyeSpark'].shape = 'DISK'
S.world.node_tree.nodes['Background'].inputs[0].default_value = (.04, .04, .042, 1)
S.view_settings.look = 'AgX - Base Contrast'; S.view_settings.exposure = .42
S.cycles.samples = 128

# ---------- skin: matte, less orange, freckles, pores, pinker nose and ears ----------
R = np.random.default_rng(5); norm = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def coords(me): c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', c); return c.reshape(-1, 3)
def grade(mat, sat, val):
    """Wash out and lighten a material's colour; returns its nodes for further work."""
    nt = D.materials[mat].node_tree; p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); s = p.inputs['Base Color']
    h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value, h.inputs['Value'].default_value = sat, val
    nt.links.new(s.links[0].from_socket, h.inputs['Color']); nt.links.new(h.outputs[0], s); return nt, p
nt, p = grade('Skin', 1.02, .60); pos = nt.nodes.new('ShaderNodeTexCoord').outputs['Object']
def noise(scale, detail, lo, hi, amount):
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value, n.inputs['Detail'].default_value = scale, detail; nt.links.new(pos, n.inputs['Vector'])
    m = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(n.outputs[0], m.inputs[0]); m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[4].default_value = lo, hi, amount; return m.outputs[0]
def tint(fac, color):
    m = nt.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; c = [i for i in m.inputs if i.type == 'RGBA']; s = p.inputs['Base Color']
    nt.links.new(fac, m.inputs[0]); nt.links.new(s.links[0].from_socket, c[0]); c[1].default_value = color; nt.links.new(next(o for o in m.outputs if o.type == 'RGBA'), s)
tint(noise(420, 1, .68, .74, .40), (.075, .026, .013, 1)); tint(noise(70, 5, .45, .75, .22), (.25, .10, .048, 1)); tint(noise(150, 3, .55, .75, .20), (.13, .048, .021, 1))
head = D.objects['Head']; q = coords(head.data) - V(0, 0, HZ); ax = np.abs(q[:, 0])
pink = .75 * np.exp(-(ax / .021)**2 - ((q[:, 2] + .032) / .018)**2) * (q[:, 1] < -.085) + .55 * np.clip((ax - .092) / .010, 0, 1) * (np.abs(q[:, 2]) < .08)
head.data.attributes.new('pink', 'FLOAT', 'POINT').data.foreach_set('value', pink.astype(np.float32))
at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'pink'; tint(at.outputs['Fac'], (.30, .078, .042, 1))
b_ = nt.nodes.new('ShaderNodeBump'); b_.inputs['Distance'].default_value, b_.inputs['Strength'].default_value = .0005, .5
nt.links.new(noise(480, 5, .3, .7, 1), b_.inputs['Height']); nt.links.new(p.inputs['Normal'].links[0].from_socket, b_.inputs['Normal']); nt.links.new(b_.outputs[0], p.inputs['Normal'])
p.inputs['Roughness'].default_value, p.inputs['Specular IOR Level'].default_value = .78, .16

# ---------- cloth: slightly faded, with lint standing off it ----------
grade('KurtaCotton', 1.0, .72); grade('DupattaCotton', 1.08, .80)
def fuzz(ob, name, count, length, width, color, alpha=.6, lift=.5, where=None):
    """Tiny flat hairs as a mesh, so the step 6 rig can carry them along."""
    me = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); co = coords(me)
    t = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', t); t = t.reshape(-1, 3)
    if where: t = t[where(co[t].mean(1))]
    cr = np.cross(co[t[:, 1]] - co[t[:, 0]], co[t[:, 2]] - co[t[:, 0]]); a = np.linalg.norm(cr, axis=1)
    pick = R.choice(len(t), count, p=a / a.sum()); n = norm(cr[pick]); o = (co[t[pick]] * R.dirichlet((1, 1, 1), count)[..., None]).sum(1)
    d = R.normal(size=(count, 3)); d = norm(d - (d * n).sum(-1, keepdims=True) * n); L = R.uniform(.4, 1, count)[:, None] * length; b = np.cross(n, d) * width; e = np.cross(n, d) * L * R.normal(size=(count, 1)) * .4
    up = R.uniform(.3, 1, count)[:, None] * lift
    P = np.stack([o - b, o + b, o + (n * up + d * .5) * L + e + b * .7, o + (n * up + d * .5) * L + e - b * .7, o + (n * up * 1.3 + d) * L], 1).reshape(-1, 3); i = np.arange(count) * 5
    m = D.meshes.new(name); m.from_pydata(P.tolist(), [], np.stack([i, i + 1, i + 2, i + 3], 1).tolist() + np.stack([i + 3, i + 2, i + 4], 1).tolist())
    f = D.objects.new(name, m); link(f); f.parent = ob; f.matrix_parent_inverse = ob.matrix_world.inverted(); f.matrix_world = ob.matrix_world.copy()
    mt = D.materials.new(name); mt.use_nodes = True; pb = next(x for x in mt.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
    pb.inputs['Base Color'].default_value, pb.inputs['Roughness'].default_value, pb.inputs['Alpha'].default_value = (*color, 1), .9, alpha; m.materials.append(mt)
fuzz(D.objects['Kurta'], 'KurtaLint', 60000, .0032, .000035, (.21, .016, .022)); fuzz(D.objects['Dupatta'], 'DupattaLint', 30000, .0032, .000035, (.56, .27, .022))
fuzz(D.objects['Trousers'], 'TrouserLint', 22000, .0030, .000035, (.60, .50, .35)); fuzz(D.objects['Body'], 'ArmFuzz', 22000, .0026, .000035, (.36, .17, .08), .5, .45, lambda c: c[:, 2] > .5)
next(n for n in D.materials['Fuzz'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Alpha'].default_value = .5

# ---------- hair: finer and matte, inside a soft cloud of frizz ----------
hair = D.objects['Hair']; hc = hair.data; K = 96; N = len(hc.curves)
P = np.empty(N * K * 3, np.float32); hc.attributes['position'].data.foreach_get('vector', P); P = P.reshape(N, K, 3)
rad = np.empty(N * K, np.float32); hc.attributes['radius'].data.foreach_get('value', rad); hc.attributes['radius'].data.foreach_set('value', rad * .72)
T = np.linspace(0, 1, K); pick = R.choice(N, 15000, replace=False); w = np.zeros((15000, K, 3))
for f in (3, 7, 15, 28): w += np.sin(2 * np.pi * (f * T[None, :, None] * R.uniform(.7, 1.3, (15000, 1, 3)) + R.random((15000, 1, 3)))) * R.normal(size=(15000, 1, 3)) / f**.6
F = (P[pick] + w * .0065 * np.clip(T * 4 - .35, 0, 1)[None, :, None]).astype(np.float32)
fc = D.hair_curves.new('HairFrizz'); fc.add_curves([K] * 15000); fc.attributes['position'].data.foreach_set('vector', F.ravel())
(fc.attributes.get('radius') or fc.attributes.new('radius', 'FLOAT', 'POINT')).data.foreach_set('value', np.tile(.00007 * (1 - .6 * T), 15000).astype(np.float32))
fo = D.objects.new('HairFrizz', fc); link(fo); fo.parent = hair.parent; fo.matrix_world = hair.matrix_world.copy(); fc.materials.append(hc.materials[0])
h = next(n for n in hc.materials[0].node_tree.nodes if n.type == 'BSDF_HAIR_PRINCIPLED')
h.inputs['Color'].default_value = (.0050, .0040, .0040, 1); h.inputs['Roughness'].default_value, h.inputs['Radial Roughness'].default_value = .38, .6

# ---------- a lash line, so closed eyes read as closed ----------
for s in 'LR':
    a = np.linspace(-1.25, 1.25, 40); r = .0112 * 1.10 + .0011; cu = D.curves.new('Lash.' + s, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .00062; cu.bevel_resolution = 3
    sp = cu.splines.new('POLY'); sp.points.add(39)
    for i, x in enumerate(a): sp.points[i].co = (r * np.sin(x), -r * np.cos(x), 0, 1); sp.points[i].radius = max(.15, 1 - (abs(x) / 1.25)**3)
    lo = D.objects.new('Lash.' + s, cu); link(lo); lo.parent = D.objects['LidUpper.' + s]
    for k in range(3):                                                 # tucked away while the eye is open
        dr = lo.driver_add('scale', k).driver; v = dr.variables.new(); v.name = 'u'; v.targets[0].id = D.objects['Face']; v.targets[0].data_path = '["lid_upper"]'; dr.expression = 'min(1, max(.01, (u - .15) * 5))'
    cu.materials.append(D.materials['BrowHair'])

if __name__ == '__main__':
    studio_device(); bpy.context.view_layer.update()
    face = D.objects['Face']
    def look(**kw):
        for k in ('lid_upper', 'lid_lower', 'mouth_smile', 'mouth_width', 'brow_raise'): face[k] = float(kw.get(k, 0))
        face.update_tag()
    part = os.environ.get('PART', 'ab')                                # a and b can run side by side
    if 'a' in part:
        bpy.ops.wm.save_as_mainfile(filepath=OUT + '/puppet_step5.blend')
        shoot(cam, rig, 'portrait', 0, 1.27, .92, 1000, 1500); shoot(cam, rig, 'full', 0, .80, 1.90, 800, 1200); shoot(cam, rig, 'close', -14, 1.45, .34, 1000, 1000)
    if 'b' in part:
        shoot(cam, rig, 'threequarter', -32, 1.27, .92, 1000, 1500); shoot(cam, rig, 'cloth', -10, 1.10, .26, 1000, 1000, (-.02, -.06))
        look(lid_upper=1, lid_lower=1); shoot(cam, rig, 'blink', 0, 1.45, .34, 600, 600)
        look(mouth_smile=.85, mouth_width=.6, lid_upper=.12, lid_lower=.8, brow_raise=.45); shoot(cam, rig, 'smiling', 0, 1.45, .34, 600, 600)
