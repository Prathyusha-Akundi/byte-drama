"""The shared papers -> assets/papercut/materials/paper.blend.  blender -b --factory-startup -P materials.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
ROOT = os.path.normpath(f'{HERE}/../..'); LIB = f'{ROOT}/assets/papercut'; FILE = f'{LIB}/materials/paper.blend'
sys.path.insert(0, f'{ROOT}/../style-test/origami')
import bpy, paper as sheets

# name: (paper, fold line, fibre strength). None = the default.
SKINS = dict(lead=('#a26f4d', '#dcb18d', '#8c5a3a'), colleague=('#b5835c', '#e6c19c', '#9c6a47'), manager=('#a87a58', '#dfb896', '#8f6243'), base=('#b0835f', '#e0bd9a', '#96694a'), friend=('#bf8d66', '#ecc9a5', '#a5734f'))
PAPERS = dict(
    # approved sage colours
    wall=('#c3cfba', '#9fae95', .24), floor=('#c4b8a0', '#a0947c', .24), desk=('#d8bf9e', '#b59872', .24), stool=('#c4a688', '#9f8264', .24),
    pot=('#dba896', '#b98270', .24), leaf=('#8fab8b', '#6d8a6a', .24), note=('#efd9a4', '#cdb474', .24), cup=('#f2e9da', '#cfc1a9', .24),
    top=('#1f4f9e', '#a9c3e6', .15), collar=('#2d62b4', '#c3d6ef', .15), jeans=('#4e6680', '#c2cedb', .22), stitch=('#c98a3c', None, .32),
    hair=('#17141a', '#8a7d84', .13),
    # the other people
    brown_hair=('#4a2d22', '#a88470', .13), grey_hair=('#6d686b', '#b9b2b2', .13),
    mustard=('#d9a02c', '#f6dc9a', .18), mustard_collar=('#e3b04a', '#fae6b4', .18), olive=('#6f7448', '#c3c79c', .18), olive_collar=('#80865a', '#d3d7b0', .18),
    plain=('#cdbfae', '#ece2d4', .24), trousers=('#5b5560', '#b8b0bc', .22),
    pink=('#f4aaa6', '#fde0dc', .17), pink_collar=('#f8c2bd', '#feebe8', .17), teal=('#1f807d', '#a5d8d3', .15), teal_collar=('#2f9691', '#bfe5e0', .15),
    plum=('#5d2850', '#b98aae', .16), plum_collar=('#743662', '#dbb4cf', .16),
    peach=('#eda77c', '#fbdcc4', .17), peach_collar=('#f3bd98', '#fde8d8', .17), lavender=('#a595cf', '#dcd3ef', .17), lavender_collar=('#b9abdb', '#e8e1f5', .17), mint=('#9cc7a4', '#d9ecdc', .17), mint_collar=('#b3d6b9', '#e6f3e8', .17),
    # face pieces
    white=('#f1ebdf', None, .12), iris=('#3a2015', None, .2), black=('#120f12', None, .2), lip=('#7d2f2b', '#b5655a', .2), man_lip=('#8a4f3e', '#b98270', .2),
    # screen, phone, tea
    phone=('#24262c', '#8a8d96', .32), laptop=('#b9bcc0', '#f4f4f2', .32), keys=('#6f757d', None, .32), chai=('#a5673a', None, .32), steam=('#fffdf6', None, .1),
    report=('#3f4c69', '#93a0ba', .16), ink=('#e9dfcc', None, .15), faint=('#61708f', None, .15), orange=('#e8853a', '#f7c79a', .2), green=('#5ea676', '#b4dcc0', .2), red=('#d9534f', '#f0aaa4', .2),
    blue=('#7fb0cf', '#cfe3ee', .2), call_colleague=('#ecd7b8', '#cdb48f', .24), call_manager=('#cfd5c6', '#aab39f', .24),
    # cafe
    cafe_wall=('#ead9b8', '#cdb88f', .24), cafe_low=('#c98f78', '#a56f5a', .24), wood=('#9a6b4a', '#c79a78', .24), money=('#8f8d86', '#d6d3ca', .22), envelope=('#d9b98c', '#f0dcbb', .24),
    hang_up=('#b5140f', '#d8584f', .15),
    # out of the window
    sky_morning=('#cfdfea', '#b3c6d4', .2), sky_afternoon=('#f3d9a0', '#d8bb7c', .2), sky_dusk=('#b0647c', '#8c4a64', .2), sky_night=('#28284a', '#50507c', .2), city=('#a9b7b4', '#8a9a97', .2))
SMALL = {'white', 'iris', 'black', 'lip', 'man_lip'}      # tiny pieces: hardly any wear


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True); sheets._img = None; sheets.MATS.clear()
    big = sheets.fibre_image(); im = bpy.data.images.new('fibre', sheets.TEX, sheets.TEX, is_data=True)   # 8 bits a colour keeps the file small
    import numpy as np
    px = np.empty(sheets.TEX ** 2 * 4, np.float32); big.pixels.foreach_get(px); im.pixels.foreach_set(px); im.pack(); bpy.data.images.remove(big); sheets._img = im
    for k, (c, w, f) in PAPERS.items():
        if k in SMALL: sheets.paper(k, c, worn=w, wear=.3, fibre=f, crease=.0011)
        else: sheets.paper(k, c, worn=w, wear=.8 if k in ('hair', 'top', 'jeans') else .55, fibre=f, crease=.012 if k == 'wall' or 'sky' in k else .0045, thin=.25 if k in ('leaf', 'steam') else 0)
    for k, (c, w, lid) in SKINS.items():
        sheets.paper(f'skin_{k}', c, worn=w, wear=.6, fibre=.26); sheets.paper(f'lid_{k}', lid, worn=w, wear=.35, fibre=.2, crease=.0012)
    for m in bpy.data.materials: m.use_fake_user = True
    os.makedirs(os.path.dirname(FILE), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=FILE, compress=True)
    print('SAVED', FILE, len(bpy.data.materials), 'papers')


def start(path):
    """An empty file for one asset, with the shared papers linked in."""
    bpy.ops.wm.read_factory_settings(use_empty=True); sheets.MATS.clear()
    os.makedirs(os.path.dirname(path), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=path)
    with bpy.data.libraries.load(FILE, link=True, relative=True) as (a, b): b.materials = list(a.materials)
    sheets.MATS.update({m.name: m for m in bpy.data.materials})


def save(path):
    bpy.ops.wm.save_as_mainfile(filepath=path, compress=True)
    for f in (path + '1',):
        if os.path.exists(f): os.remove(f)                # Blender's own backup of the file just saved
    print('SAVED', path, len(bpy.data.objects), 'parts')


if __name__ == '__main__': build()
