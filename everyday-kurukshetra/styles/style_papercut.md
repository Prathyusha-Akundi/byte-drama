# Style: papercut

The `origami` look, built from reusable Blender assets instead of one-off code. First used for episode 4; the assets are
listed in `assets/papercut/INDEX.md`. This file repeats what it needs from `styles/style_origami.md`, so there is no need to read that one too.

Paths here start from the project folder, `everyday-kurukshetra/`.

The rules in `shorts_rules.md` and `CLAUDE.md` still apply, and for Shorts `shorts_rules.md` wins. This file only covers the look and how it is made.

## Look

- **Flat folded planes only.** Every surface is a flat facet with a hard fold between facets. No smooth or rounded forms.
- **Real paper:** visible fibres, slight thickness, folds rubbed paler as if handled, a barely uneven surface.
- **Large soft window light** from the left, real shadows, and enough cool fill that **both eyes are clearly readable**.
  Shallow focus on the lead's near eye.
- **Colour:** muted pastels for the wall, desk and props. The lead's top can change by episode (blue in 4, baby pink in 5); her face,
  curls and skin stay the same. If results call for stronger
  colours (`shorts_rules.md` section 9), show me stills first.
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
- Poses, lighting presets and render settings: see "Approved with
  episode 4" below.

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
| Lead's top (strong blue, episode 4) | `#1f4f9e` | `#a9c3e6` |
| Lead's jeans | `#4e6680` | `#c2cedb` |

- **Light:** warm window from the left at 92 W, warm light on the back wall at 22 W, cool rim at 12 W, cool fill at .6.
- **Fibre strength:** .24 on the pastel papers, .13 on hair, .15 on the blue top, .22 on jeans, .26 on skin. Stronger looks
  like scratches on dark or strong colours.
- **Camera in these stills:** 86 mm lens (36 mm sensor height), f/1.5.
- **Render:** Cycles, 1080x1920, 192 samples, denoised, AgX Medium High Contrast, exposure .25.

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

1. **Plan** (`shorts_rules.md` step 1), with the asset list: REUSE, VARIANT or NEW, as in `CLAUDE.md`. Wait for my approval.
2. **Stills:** the key expressions, one picture each. Wait for my approval.
3. **Frame 1** at phone size, 360 x 640. Wait for my approval.
4. **Previs:** this is the rough cut. The whole film, small, with captions and sound, plus the filled-in check table. I review
   the motion here.
5. **Full render** only after I approve the previs and every failure is fixed or waived.

## Making an episode

`episodes/04-just-2-minutes-papercut/` is the example for the code only. Don't copy its
opening (she works quietly) or its length (60s); `shorts_rules.md` forbids both. Like any episode it has `script.py` (with `STYLE = "papercut"`) and
`sound.py`; its shots are in `scene.py`, which Blender runs. New Shorts need one
file per scene, which isn't built yet. Needs Blender 5.3 in `/Applications` and an Apple GPU.

```bash
python engine/film.py stills $E 0 4.5              # 48 samples, half size: about 1 second a picture
python engine/film.py previs $E                    # previs.mp4, small and rough, with sound: about 10 minutes for 60 seconds
python engine/film.py render $E                    # final.mp4: about 2 hours for 60 seconds
```

- **Run Blender once at a time.** Three at once left 461 of 711 pictures blank. `film.py` finds blank pictures and draws them again.
- Don't put `caffeinate` in front of the command: Sanskrit text then fails. Run it beside it: `caffeinate -i -w $$ &`.
- The video is 24 fps. Pose `n` is shown from `n / 12` seconds.

| File | What it does |
|---|---|
| `engine/papercut/materials.py` | the shared papers |
| `engine/papercut/people.py` | people: faces, hair, clothes, hands. Add a person in `PEOPLE` |
| `engine/papercut/things.py` | the office and props |
| `engine/papercut/rig.py` | `Actor` and `Thing` to place and pose them, `FACES`, `LIGHT`, camera, render settings |
| `engine/papercut/play.py` | runs an episode's `scene.py`: talking mouths, blinks, pop-up cards, held-pose variations |

These use `paper.py` in `../style-test/origami/`. Leave that folder unchanged; it is the origami test.

**A shot** is a function that builds its set once and returns `pose(t)`. `act()` sets the pose and face together. The places in
the example (`near`, `desk`, `report`, `call`, `over`) can be copied into a new episode.

## Approved with episode 4

- **Expressions:** neutral, worried, forced, tired, hurt, firm, smile, blink, startled, glee, sly, plead; talking mouths 1 to 4.
- **Light:** morning, afternoon, dusk (`LIGHT` in `rig.py`). At dusk the laptop lights her face so it stays readable.
- **Calls** are cards that stand up from their bottom edge like a pop-up book, and fold away the same way.
- **Her tea** is in her far hand, so the cup is seen.
- **The phone's light** must stay soft, or her skin turns pale. In the opening it falls only on her.
- Text on a lit phone screen is dark; on a dark screen it is white.

## Not built yet

- Anyone standing or walking; only sitting at the desk and head-and-shoulders are tried.
- Any room but the office and the café.

## LATER

- **The shoulder fold:** a crease appears from neck to armpit as a pale rubbed line, a short wait, then the shoulder folds
  in along it, goes slightly too far and settles. It worked in the origami test. Not part of char_base or the expressions.
