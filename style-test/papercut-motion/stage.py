"""A bare paper stage for the motion tests, and the camera for each clip."""
from move import *
import rig, materials
from paper import sheet
SECS, STEP = 5, 12

def setup(size=.5, samples=40, w=6, h=5):
    bpy.ops.wm.read_factory_settings(use_empty=True); rig.render_setup(size, samples); sc = bpy.context.scene
    with bpy.data.libraries.load(f'{rig.LIB}/materials/paper.blend', link=True) as (a, b): b.materials = list(a.materials)
    materials.sheets.MATS.clear(); materials.sheets.MATS.update({m.name: m for m in b.materials})
    y0, y1 = -max(4, w), 2.1
    sheet('floor', [(-w, y0, 0), (w, y0, 0), (w, y1, 0), (-w, y1, 0), (0, y0, 0), (.6, y1, 0)], [(0, 4, 5, 3), (4, 1, 2, 5)], 'floor')
    sheet('wall', [(-w, y1, 0), (.6, y1, 0), (w, y1, 0), (-w, y1, h), (-.9, y1, h), (w, y1, h)], [(0, 1, 4, 3), (1, 2, 5, 4)], 'wall')
    rig.area('window', (-3.4, -3.4, 3.3), (0, 0, .9), (2.2, 2.8), 430, (1, .93, .82)); rig.area('on the wall', (-2.6, -2.2, 4.2), (.6, 2.1, 1.2), (3, 3), 90, (1, .88, .74)); rig.area('rim', (2.6, 1.2, 2.8), (0, -.2, 1.1), (.9, 1.6), 40, (.86, .92, 1)).data.spread = R(70)
    b = sc.world.node_tree.nodes['Background']; b.inputs[0].default_value = (.72, .80, 1, 1); b.inputs[1].default_value = .60

# clip: where the camera stands from her, its height, lens, how much it follows, the face
VIEW = dict(dodge=dict(off=(1.0, -5.2, 1.05), look=.86, lens=78), kick=dict(off=(-2.6, -4.7, 1.15), look=.98, lens=66))

def look(clip, path, t):
    """The camera follows a smoothed middle of her path."""
    v = VIEW[clip]; near = [path(max(0, min(SECS, t + d))).P for d in (-.6, -.4, -.2, 0, .2, .4, .6)]; c = sum(near, V()) / 7; c.z = 0
    return c + V(v['off']), c + V((0, 0, v['look'])), v['lens']
