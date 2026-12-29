"""Papercut light and colour test. The origami lead stands in until char_base exists; origami's files are not changed.
blender -b --factory-startup -P light_test.py -- scale samples palette fill pose ..."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'origami')); sys.dont_write_bytecode = True
import bpy, paper as sheets
from bpy_extras.object_utils import world_to_camera_view as project
from scene import *

# name: (paper, fold line). Pale paper gets a slightly darker fold line. Her skin, hair, top and jeans stay as they are.
PALETTES = dict(
    origami={},
    cream=dict(wall=('#e9dcc6', '#cdb99c'), desk=('#d3b48e', '#b08d65'), stool=('#c2a07c', '#9d7c5a'), pot=('#d9a08f', '#b87c6b'),
               note=('#ead08f', '#c9aa62'), leaf=('#a3b896', '#7f9672'), cup=('#f0e6d4', '#cfbfa4'), floor=('#cdb79a', '#a99373')),
    sage=dict(wall=('#c3cfba', '#9fae95'), desk=('#d8bf9e', '#b59872'), stool=('#c4a688', '#9f8264'), pot=('#dba896', '#b98270'),
              note=('#efd9a4', '#cdb474'), leaf=('#8fab8b', '#6d8a6a'), cup=('#f2e9da', '#cfc1a9'), floor=('#c4b8a0', '#a0947c')),
    blush=dict(wall=('#e6c9bd', '#c7a395'), desk=('#d9c2a6', '#b69c7c'), stool=('#c0a490', '#9b7f6b'), pot=('#a9bda6', '#859b82'),
               note=('#ecd6a0', '#c9b070'), leaf=('#9db49a', '#7a9377'), cup=('#f3e8dc', '#d0c0ae'), floor=('#ccb3a2', '#a88f7e')))
HURT = dict(SAD, fold=0, far=0)          # head-down pose without the shoulder fold: the hardest one for the eyes

a = sys.argv[sys.argv.index('--') + 1:]
res, spp, pal, fill = float(a[0]), int(a[1]), a[2], float(a[3])
for name in a[4:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); sheets._img = None; sheets.MATS.clear()
    materials()
    for k, (c, w) in PALETTES[pal].items(): paper(k, c, worn=w, wear=.5, fibre=.24, crease=.012 if k == 'wall' else .0045)
    set_dressing(); light_and_camera(build(HURT if name == 'hurt' else POSES[name]), res, spp)
    sc = bpy.context.scene; sc.world.node_tree.nodes['Background'].inputs[1].default_value = fill
    bpy.context.view_layer.update(); eyes = {}
    for e, side in ((-1, 'near'), (1, 'far')):
        o = bpy.data.objects[f'white{e}']; q = [project(sc, sc.camera, o.matrix_world @ v.co) for v in o.data.vertices]
        eyes[side] = [min(v.x for v in q), 1 - max(v.y for v in q), max(v.x for v in q), 1 - min(v.y for v in q)]
    f = f'{HERE}/out/{pal}_{fill:g}_{name}'
    json.dump(eyes, open(f + '.json', 'w')); sc.render.filepath = f + '.png'; bpy.ops.render.render(write_still=True)
    print('RENDERED', f, flush=True)
