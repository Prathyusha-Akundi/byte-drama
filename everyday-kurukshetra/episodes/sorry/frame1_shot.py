# Frame 1 of "Sorry": Meera in her room in the evening, typing to Riya. It becomes the first shot of scene.py.
SHE = M.Translation((.0, 0, 0)) @ M.Rotation(R(16), 4, 'Z')
ROOM = M.Translation((.245, .55, .28)) @ M.Scale(.62, 4); Thing('room_bedroom', ROOM); her = Actor('char_lead_red', SHE)
for o in bpy.data.objects:                               # evening outside
    if o.name.startswith('sky'): o.material_slots[0].material = bpy.data.materials['sky_night']
import things; things.sheets.MATS.clear(); things.sheets.MATS.update({m.name: m for m in bpy.data.materials})
was = set(bpy.data.objects); wall = (V((0, 1.475, 0)), *things.FACE[1:])
for x, w, h in ((-.95, .17, .42), (-.77, .14, .60), (-.62, .12, .34), (-.49, .14, .52)):
    things.cutout('building', things.rect(x, .35, x + w, .35 + h), wall, .003, 'blue', .003)
    for i in range(2):
        for j in range(3): things.cutout('lit window', things.rect(x + .03 + i * .055, .42 + j * .10, x + .055 + i * .055, .46 + j * .10), wall, .008, 'sky_afternoon', .002)
for o in set(bpy.data.objects) - was: o.matrix_world = ROOM @ o.matrix_world
for o in her.parts:
    if o.parent_bone[:4] in ('thig', 'shin'): o.hide_render = True
PH = V((0, -.285, .470)); TILT = -24                     # the phone, seen from her: its screen leans back to face her eyes
phone = Thing('prop_phone_chat', SHE @ M.Translation(PH) @ M.Rotation(R(TILT), 4, 'X') @ M.Rotation(R(180), 4, 'Z'))
side = lambda e: (PH + V((e * .078, -.022, -.070 - .012 * e)), (-e * .62, -.10, .80), (e * .55, -1, .15), (e * .9, .1, -1), 'hold')
her.pose(lean=7, yaw=-10, pitch=13, roll=5, tip=2, R_=side(-1), L_=side(1), shrug=.022)
her.face('plead', **dict(dict(brow='hurt', lid='wide', gaze=(0, -3), mouth='worried'), **LOOK))
camera((.050, -4.6, .822), (.035, 0, .727), lens=36 * 4.6 / .69, fstop=5, focus=(0, -.10, .74))
area('dusk window', (-1.7, -1.3, 1.7), (0, 0, .6), (1.1, 1.3), 52, (1, .72, .56)); area('lamp', (.8, -2.3, 1.2), (0, 0, .68), (1.2, 1.2), 34, (1, .86, .70)); area('rim', (1.0, 1.0, 1.6), (0, 0, .7), (.5, .8), 20, (.72, .78, 1))
area('phone glow', SHE @ (PH + V((0, .02, .05))), SHE @ V((0, -.05, .76)), (.10, .16), .55, (.74, .86, 1))
b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (.62, .58, .90, 1); b.inputs[1].default_value = .42
