# Style: papercut

The `origami` look, built from reusable Blender assets instead of one-off code. **Not ready for an episode:** no assets
are built yet. This file repeats what it needs from `styles/style_origami.md`, so there is no need to read that one too.

Paths here start from the project folder, `everyday-kurukshetra/`.

The rules in `CLAUDE.md` still apply. This file only covers the look and how it is made.

## Look

- **Flat folded planes only.** Every surface is a flat facet with a hard fold between facets. No smooth or rounded forms.
- **Real paper:** visible fibres, slight thickness, folds rubbed paler as if handled, a barely uneven surface.
- **Large soft window light** from the left, real shadows, and enough cool fill that **both eyes are clearly readable**.
  Shallow focus on the lead's near eye.
- **Colour:** muted pastels for the wall, desk and props. The lead's top stays a strong blue.
- **Background:** simple folded-paper shapes, well out of focus. Few props.
- **Movement:** 12 poses a second, each held for two frames of a 24 fps video. No motion blur.
- **When a pose holds,** loop 3 tiny variations of it. Don't make a new one for every pose.
- **Lead's hair:** long loose curls made from zigzag-pleated strips.
- **Faces:** a mask of flat planes. Eyes, brows, lids and lips are separate cut-paper pieces, swapped to change expression
  and laid on with a tiny gap so they cast a shadow.
- Our own design. References are for mood only; don't copy one.

Reference stills, approved for origami: `../style-test/origami/out/approved/`.

## BUILDING ASSETS IN THIS STYLE
- One .blend file per asset, real-world scale, origin at the base.
- Use only the shared paper materials in assets/papercut/materials.
- Flat folded planes, visible fibres, slightly worn edges.
- Names: prop_cup_tea, room_office_day, char_lead.
- All characters share one skeleton and one expression set.
- Rigging: rigid folded parts, each attached to ONE bone. No
  stretching or smooth skin weights. Overlap parts slightly at
  elbows, shoulders and neck so no gaps show. Faces use swapped
  cut-paper pieces.
- Expressions: neutral, worried, forced smile, tired, hurt,
  calm-firm, relaxed smile, blink, and 4 talking mouths.
- New characters start from char_base: change the face, hair,
  skin tone, body size and clothes.
- Poses, lighting presets and render settings: list them here
  once they're approved.

## Approved: sage colours and light

Approved from the stills `../style-test/papercut/out/sage_0.6_neutral.png` and `sage_0.6_hurt.png`. Exact setup: `light_test.py`
in `../style-test/papercut/`, palette `sage`, fill `.6`.

| Part | Paper | Fold line |
|---|---|---|
| Wall | `#c3cfba` | `#9fae95` |
| Floor | `#c4b8a0` | `#a0947c` |
| Desk | `#d8bf9e` | `#b59872` |
| Stool | `#c4a688` | `#9f8264` |
| Pot | `#dba896` | `#b98270` |
| Leaves | `#8fab8b` | `#6d8a6a` |
| Picture, notes | `#efd9a4` | `#cdb474` |
| Cup | `#f2e9da` | `#cfc1a9` |
| Lead's skin | `#a26f4d` | `#dcb18d` |
| Lead's hair | `#17141a` | `#8a7d84` |
| Lead's top (strong blue) | `#1f4f9e` | `#a9c3e6` |
| Lead's jeans | `#4e6680` | `#c2cedb` |

- **Light:** warm window from the left at 92 W, warm light on the back wall at 22 W, cool rim at 12 W, cool fill at .6.
- **Fibre strength:** .24 on the pastel papers, .13 on hair, .15 on the blue top, .22 on jeans, .26 on skin. Stronger looks
  like scratches on dark or strong colours.
- **Camera in these stills:** 86 mm lens (36 mm sensor height), f/1.5.
- **Render:** Cycles, 1080x1920, 192 samples, denoised, AgX Medium High Contrast, exposure .25.

Not approved yet: poses, expressions and the curly hair. The stills use the origami lead as a stand-in.

## What origami taught us

**Paper**
- Turn the fibre direction on every facet. That is most of what makes a fold look real.
- Tie the fibres to the sheet, not to the room, so they don't swim when someone moves.
- Pale worn folds do more for the paper look than bumps do. On pale paper use a slightly darker fold line instead.
- Skin turns orange easily under warm light. Use a duller brown than looks right as a swatch.
- Brighten skin with light, not paler paint.

**Face and acting**
- The mouth area must fold back into the cheeks, or it looks like a muzzle or a beard.
- Lips must bend over the fold with the face. Keep the nose short and narrow.
- No hair strand may end near an eye or brow; it looks like a spike.
- Sadness needs inner brows up, lids drooping at the outer corners, eyes and mouth corners down, head bowed, all together.
- Swap mouth pieces in small steps, one per pose, matched to the loudness of the recording.
- Lock the hand to whatever it holds for the whole move.
- Keep the 3 held variations tiny: about 0.2 degrees on the head and body.

## How to work

1. **Asset list:** REUSE, VARIANT or NEW, as in `CLAUDE.md`. Wait for my approval.
2. **Stills:** the key expressions, one picture each. Wait for my approval.
3. **Previs:** the whole shot, small and rough, with sound. I review the motion here.
4. **Full render** only after I approve the motion.

## Code to start from

`../style-test/origami/`, Blender 5.3 and an Apple GPU. `paper.py` has the paper material and folding tools; `scene.py`
has the colours, room, light, camera and the lead. Leave that folder unchanged; it is the origami test.

## Not built yet

- **Shared paper materials:** save the material from `paper.py` as a .blend in `assets/papercut/materials`. It needs
  each mesh to have the `paper` UV map that `finish()` in `paper.py` makes.
- **char_base with a skeleton.** The origami lead has none: her code folds her afresh from numbers for every pose. Papercut
  needs her rebuilt as rigid parts on a skeleton, with an expression set and curly hair. Check early that no gaps show
  at the elbows, shoulders and neck when they bend.
- Everything else in the library: rooms, props, other people.
- **Connection to the episode tools:** captions, voices, verse, thumbnail and final render.

## LATER

- **The shoulder fold:** a crease appears from neck to armpit as a pale rubbed line, a short wait, then the shoulder folds
  in along it, goes slightly too far and settles. It worked in the origami test. Not part of char_base or the expressions.
