"""Everyone in the papercut style -> assets/papercut/char_*.blend.  blender -b --factory-startup -P people.py -- [name ...]
One skeleton and one set of face pieces for all. Every part is rigid and follows ONE bone. They face -Y, sitting, origin on the seat."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from materials import *
from math import sin, cos, pi, radians as R
from mathutils import Vector as V, Matrix as M
from paper import sheet, hull, tube, strip, cutout

HEAD = M.Translation((0, -.034, .740)) @ M.Scale(1.14, 4)        # face coordinates -> body coordinates
UP, FORE = .265, .235                                            # arm lengths
PEOPLE = dict(
    char_base=dict(skin='base', top='plain', collar='plain', legs='trousers', hair='brown_hair', style='short', width=1, jaw=1, lip='man_lip', brow=1),
    char_lead=dict(skin='lead', top='top', collar='collar', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='collar'),
    char_lead_v2=dict(skin='lead', top='top', collar='collar', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='collar'),      # char_lead with the faces made for episode 5
    char_lead_pink=dict(skin='lead', top='pink', collar='pink_collar', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='pink_collar', puff=1),
    char_lead_red=dict(skin='lead', top='red', collar='red', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='note', puff=1, fill=1),
    char_lead_peach=dict(skin='lead', top='peach', collar='peach_collar', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='note', fill=1),
    char_lead_lavender=dict(skin='lead', top='lavender', collar='lavender_collar', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='note', fill=1),
    char_lead_mint=dict(skin='lead', top='mint', collar='mint_collar', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='note', fill=1),
    char_lead_yellow=dict(skin='lead', top='mustard', collar='mustard_collar', legs='jeans', hair='hair', style='curls', width=1, jaw=1, lip='lip', brow=1, stud='note', fill=1),
    char_brother=dict(skin='lead', top='mustard', collar='mustard_collar', legs='jeans', hair='hair', style='boy', width=.86, jaw=1.06, lip='man_lip', brow=.9, flat=1, head=(1.44, .757)),      # a child: place him at about .74 size
    char_amma=dict(skin='lead', top='olive', collar='olive_collar', legs='cafe_low', hair='hair', style='plait', width=1.06, jaw=1.08, lip='man_lip', brow=.9, stud='mustard', sari=('cafe_low', 'mustard'), bindi=1),
    char_dadi=dict(skin='friend', top='faint', collar='faint', legs='cup', hair='grey_hair', style='bun', width=1.02, jaw=1.10, lip='man_lip', brow=.8, stud='mustard', sari=('cup', 'olive'), glasses=1),
    char_dadi_yellow=dict(skin='friend', top='cafe_low', collar='cafe_low', legs='note', hair='grey_hair', style='bun', width=1.02, jaw=1.10, lip='man_lip', brow=.8, stud='mustard', sari=('note', 'blue'), glasses=1),
    char_dadi_pink=dict(skin='friend', top='olive', collar='olive_collar', legs='pink', hair='grey_hair', style='bun', width=1.02, jaw=1.10, lip='man_lip', brow=.8, stud='mustard', sari=('pink', 'red'), glasses=1),
    char_brother_blue=dict(skin='lead', top='blue', collar='blue', legs='trousers', hair='hair', style='boy', width=.86, jaw=1.06, lip='man_lip', brow=.9, flat=1, head=(1.44, .757)),
    char_brother_green=dict(skin='lead', top='green', collar='green', legs='jeans', hair='hair', style='boy', width=.86, jaw=1.06, lip='man_lip', brow=.9, flat=1, head=(1.44, .757)),
    char_friend=dict(skin='friend', top='teal', collar='teal_collar', legs='trousers', hair='hair', style='bob', width=1, jaw=1.06, lip='lip', brow=.95, stud='orange'),
    char_farah=dict(skin='friend', top='teal', collar='teal_collar', legs='trousers', hair='brown_hair', style='waves', width=1, jaw=1.04, lip='lip', brow=.9, stud='mustard'),
    char_riya=dict(skin='colleague', top='plum', collar='plum_collar', legs='trousers', hair='brown_hair', style='long', width=1, jaw=1.09, lip='lip', brow=1.1, hoops='mustard'),
    # students for the hall, in muted colours
    char_student_a=dict(skin='base', top='plain', collar='plain', legs='trousers', hair='hair', style='boy', width=1.08, jaw=1.08, lip='man_lip', brow=1.1, flat=1),
    char_student_b=dict(skin='colleague', top='faint', collar='faint', legs='jeans', hair='hair', style='plait', width=1, jaw=1.03, lip='lip', brow=.9, stud='mustard'),
    char_student_c=dict(skin='manager', top='cafe_low', collar='cafe_low', legs='trousers', hair='brown_hair', style='swept', width=1.1, jaw=1.12, lip='man_lip', brow=1.2, flat=1),
    char_student_d=dict(skin='lead', top='wall', collar='wall', legs='jeans', hair='hair', style='bob', width=1, jaw=1.05, lip='lip', brow=1),
    char_colleague=dict(skin='colleague', top='mustard', collar='mustard_collar', legs='jeans', hair='brown_hair', style='waves', width=1, jaw=1.10, lip='lip', brow=.9, buttons=1),
    char_manager=dict(skin='manager', top='olive', collar='olive_collar', legs='trousers', hair='hair', style='swept', width=1.16, jaw=1.17, lip='man_lip', brow=1.35, buttons=1, flat=1, beard=1))
# face pieces: brows (inner end up, outer end up, middle up); lids (how far down, how much the outer corner droops)
BROWS = dict(neutral=(0, 0, 0), raised=(.009, .007, .003), worried=(.012, -.003, .001), hurt=(.014, -.007, .001), firm=(-.001, .001, .001), happy=(.005, .003, .003), sly=(-.002, .007, .002), trapped=(.0085, .0015, .002), vexed=(-.0020, .0004, .0006), angry=(-.0095, .0065, .0005))
LIDS = dict(wide=(.08, 0), open=(.22, 0), soft=(.34, .15), tired=(.55, .55), hurt=(.42, 1), half=(.70, .3), shut=(1.22, .2), glare=(.36, -1))
MOUTHS = dict(  # where the lips meet, upper lip, lower lip, how far open
    flat=([(-.0245, 0), (-.011, .0010), (0, -.0004), (.011, .0010), (.0245, 0)], 1, 1, 0),
    worried=([(-.0240, -.0050), (-.012, .0004), (0, .0012), (.012, .0004), (.0240, -.0050)], .9, 1, 0),
    forced=([(-.0350, .0085), (-.018, .0020), (0, .0004), (.018, .0020), (.0350, .0085)], .8, .8, .52),
    pressed=([(-.0235, -.0004), (-.012, 0), (0, 0), (.012, 0), (.0235, -.0004)], .62, .62, 0),
    sad=([(-.0265, -.0110), (-.013, -.0004), (0, .0026), (.013, -.0004), (.0265, -.0110)], .9, 1.1, 0),
    calm=([(-.0280, .0045), (-.014, .0008), (0, -.0010), (.014, .0008), (.0280, .0045)], .95, 1, 0),
    smile=([(-.0330, .0110), (-.017, .0008), (0, -.0022), (.017, .0008), (.0330, .0110)], .9, .95, 0),
    grin=([(-.0350, .0130), (-.018, .0040), (0, .0010), (.018, .0040), (.0350, .0130)], .8, .9, .95),
    um=([(-.0150, .0002), (-.008, .0010), (0, .0004), (.008, .0010), (.0150, .0002)], .85, .9, .14),
    uneasy=([(-.0185, -.0024), (-.010, .0006), (0, .0012), (.010, .0006), (.0185, -.0024)], .9, .95, .46),
    talk1=([(-.0235, .0010), (-.012, .0016), (0, .0008), (.012, .0016), (.0235, .0010)], .95, 1, .30),
    talk2=([(-.0225, .0010), (-.011, .0020), (0, .0012), (.011, .0020), (.0225, .0010)], .95, 1, .62),
    talk3=([(-.0230, .0014), (-.012, .0030), (0, .0024), (.012, .0030), (.0230, .0014)], .95, 1, 1.0),
    talk4=([(-.0145, .0010), (-.008, .0026), (0, .0022), (.008, .0026), (.0145, .0010)], 1.1, 1.1, .72),
    shout=([(-.0265, -.0008), (-.0165, .0028), (0, .0032), (.0165, .0028), (.0265, -.0008)], .95, 1.05, 1.25))
GAZE = [(x, y) for x in (-2, -1, 0, 1, 2) for y in (-3, -2, -1, 0, 1)]
HAIRLINE = [(e * x, y, z) for e in (-1, 1) for x, y, z in ((.054, -.0640, .100), (.074, -.0585, .070), (.084, -.034, .030))]      # closes the gap between forehead and hair
HANDS = dict(type_a=(.30, 0), type_b=(.30, 2), rest=(.16, None), hold=(.62, None), tap=(.75, None), grip=(.69, None))       # finger curl, lifted finger


def skeleton(name, w):
    arm = bpy.data.objects.new(name, bpy.data.armatures.new(name)); bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
    bones = [('hips', None, (0, 0, 0), (0, 0, .06)), ('chest', 'hips', (0, 0, .03), (0, 0, .57)), ('neck', 'chest', (0, -.006, .555), (0, -.01, .62)), ('head', 'neck', (0, -.012, .622), (0, -.012, .90))]
    bones += [(f'hair{s}', 'head', (x, y, .755), (x, y, .60)) for s, x, y in (('R', -.09, .0), ('L', .09, .0), ('B', 0, .08))]
    for s, e in (('R', -1), ('L', 1)):
        x = e * .166 * w; bones += [(f'up{s}', 'chest', (x, .004, .531), (x, .004, .531 - UP)), (f'fore{s}', f'up{s}', (x, .004, .531 - UP), (x, .004, .531 - UP - FORE)),
                                    (f'hand{s}', f'fore{s}', (x, .004, .531 - UP - FORE), (x, .004, .531 - UP - FORE - .1)),
                                    (f'thigh{s}', 'hips', (e * .088, -.02, .045), (e * .105, -.455, .058)), (f'shin{s}', f'thigh{s}', (e * .105, -.455, .058), (e * .105, -.40, -.45))]
    for n, up, a, b in bones:
        o = arm.data.edit_bones.new(n); o.head, o.tail = a, b
        if up: o.parent = arm.data.edit_bones[up]
    bpy.ops.object.mode_set(mode='OBJECT'); return arm


class Person:
    def __init__(s, name, look):
        global HEAD
        size, up = look.get('head', (1.14, .740)); HEAD = M.Translation((0, -.034, up)) @ M.Scale(size, 4)      # a child's head is larger for the body
        s.k, s.arm = look, skeleton(name, look['width']); s.skin, s.lid = 'skin_' + look['skin'], 'lid_' + look['skin']
        s.body(); s.arms(); s.legs(); s.face(); getattr(s, look['style'])()

    def on(s, bone, make, swap='', join=False):
        """Everything make() folds follows one bone. swap = 'group:name' marks a piece that is exchanged for others in its group."""
        was = set(bpy.data.objects); make(); new = [o for o in bpy.data.objects if o not in was]
        if join and len(new) > 1:
            with bpy.context.temp_override(active_object=new[0], object=new[0], selected_objects=new, selected_editable_objects=new): bpy.ops.object.join()
            new = new[:1]
        b = s.arm.data.bones[bone]
        for o in new:
            o.parent, o.parent_type, o.parent_bone = s.arm, 'BONE', bone
            o.matrix_parent_inverse = (b.matrix_local @ M.Translation((0, b.length, 0))).inverted()
            if swap: o['swap'] = swap
        return new

    def body(s):
        w = s.k['width']; bust = .45 if s.k.get('flat') else 1
        base = dict(NS=(.066, -.030, .588), B=(.080, -.108 - .034 * bust, .375), W=(.066 + .02 * (1 - bust), -.100, .215), Hm=(.092, -.128, .045), S=(.188, .004, .553), P=(.142, -.022, .395), Ws=(.118 + .02 * (1 - bust), 0, .215),
                    Hs=(.172, 0, .045), NB=(.052, .045, .602), BB=(.085, .092, .42), Bw=(.06, .066, .21), Bh=(.09, .118, .045))
        mid = dict(Vn=(0, -.108, .478), Cb=(0, -.126, .36), Cw=(0, -.112, .212), Ch=(0, -.134, .045), Kt=(0, .056, .597), K1=(0, .080, .42), K2=(0, .056, .21), K3=(0, .108, .045))
        vs = {k: V(p) for k, p in mid.items()}
        for e, t in ((-1, 'r'), (1, 'l')): vs.update({k + t: V((e * x * (w if k not in ('NS', 'NB') else 1), y, z)) for k, (x, y, z) in base.items()})
        half = 'Vn NS B|Vn B Cb|NS S P|NS P B|Cb B W|Cb W Cw|B P Ws|B Ws W|Cw W Hm|Cw Hm Ch|W Ws Hs|W Hs Hm|Kt K1 NB|K1 BB NB|NB BB P|NB P S|K1 K2 Bw|K1 Bw BB|BB Bw Ws|BB Ws P|K2 K3 Bh|K2 Bh Bw|Bw Bh Hs|Bw Hs Ws|NS NB S'
        names = list(vs); fs = [[names.index(n if n in vs else n + t) for n in f.split()] for f in half.split('|') for t in 'rl']
        torso, = s.on('chest', lambda: sheet('torso', list(vs.values()), fs, s.k['top'], thick=.004, offset=-1), 'body:full')
        cut = torso.copy(); cut.data = torso.data.copy(); cut.name = 'torso cut'; cut['swap'] = 'body:bust'; bpy.context.scene.collection.objects.link(cut)   # head and shoulders only, for call cards
        import bmesh; bm = bmesh.new(); bm.from_mesh(cut.data)
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, .345), plane_no=(0, 0, -1), clear_outer=True); bm.to_mesh(cut.data); bm.free()
        ns, vn = vs['NSl'], vs['Vn']; mir = lambda v: V((-v.x, v.y, v.z)); up = V((0, .012, 0))
        def trim():
            sheet('skin at the collar', [ns + up, mir(ns) + up, vn + up * 1.5, V((.03, .03, ns.z + .01)), V((-.03, .03, ns.z + .01))], [(0, 2, 1), (0, 1, 4, 3)], s.skin)
            if 'head' in s.k: hull('chest skin', [(x, y, z) for x, y, z in ((-.056, .03, .60), (.056, .03, .60), (-.056, -.022, .585), (.056, -.022, .585), (-.05, .02, .47), (.05, .02, .47), (0, -.096, .486))], s.skin)      # a child's collar shows more
            if 'fill' in s.k: hull('chest skin', [(e * x, y, z) for e in (-1, 1) for x, y, z in ((.060, .03, .600), (.0615, -.025, .588), (.045, .02, .47))] + [(0, -.1015, .485)], s.skin)      # no gap inside the collar from the side
            for e, t in () if s.k.get('sari') else ((-1, 'r'), (1, 'l')):          # a sari blouse has no collar
                n, b = vs['NS' + t], vs['NB' + t]; f = V((0, -.007, .002)); o = V((e * .034, -.004, -.026))
                sheet('collar', [b + f * .2 + V((0, 0, .012)), n + f + V((0, 0, .010)), vn + f, vn + f + V((e * .022, -.004, .012)), n + f + o, b + o + V((0, .01, 0))], [(0, 1, 5), (1, 4, 5), (1, 2, 3), (1, 3, 4)], s.k['collar'], thick=.003)
            if s.k.get('buttons'):
                a, b = vs['Vn'], vs['Cb']; out = V((0, -1, .12)).normalized()
                strip('placket', [a.lerp(b, t) + out * .003 for t in (.05, .98)], [out] * 2, [.026, .026], s.k['collar'], .05, .002)
                for t in (.22, .62): c = a.lerp(b, t) + out * .0065; hull('button', [c + V((.0055 * cos(i * pi / 3), y, .0055 * sin(i * pi / 3))) for i in range(6) for y in (0, -.002)], 'white')
        s.on('chest', trim)
        if s.k.get('sari'):                              # one wide sheet from the right hip over the left shoulder and down the back, with a border
            def sari():
                a = [V(p) for p in ((-.150, -.085, .200), (-.085, -.150, .345), (-.010, -.152, .450), (.062, -.090, .580), (.070, .010, .622), (.080, .110, .520), (.080, .140, .200))]
                b = [V(p) for p in ((.090, -.158, .030), (.158, -.110, .190), (.182, -.080, .360), (.214, -.045, .520), (.216, .010, .592), (.205, .090, .500), (.205, .110, .200))]
                c = [p.lerp(q, .5) + V(o) for p, q, o in zip(a, b, ((0, -.030, 0), (0, -.034, 0), (0, -.040, 0), (.0, -.020, .012), (0, 0, .010), (0, .02, 0), (0, .02, 0)))]; n = len(a)
                sheet('sari', a + c + b, [(k * n + i, k * n + i + 1, k * n + n + i + 1, k * n + n + i) for k in (0, 1) for i in range(n - 1)], s.k['sari'][0], thick=.003)
                sheet('border', [p + V((0, -.004, .003)) for p in a] + [p.lerp(q, .26) + V((0, -.005, .003)) for p, q in zip(a, c)], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], s.k['sari'][1], thick=.002)
            s.on('chest', sari)
        s.on('neck', lambda: hull('neck', [(x * 1.08 * (1.15 if s.k.get('flat') else 1), y - .006, z) for z, k in ((.545, 1.05), (.665, .88)) for x, y in ((-.045 * k, 0), (.045 * k, 0), (-.026, -.036 * k), (.026, -.036 * k), (-.025, .045), (.025, .045))], s.skin))

    def arms(s):
        for t, e in (('R', -1), ('L', 1)):
            S = V((e * .166 * s.k['width'], .004, .531)); E = S + V((0, 0, -UP)); W = E + V((0, 0, -FORE)); side = V((1, 0, 0)); w = s.k['width']
            def upper():
                tube('upper arm', S.lerp(E, .4), S.lerp(E, 1.0), .036 * w, .031 * w, s.skin, side)
                tube('sleeve', S + V((0, 0, .014)), S.lerp(E, .66), .046 * w, .055 * w, s.k['top'], side, (.3, .057 * w), .9)
                hull('shoulder', [S + V(p) * .046 * w for p in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, .75), (.6, .6, .4), (-.6, .6, .4), (.6, -.6, .4), (-.6, -.6, .4), (0, 0, -.8))], s.k['top'])
            s.on('up' + t, upper)
            def fore():
                hull('elbow', [E + V(p) * .0345 * w for p in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))], s.skin)      # fills the joint at any bend
                tube('forearm', E, W + V((0, 0, .004)), .034 * w, .021 * w, s.skin, side, (.25, .037 * w))
            s.on('fore' + t, fore)
            for shape, (curl, lift) in HANDS.items(): s.on('hand' + t, lambda: s.hand(W, -e, curl, lift, shape), 'hand%s:%s' % (t, shape))

    def hand(s, W, thumb, curl, lift, shape):
        """Hanging down, back of the hand to the front (-Y). thumb = which way it points: always towards the body."""
        d, b, x_ = V((0, 0, -1)), V((0, -1, 0)), V((1, 0, 0)); k = .95 * (1.1 if s.k.get('flat') else 1)
        at = lambda x, y, z=0: W + (x_ * x + d * y + b * z) * k
        hull('palm', [at(-.020, -.006), at(.020, -.006), at(-.032, .066), at(.032, .066), at(0, .03, .015), at(0, .064, .013), at(0, .0, -.012), at(0, .06, -.010), at(0, -.006, .014)], s.skin)
        for i in range(4):
            q = i if thumb < 0 else 3 - i; x = -.0245 + i * .0163; l = (.052, .064, .068, .058)[3 - q]
            c1, c2 = curl - (.34 if lift == i else 0), curl * 2.1; c1 += .5 * (shape == 'tap' and (i if thumb > 0 else 3 - i) != 3); a = (i - 1.5) * (.10 if curl < .5 else .03)
            if shape == 'tap' and (i if thumb > 0 else 3 - i) == 3: c1, c2 = .05, .12                      # only the pointing finger is straight
            f = x_ * sin(a) + d * cos(a); p0 = at(x, .060, .002); p1 = p0 + (f * cos(c1) - b * sin(c1)) * l * .52 * k; p2 = p1 + (f * cos(c2) - b * sin(c2)) * l * .5 * k
            strip('finger', [p0, p1, p2], [b] * 3, [.0165 * k, .0152 * k, .008 * k], s.skin, .30, .005)
        under = -.034 if shape == 'hold' else -.052 if shape == 'grip' else -.012
        strip('thumb', [at(thumb * .018, .010, -.002), at(thumb * .042, .042, under * .8), at(thumb * .038, .072, under * 1.5)], [b] * 3, [.021 * k, .017 * k, .008 * k], s.skin, .30, .005)

    def legs(s):
        m = s.k['legs']; hips = [(-.165, .0, .02), (.165, .0, .02), (-.10, -.12, .07), (.10, -.12, .07), (-.10, .115, .06), (.10, .115, .06), (-.15, -.05, -.03), (.15, -.05, -.03), (-.12, .10, -.03), (.12, .10, -.03), (0, -.13, .06), (-.13, 0, .10), (.13, 0, .10)]
        s.on('hips', lambda: hull('hips', hips, m))
        for t, e in (('R', -1), ('L', 1)):
            a, k, f = V((e * .088, -.02, .045)), V((e * .105, -.455, .058)), V((e * .105, -.40, -.45)); o = V((e, 0, 0))
            def thigh():
                tube('thigh', a, k, .098, .064, m, V((0, 0, 1)), (.45, .086), .95)
                if m != 'jeans': return
                for i in range(17):                                                                        # side seam, one stitch at a time
                    u = .16 + i * .048; r = (.098 - .012 * u / .45 if u < .45 else .086 - .022 * (u - .45) / .55) * .95; c = a.lerp(k, u) + o * (r + .0005); d = (k - a).normalized() * .0065
                    strip('stitch', [c - d, c + d], [o, o], [.0036, .0036], 'stitch', .1, .0015)
            s.on('thigh' + t, thigh); s.on('shin' + t, lambda: tube('shin', k, f, .061, .050, m, V((0, -1, 0)), (.3, .066), .9))

    # ---------- face: a mask of flat planes. The eye planes and the mouth plane are the same for everyone, so all share the cut pieces.
    def face(s):
        j = s.k['jaw']; a, b, c = V((.0085, -.088, .052)), V((.076, -.054, .050)), V((.0150, -.0870, -.036)); n = (b - a).cross(c - a).normalized()
        on = lambda x, z: V((x, a.y - (n.x * (x - a.x) + n.z * (z - a.z)) / n.y, z)); low = -.108 - .012 * bool(s.k.get('beard'))
        side = dict(NI=a, T=b, NS=c, K=on(.073, -.026), Bh=V((.052, -.058, .100)), MS=V((.043, -.0740, -.062)), J=V((.057 * j, -.040, -.074)), Ch=V((.0190 * j, -.0850, low)), Tb=V((.074, .008, .050)), Kb=V((.078, .010, -.03)), Jb=V((.052 * j, .015, -.070)))
        mid = dict(F0=V((0, -.072, .108)), F1=V((0, -.0925, .050)), N2=V((0, -.1110, -.0285)), Cu=V((0, -.050, low + .006)))
        names = list(mid) + [k + e for k in side for e in 'rl']; pts = list(mid.values()) + [V((e * v.x, v.y, v.z)) for v in side.values() for e in (-1, 1)]; ix = names.index
        half = 'F0 Bh NI|F0 NI F1|Bh T NI|F1 NI N2|NI NS N2|NI T K NS|NS K MS|K J MS|J Ch MS|T Tb Kb K|K Kb Jb J|Bh Tb T|J Cu Ch|J Jb Cu'
        fs = [[ix(x if x in mid else x + e) for x in t.split()] for t in half.split('|') for e in 'rl']
        fs += [[ix(x) for x in t.split()] for t in 'NSr NSl N2|NSr Chr Chl NSl|NSr MSr Chr|NSl MSl Chl|Chr Chl Cu'.split('|')]
        def ears():
            for e in (-1, 1):
                sheet('ear', [V((e * x, y, z)) for x, y, z in ((.0785, -.008, .012), (.098, .016, .016), (.095, .018, -.008), (.081, -.002, -.034), (.086, .004, -.006))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], s.skin, HEAD, .003)
                if s.k.get('stud'): hull('stud', [V((e * .088, -.006, -.034)) + V(d) * .0075 for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))], s.k['stud'], HEAD)
                if s.k.get('hoops'):
                    a = [pi / 2 + i * pi / 7 for i in range(15)]; strip('hoop', [HEAD @ V((e * (.097 + .020 * cos(q)), -.042, -.062 + .024 * sin(q))) for q in a], [V((0, -1, 0))] * 15, [.0062] * 15, s.k['hoops'], 0, .0030)
        s.on('head', lambda: sheet('face', pts, fs, s.skin, HEAD)); s.on('head', ears)
        h3 = HEAD.to_3x3(); frames = {}
        for e in (-1, 1):
            nn = V((e * n.x, n.y, n.z)); nn = nn if nn.y < 0 else -nn; up = (V((0, 0, 1)) - nn * nn.z).normalized(); rt = up.cross(nn); rt = rt if rt.x * e > 0 else -rt
            o = on(.0425, .003); frames[e] = (HEAD @ V((e * o.x, o.y, o.z)), h3 @ rt, h3 @ up, (h3 @ nn).normalized())
        w, top = .0235, .0128; eye = [(-w, -.003), (-w * .55, top * .72), (0, top), (w * .55, top * .82), (w, .0010), (w * .55, -.0082), (0, -.0104), (-w * .6, -.0082)]
        both = lambda f: lambda: [f(e, fr) for e, fr in frames.items()]
        s.on('head', both(lambda e, fr: cutout('eye', eye, fr, .0004, 'white', .0014)))
        for x, y in GAZE:
            def iris(e, fr):
                cx, cy = x * .0036 * e + (.001 if e > 0 else -.001), .001 + y * .0024; disc = lambda r, x, y, n=10: [(x + r * cos(i * 2 * pi / n + .3), y + r * sin(i * 2 * pi / n + .3)) for i in range(n)]
                cutout('iris', clip(disc(.0104, cx, cy), eye), fr, .0019, 'iris', .0008); cutout('pupil', clip(disc(.0055, cx, cy), eye), fr, .0028, 'black', .0007)
                cutout('glint', clip(disc(.0023, cx - .0036 * e, cy + .0042, 5), eye), fr, .0036, 'white', .0005)
            s.on('head', both(iris), f'gaze:{x},{y}', join=True)
        for name, (down, dr) in LIDS.items():
            def lid(e, fr):
                cut = top - down * .0222; ein, eout = min(cut + .0035 * dr, top), min(cut - .0070 * dr, top)
                lo = [(-w * 1.06, min(-.0015, ein)), (-w * .5, ein * .92), (0, (ein + eout) / 2 + .0012), (w * .55, eout * .94), (w * 1.10, min(.002, eout) - .0045 * dr)]
                cutout('lid', lo + [(w * .98, .0085 - .003 * dr), (w * .5, .0158), (0, .0176), (-w * .6, .0132)] + [(-w * 1.10, .0030)] * (down > 1), fr, .0036, s.lid, .0015)
                cutout('lash', lo + [(w * (1.12 if s.k.get('flat') else 1.30), lo[4][1] + .0020 - .0045 * dr)] + [(x, y + t) for (x, y), t in list(zip(lo, (.0012, .0028, .0036, .0040, .0044)))[::-1]], fr, .0051, 'black', .0012)
            s.on('head', both(lid), f'lid:{name}', join=True)
        if s.k.get('bindi'): s.on('head', lambda: hull('bindi', [HEAD @ V((.0058 * cos(i * pi / 4), y, .064 + .0058 * sin(i * pi / 4))) for i in range(8) for y in (-.0905, -.0935)], 'red'))
        if s.k.get('glasses'):
            def glasses(e, fr):
                o, rt, up, nn = fr; a = [i * pi / 7 for i in range(15)]; strip('rim', [o + (rt * .0330 * cos(q) + up * .0255 * sin(q) + nn * .0145) * 1.14 for q in a], [nn] * 15, [.0052] * 15, 'black', 0, .0024)
                strip('side piece', [o + (rt * .0325 + nn * .0135) * 1.14, HEAD @ V((e * .092, .012, .014))], [V((e, 0, 0))] * 2, [.0052] * 2, 'black', 0, .0024)
            s.on('head', both(glasses)); s.on('head', lambda: strip('bridge', [HEAD @ V((x, -.1085, .006)) for x in (-.013, 0, .013)], [V((0, -1, 0))] * 3, [.0050] * 3, 'black', 0, .0024))
        for name, (inner, outer, tilt) in BROWS.items():
            def brow(e, fr):
                z = .0285; h = s.k['brow']; bi, bo = (-.021, z - .001 + inner), (.026, z - .0035 + outer); mx, my = .006, z + .0045 + tilt + (inner + outer) * .35
                cutout('brow', [(bi[0], bi[1] - .0035 * h), (mx, my - .0036 * h), bo, (mx + .001, my + .0026 * h), (bi[0] + .001, bi[1] + .0040 * h)], fr, .0008, 'black' if s.k['hair'] == 'hair' else 'brown_hair', .0024)
            s.on('head', both(brow), f'brow:{name}', join=True)
        for name, m in MOUTHS.items(): s.on('head', lambda: s.mouth(*m), f'mouth:{name}')
        if s.k.get('beard'): s.on('head', s.beard)
        if s.k.get('puff'): s.on('head', s.puff, 'mouth:puff')

    @staticmethod
    def at(x, z, lift): return V((x, -.0870 + (-.036 - z) * (.0020 / .072) + max(0, abs(x) - .0165) * .47 - lift, z))     # on the skin round the mouth, which folds back at the sides

    def bent(s, name, a, b, lift, mat, thick):
        """A piece between two edges, bent over the face like the skin under it."""
        n = len(a); return sheet(name, [s.at(x, y - .069, lift) for x, y in a + b], [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)], mat, HEAD, thick)

    def mouth(s, line, up, lo, gap):
        lip = s.k['lip']; U = [d * up for d in (0, .0056, .0046, .0056, 0)]; D = [d * lo for d in (0, .0064, .0084, .0064, 0)]
        off = lambda base, t, sign: [(x, y + sign * max(d, .0004)) for (x, y), d in zip(base, t)]
        if not gap:
            s.bent('lower lip', line, off(line, D, -1), .0022, lip, .0020); s.bent('upper lip', off(line, U, 1), line, .0030, lip, .0024); s.bent('lips meet', line, off(line, [.0014] * 5, -1), .0047, 'black', .0006); return
        top = [(x, y + .0012 * w) for (x, y), w in zip(line, (0, 1, 1, 1, 0))]; low = off(line, [gap * .0145 * w for w in (0, .82, 1, .82, 0)], -1)
        s.bent('open', top, low, .0010, 'black', .0008); s.bent('teeth', top, off(top, [min(.0062, gap * .0110) * w for w in (0, .9, 1, .9, 0)], -1), .0020, 'white', .0008)
        s.bent('lower lip', low, off(low, D, -1), .0026, lip, .0020); s.bent('upper lip', off(top, U, 1), top, .0032, lip, .0024)

    def puff(s):
        """Lips pressed shut and both cheeks full."""
        s.mouth([(-.0150, -.0010), (-.007, .0006), (0, 0), (.007, .0006), (.0150, -.0010)], 1.1, 1.1, 0)
        for e in (-1, 1):
            c, out = V((e * .040, -.0700, -.047)), V((e * .5, -.86, 0)); across = V((e * .86, .5, 0))
            hull('cheek', [c + out * q + across * (r * cos(a * pi / 4)) + V((0, 0, r * sin(a * pi / 4))) for r, q in ((.027, -.006), (.022, .006), (.011, .011)) for a in range(8)], s.skin, HEAD)

    def beard(s):
        for e in (-1, 1): s.bent('moustache', [(e * .001, .0225), (e * .013, .0215), (e * .026, .0165), (e * .034, .0095)], [(e * .001, .0125), (e * .013, .0118), (e * .025, .0088), (e * .034, .0080)], .0034, s.k['hair'], .003)
        s.bent('goatee', [(-.017, -.0190), (-.007, -.0165), (.007, -.0165), (.017, -.0190)], [(-.012, -.046), (-.005, -.052), (.005, -.052), (.012, -.046)], .0030, s.k['hair'], .003)

    # ---------- hair
    def cap(s, extra=(), nape=-.09):
        c = [(0, -.064, .116), (-.05, -.050, .110), (.05, -.050, .110)] + [(e * x, y, z) for e in (-1, 1) for x, y, z in ((.083, -.030, .062), (.087, .018, .03), (.078, .045, max(-.05, nape)), (.05, .098, nape), (.062, .098, .07), (.046, .02, .134))]
        s.on('head', lambda: hull('cap', c + [(0, .124, 0), (0, .122, .06), (0, .02, .143), (0, .09, .118), *extra], s.k['hair'], HEAD))

    def crown(s, drop):
        """Flat strips from the parting down over the head."""
        def make():
            rnd = random.Random(11)
            for e in (-1, 1):
                for i in range(8):
                    f = R(8 + i * 11.5); cx, cy = cos(f) * e, sin(f); lift = .004 * (i % 2); o = (cx, cy, .15)
                    q = [((e * .003, -.045 + .135 * i / 7, .139 - .018 * (i / 7) ** 2 + lift), (e * .2, .1, 1)), ((cx * .062, .012 + cy * .078, .122 + lift), (cx * .6, cy * .6, 1)), ((cx * (.094 + lift), .012 + cy * (.112 + lift), .045), o), ((cx * (.095 + lift), .014 + cy * (.120 + lift), drop), o)]
                    strip('crown', [HEAD @ V(p) for p, _ in q], [V(o) for _, o in q], [.020, .040, .050, .052], s.k['hair'], .20, .0024)
                q = [((e * .001, -.074, .122), (0, -.7, .7)), ((e * .040, -.076, .106), (e * .3, -.8, .5)), ((e * .079, -.053, .056), (e * .75, -.6, .1)), ((e * .094, -.022, .010), (e, -.3, 0)), ((e * .097, -.006, drop), (e, -.2, 0))]
                strip('front', [HEAD @ V(p) for p, _ in q], [V(o) for _, o in q], [.014, .036, .044, .042, .040], s.k['hair'], .20, .0024)
        s.on('head', make)

    def lock(s, path, width, amp, turns, round_, phase=0):
        """A strip pleated into a zigzag. round_ = 1 winds it into a ringlet, 0 keeps the pleats side to side."""
        pts = [V(p) for p in path]; n = turns * 4 + 1; P, O, W = [], [], []
        for i in range(n):
            u = i / (n - 1); q = u * (len(pts) - 1); k = min(int(q), len(pts) - 2); c = pts[k].lerp(pts[k + 1], q - k); d = (pts[k + 1] - pts[k]).normalized()
            out = V((c.x, c.y - .01, 0)).normalized(); side = d.cross(out).normalized(); a = i * pi / 2 + phase; g = amp * min(1, .35 + u * 1.6) * (1 - .35 * max(0, u - .8) / .2)
            r = side * cos(a) + out * sin(a) * round_; P.append(c + r * g); O.append((out + r * .9).normalized()); W.append(width * (min(1, .6 + u * 2) if u < .85 else max(.12, (1 - u) / .15)))
        strip('lock', P, O, W, s.k['hair'], .16, .0022)

    def curls(s):
        """Long loose ringlets, each from its own strip, spread over the shoulders and back."""
        s.cap(HAIRLINE); s.crown(-.005); rnd = random.Random(5); j = lambda k: rnd.uniform(-k, k); z0 = .745
        def ring(path, i, turns): s.lock(path, .023 + .006 * rnd.random(), .0165 + .005 * rnd.random(), turns, 1, i * 2.3)
        for t, e in (('R', -1), ('L', 1)):
            def side():
                for i in range(10):
                    f = i / 9; y = -.040 + .115 * f; front = max(0, 1 - f * 2.2); x = .098 + .012 * sin(f * pi)
                    ring([(e * x, y - .004, z0 + .045), (e * (x + .018 + j(.006)), y - .006, .665), (e * (x + .034 + j(.014) - .02 * front), y - .052 * front + .02 * f, .56), (e * (x + .020 + j(.022) - .03 * front), y - .105 * front + .045 * f, .375 + .05 * f + j(.03))], i, 5)
            s.on('hair' + t, side)
        def back():
            for i in range(11):
                x = (i - 5) * .024; ring([(x * .8, .085 - abs(x) * .3, z0 + .03), (x * 1.1, .125 - abs(x) * .25, .63), (x * 1.35, .155 - abs(x) * .2, .51), (x * 1.4, .140 - abs(x) * .2, .35 + j(.03))], i, 5)
        s.on('hairB', back)

    def waves(s):
        s.cap(HAIRLINE); s.crown(-.03); z0 = .735
        for t, e in (('R', -1), ('L', 1)):
            def side():
                for i, (x, y, tip) in enumerate(((.100, -.034, .575), (.112, -.012, .545), (.114, .018, .54), (.108, .046, .55))):
                    s.lock([(e * .100, y * .6 - .010, z0 + .03), (e * (x + .006), y - .012, .66), (e * (x + .016), y - .018, .60), (e * (x - .004), y - .020, tip)], .050, .0100, 3, .35, i * 2.1)
            s.on('hair' + t, side)
        s.on('hairB', lambda: [s.lock([((i - 3) * .032, .098, z0 + .03), ((i - 3) * .036, .128, .65), ((i - 3) * .038, .120, .53 + .012 * (i % 2))], .052, .011, 3, .4, i * 1.9) for i in range(7)])

    def bob(s):
        """Straight and loose, cut just above the shoulders."""
        s.cap(HAIRLINE); s.crown(-.03); z0 = .735
        for t, e in (('R', -1), ('L', 1)):
            def side():
                for i, (x, y) in enumerate(((.106, -.040), (.114, -.014), (.115, .016), (.110, .046))):
                    q = [(e * .100, y * .7 - .008, z0 + .035), (e * (x + .006), y - .010, .675), (e * (x + .008), y - .014, .620), (e * (x - .010), y - .022, .572 + .006 * (i % 2))]
                    strip('bob', [V(p) for p in q], [V((e, -.35 + i * .25, 0))] * 4, (.040, .050, .050, .040), s.k['hair'], .20, .0026)
            s.on('hair' + t, side)
        s.on('hairB', lambda: [strip('bob', [V(((i - 3) * .030, .098, z0 + .03)), V(((i - 3) * .036, .126, .67)), V(((i - 3) * .036, .112, .575))], [V(((i - 3) * .1, 1, 0))] * 3, (.046, .050, .040), s.k['hair'], .20, .0026) for i in range(7)])

    def long(s):
        """Straight, loose and long, in front of the shoulders and down the back, with a fringe swept to one side."""
        s.cap(HAIRLINE); s.crown(-.02); z0 = .735
        def fringe():
            for i in range(3):
                q = [((.030 - i * .012, -.050, .140), (0, -.5, 1)), ((.006 - i * .012, -.0830, .116), (0, -1, .5)), ((-.040 - i * .006, -.0800, .082 + i * .010), (-.4, -1, .2)), ((-.082 - i * .002, -.0560, .036 + i * .012), (-.9, -.6, 0))]
                strip('fringe', [HEAD @ V(p) + V((0, -.002 * i, 0)) for p, _ in q], [V(o) for _, o in q], [.020, .034, .032, .014], s.k['hair'], .18, .0024)
            for e in (-1, 1): strip('temple', [HEAD @ V((e * x, y, z)) for x, y, z in ((.066, -.056, .092), (.083, -.046, .050), (.090, -.030, .004), (.092, -.018, -.040))], [V((e * .7, -.8, 0))] * 4, [.022, .034, .034, .024], s.k['hair'], .18, .0024)
        s.on('head', fringe)
        for t, e in (('R', -1), ('L', 1)):
            def side():
                for i, (x, y, tip) in enumerate(((.104, -.030, .440), (.114, -.008, .425), (.118, .020, .415), (.112, .048, .410))):
                    front = max(0, 1 - i * .5); q = [(e * .100, y * .7 - .004, z0 + .035), (e * (x + .004), y - .006, .670), (e * (x + .012), y - .030 * front, .585), (e * (x + .002), y - .085 * front - .01, .500), (e * (x - .012), y - .090 * front - .01, tip)]
                    strip('long', [V(p) for p in q], [V((e, -1.5 + i * .5, 0))] * 5, (.044, .060, .068, .062, .026), s.k['hair'], .20, .0026)
            s.on('hair' + t, side)
        s.on('hairB', lambda: [strip('long', [V(((i - 3) * .020, .088, z0 + .02)), V(((i - 3) * .034, .120, .66)), V(((i - 3) * .040, .140, .54)), V(((i - 3) * .039, .135, .40 + .008 * (i % 2)))], [V(((i - 3) * .1, 1, 0))] * 4, (.046, .052, .052, .030), s.k['hair'], .20, .0026) for i in range(7)])

    def bun(s):
        """Parted in the middle and tied low at the back."""
        s.cap(HAIRLINE); s.crown(-.01)
        s.on('head', lambda: hull('bun', [HEAD @ V((.050 * cos(a * pi / 4) * k, .128 + y, .010 + .046 * sin(a * pi / 4) * k)) for y, k in ((-.02, .8), (.012, 1), (.045, .6)) for a in range(8)], s.k['hair']))

    def plait(s):
        """Parted in the middle, one long plait brought forward over the right shoulder."""
        s.cap(HAIRLINE); s.crown(-.01)
        s.on('hairR', lambda: [s.lock([(-.075, .070, .735), (-.128, .030, .655), (-.138, -.050, .590), (-.112, -.128, .470), (-.100, -.140, .320), (-.100, -.140, .235)], .040, .011, 5, .5, k * pi) for k in (0, 1)])

    def swept(s):
        """Combed up and over from a low side parting, with a little grey above the ears."""
        s.cap([(-.03, -.062, .126), (.03, -.062, .126)])
        def top():
            for i in range(7):                                                                         # wide strips that overlap, each leaning to his left
                u = i / 6; x = -.060 + .108 * u; h = .030 * sin(pi * min(1, .28 + u * .72)) ** .7; fr = abs(x) * .30; d = lambda x: .042 * (x / .072) ** 2      # d: the head curves away at the sides
                q = [((x, -.071 + fr, .104 - d(x) * .3), (x * 8, -1, .3)), ((x + .004, -.080 + fr, .126 + h * .7 - d(x + .004)), (x * 9, -.8, .7)), ((x + .012, -.040, .143 + h - d(x + .012)), (x * 12, -.1, 1)), ((x + .012, .035, .144 + h * .5 - d(x + .012)), (x * 12, .3, 1)), ((x + .006, .100, .096 - d(x) * .7), (x * 8, .9, .5)), ((x * .95, .126, .02), (0, 1, 0))]
                strip('swept', [HEAD @ V(p) for p, _ in q], [V(o) for _, o in q], [.022, .034, .038, .038, .036, .028], s.k['hair'], .13, .0026)
            for e in (-1, 1):
                for i, (y, m) in enumerate(((-.030, 'grey_hair' if 'beard' in s.k else s.k['hair']), (-.006, s.k['hair']), (.024, s.k['hair']), (.054, s.k['hair']))):
                    q = [((e * .070, y, .108), (e, -.2, .5)), ((e * .0885, y, .062), (e, -.1, .1)), ((e * .087, y + .008, .014 if i < 2 else -.03), (e, 0, 0))]
                    strip('side', [HEAD @ V(p) for p, _ in q], [V(o) for _, o in q], [.034, .038, .022], m, .14, .0024)
        s.on('head', top)

    def short(s): s.cap()

    def boy(s):
        """Short and a little messy, with a fringe."""
        s.cap(HAIRLINE, nape=-.035); rnd = random.Random(8); j = lambda k: rnd.uniform(-k, k)
        def make():
            for i in range(9):                                                                         # from the crown forward, down over the forehead
                x = -.072 + .018 * i; c = abs(x) * .34; d = .030 * (x / .072) ** 2
                q = [((x * .5, .050, .148), (0, .2, 1)), ((x * .9, -.020, .150 - d + .004 * (i % 2)), (x * 5, -.2, 1)), ((x, -.074 + c, .122 - d * .8), (x * 6, -.8, .6)), ((x + .010 + j(.004), -.092 + c, .076 + j(.007)), (x * 5, -1, .1))]
                strip('fringe', [HEAD @ V(p) for p, _ in q], [V(o) for _, o in q], [.026, .034, .030, .008], s.k['hair'], .16, .0026)
            for e in (-1, 1):
                for i, y in enumerate((-.034, -.006, .024, .054, .084)):
                    q = [((e * .030, y * .7 + .02, .148), (e * .3, 0, 1)), ((e * .078, y, .108), (e, 0, .6)), ((e * .092, y, .058), (e, 0, .1)), ((e * (.090 - .010 * (i > 3)), y + .004, .012 - .012 * i + j(.006)), (e, 0, 0))]
                    strip('side', [HEAD @ V(p) for p, _ in q], [V(o) for _, o in q], [.024, .036, .036, .012], s.k['hair'], .16, .0026)
            for i in range(3): strip('tuft', [HEAD @ V(p) for p in ((-.012 + i * .012, .050, .146), (-.016 + i * .016, .062, .166), (-.026 + i * .024, .080, .176 + .006 * (i == 1)))], [V((0, -.6, 1))] * 3, [.018, .015, .004], s.k['hair'], .16, .0024)
        s.on('head', make)


def clip(poly, by):
    """Trim one cut piece to the outline of another."""
    if sum(by[i - 1][0] * by[i][1] - by[i][0] * by[i - 1][1] for i in range(len(by))) < 0: by = by[::-1]
    for i in range(len(by)):
        a, b = by[i - 1], by[i]; side = lambda q: (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]); out = []
        for j in range(len(poly)):
            c, d = poly[j - 1], poly[j]; sc, sd = side(c), side(d)
            if (sc >= 0) != (sd >= 0): t = sc / (sc - sd); out.append((c[0] + (d[0] - c[0]) * t, c[1] + (d[1] - c[1]) * t))
            if sd >= 0: out.append(d)
        poly = out
    return poly


if __name__ == '__main__':
    for name in sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else PEOPLE:
        path = f'{LIB}/{name}.blend'; start(path); Person(name, PEOPLE[name]); save(path)
