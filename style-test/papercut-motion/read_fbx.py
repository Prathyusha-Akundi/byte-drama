"""Mixamo FBX -> clips/<name>.json: for every frame, where each joint is and how far each bone has turned from its T-pose.
blender -b --factory-startup -P read_fbx.py -- outdir file ..."""
import bpy, sys, os, json
out, *files = sys.argv[sys.argv.index('--') + 1:]
KEEP = 'Hips Spine Spine1 Spine2 Neck Head LeftShoulder LeftArm LeftForeArm LeftHand RightShoulder RightArm RightForeArm RightHand LeftUpLeg LeftLeg LeftFoot LeftToeBase RightUpLeg RightLeg RightFoot RightToeBase LeftHandMiddle1 LeftHandMiddle2 LeftHandMiddle3 RightHandMiddle1 RightHandMiddle2 RightHandMiddle3'.split()
for f in files:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
    sc = bpy.context.scene; arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); a, b = map(int, arm.animation_data.action.frame_range)
    bones = {k: next(x.name for x in arm.data.bones if x.name.split(':')[-1] == k) for k in KEEP if any(x.name.split(':')[-1] == k for x in arm.data.bones)}
    rot = lambda m: m.to_3x3().normalized()
    W = arm.matrix_world; rest = {k: W @ arm.data.bones[n].matrix_local for k, n in bones.items()}
    d = dict(fps=sc.render.fps, rest={k: list(m.translation) for k, m in rest.items()}, frames=[])
    for fr in range(a, b + 1):
        sc.frame_set(fr); W = arm.matrix_world; row = {}
        for k, n in bones.items(): m = W @ arm.pose.bones[n].matrix; row[k] = list(m.translation) + list((rot(m) @ rot(rest[k]).inverted()).to_quaternion())
        d['frames'].append(row)
    name = os.path.basename(f)[:-4].lower().replace(' ', '_'); json.dump(d, open(f'{out}/{name}.json', 'w')); print('CLIP', name, len(d['frames']), len(bones), 'bones', d['fps'], 'fps')
