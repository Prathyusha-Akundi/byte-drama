# Basic puppet creation

How the Everyday Kurukshetra puppet was made, how to use her in an episode, and what to know before
making another one. Everything is Blender driven by Python, in background mode.

## Set up a new computer

Made with Blender 5.3.1 on an Apple M4 Pro. The scripts expect a Mac with Blender in `/Applications`
and render on the GPU (Metal). They use a private Blender profile (`.blender/`), so your own Blender settings are not touched.

1. Download the MPFB 2.0.18 zip from https://extensions.blender.org/add-ons/mpfb/ and compare its
   SHA-256 with the one in `LICENCES.md`.
2. Install it into the private profile:

   ```bash
   BLENDER_USER_RESOURCES="$PWD/.blender" /Applications/Blender.app/Contents/MacOS/Blender --command extension install-file -r user_default --enable /path/to/mpfb.zip
   ```

3. Build her. Each step opens the file the step before it saved:

   ```bash
   for n in 1 2 3 4 5 6; do ./run.sh $n || break; done
   ```

The result is `puppet.blend` (about 175 MB). `.blend` files are not in git because GitHub rejects files
over 100 MB, so keep your own backup.

## Use her in an episode

`puppet.blend` contains two collections: `Puppet` (her) and `Studio` (camera, lights, backdrop). Open
it as below, or append the collections into another file. Textures are packed inside.

```python
import sys; sys.path.insert(0, '/path/to/puppet')
from use import *                       # run Blender with:  -- /output/folder

open_puppet()
look('worried')                         # neutral worried lonely steady smiling blink speaking
look('smiling', lid_upper=.3)           # a look with one slider changed
turn('head', 'X', 15); key(1)           # nod down, remember it at frame 1
turn('head', 'Z', 30); key(13)          # 12 frames later she has turned to her left
```

| Command | What it does |
|---|---|
| `rest()` | Back to the starting pose |
| `look(name, slider=value)` | Sets the face |
| `turn(bone, axis, degrees)` | Turns a joint around a scene axis. It adds to the current pose |
| `curl('L', .5)` | Closes the fingers: 0 open, 1 fist |
| `reach('L', wrist, fingers, palm)` | Sends a hand to a point, facing the given ways |
| `hold(phone)` | Two-handed grip on a phone object about 8 x 15.5 cm |
| `press('R', phone, x, z)` | Puts a thumb on the screen. Returns how far it fell short, in metres |
| `key(frame)` | Remembers the whole pose and face at that frame |

- **Directions:** metres. She faces -Y, +X is her left, Z is up.
- **Phone:** the object's X is its width, Z is up and +Y comes out of the screen. Call `hold` first, then `press`.
- **A tap:** `press(..., lift=.015)`, `key`, then `press(...)`, `key`. Thumbs reach about 2 cm in from each
  side, on the middle and lower screen. Put buttons there, or check the returned distance.
- **Bones:** hips, spine, chest, neck, head, hair, dupattaF1-3, dupattaB1-2, and with `.L` / `.R`:
  upper_arm, forearm, hand, thigh, shin, foot, and thumb / index / middle / ring / pinky 1-3.
- **Face sliders** (on the `Face` object): brow_raise, brow_inner, brow_outer, brow_squeeze, lid_upper,
  lid_lower, lid_tilt, mouth_smile, mouth_width, mouth_open.
- `poses.py` has six worked examples: `./run.sh poses`, or `PART="phone sit" ./run.sh poses`.

## Render time

One 1080x1920 frame, measured on the M4 Pro with her alone on the backdrop:

| Samples | Medium shot | Close-up |
|---|---|---|
| 64 (saved default) | about 11s | about 18s |
| 128 | about 16s | about 26s |

A 45s Short at 30 fps is 1,350 frames, so about 4 to 7 hours. Holding each picture for two frames
halves that and suits the stop-motion look. Run one render at a time: two at once slow each other down.

## How she was made

| Step | File | What it does |
|---|---|---|
| 1 Shape | `step1.py` | Forearms, hands and ankles from MPFB, slimmed. Head, clothes and shoes sculpted from maths shapes |
| 2 Face | `step2.py` | Ten sliders for brows, lids and mouth |
| 3 Hair | `step3.py` | 45,064 fine strands: side parting, curls over her left shoulder, flyaways |
| 4 Materials | `step4.py` | Skin, scanned cotton dyed in our colours, print, stitches, buttons, dupatta, bangles, bindi |
| 5 Light | `step5.py` | Soft key light, two rim lights, dark backdrop, plus frizz, lint and freckles |
| 6 Skeleton | `step6.py` | 58 bones, weights, hair that follows the head and shoulders, saves `puppet.blend` |

`puppet.py` holds the shared sculpting and camera tools, `use.py` the episode commands, `sheet.py` the
contact sheets, and `get_textures.py` downloads the two cotton scans again if needed.

To change something, edit its step and run that step and every later one.

## What we learned

- **Approve in this order:** shape in plain grey, expressions, hair, materials, light, skeleton. Each one hides
  mistakes in the one before.
- **Handmade look:** matte skin with uneven colour, a pinker nose and ears, tiny fuzz, lint on cloth, visible
  stitches, and one small round highlight in each eye.
- **Light changes skin colour.** Softer, brighter light made her too pale. Compare with the approved skin after
  every light change; she stays warm brown.
- **Black hair needs rim lights,** but too much turns its edge grey.
- **Hair:** only the top follows the head. The lower part stays with the shoulders, so it doesn't swing like a helmet.
- **Clothes below the hips follow the thighs,** or her legs poke through when she sits.
- **Phone grip:** fingers point across the back, not up. With palms up, the thumbs point outward.
- **Test poses that break things:** arm raised, bending, walking, sitting, holding a phone.

## Known limits

- Her right sleeve can poke slightly through the dupatta when that arm comes forward.
- Hair and cloth follow her but don't sway by themselves. Turn the `hair` and `dupatta` bones for that.
- The swept hair covers her left ear. Her right side is better for emotional side shots.
- The eyes are plain beads, so she looks at things by turning her head.
- The foot-pinning controls (`ik_leg.L`, `ik_leg.R`) exist but are untested.

## Making a different character

Copy this folder, so she stays as she is. Then change, in order: head and clothes shapes in `puppet.py`, hair
in `step3.py`, colours in `step4.py`. The skeleton's joint positions near the top of `step6.py` must match the
new body. Use style references for feel only, never copy their characters, and don't commit them.

## Licences

See `LICENCES.md`. Still to confirm before publishing: the MPFB body-shape sliders and joint file don't state a licence.
