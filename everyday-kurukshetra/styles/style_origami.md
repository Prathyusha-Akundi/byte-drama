# Style: origami

A small folded-paper world, built in 3D in Blender and moved like stop motion. So far it is one approved set of four
stills and one 5-second test shot. **It is a test, not ready for an episode.** Read "Lighter pastel version" and
"Not built yet" first.

The rules in `../CLAUDE.md` still apply. This file only covers the look and how it is made.

## Look

- **Flat folded planes only.** Every surface is a flat facet with a hard fold between facets. No smooth or rounded forms.
- **Real paper:** visible fibres, slight thickness, folds rubbed paler as if handled, a barely uneven surface.
- **Large soft window light** from the left, real shadows, dim cool fill, shallow focus on her near eye.
- **Background:** pleated paper wall, one frame, one folded plant, all well out of focus. Few props.
- **Movement:** 12 poses a second, each held for two frames of a 24 fps video. No motion blur.
- Our own design. References are for mood only; don't copy one.

## The lead

- Adult proportions, sitting three-quarters to the camera with her head turned back towards us.
- Warm brown paper skin, long loose black hair in folded strips, blue collared top, jeans with orange stitches, blue ear studs,
  no bindi.
- **Face:** a mask of flat planes. The eye planes and the middle of the mouth area are truly flat, so cut pieces lie on them.
- **Eyes, brows, lids and lips are separate cut-paper pieces**, laid on the face with a tiny gap so they cast a shadow.

## What I learned

**Face**
- The mouth area must fold back into the cheeks. When its sides stand out, it looks like a muzzle or a beard.
- Lips must bend over the fold with the face. A flat mouth floats off the cheeks.
- Keep the nose short and narrow. A wide front facet turns into a pale block.
- No hair strand may end near an eye or brow; it looks like a spike.

**Paper**
- Fibres need a different strength for each colour. On dark or strong colours they look like scribbles or scratches: about
  .13 on hair, .15 on the blue top, .22 on jeans, .26 on skin.
- Turn the fibre direction on every facet. That is most of what makes a fold look real.
- Tie the fibres to the sheet, not to the room, so they don't swim when she moves.
- Pale worn folds do more for the paper look than bumps do.
- Skin turns orange easily under warm light. Use a duller brown than looks right as a swatch.

**Acting**
- Sadness needs all of it together: inner brows up, lids drooping at the outer corners, eyes down, mouth corners down,
  head bowed. It must be clear at thumbnail size.
- A forced smile is wide eyes, raised inner brows and a closed mouth. Ours still looks a little too pleasant.
- **Swap or part-swap the mouth pieces** in small steps. Speaking is a dark opening with one plain white shape for the upper teeth.
- Match mouth shapes to the loudness of the recording, one per pose.
- When a phone rings, the eyes go first, then the head, then the hand.

**The fold (the idea of this style)**
- Order: the crease appears as a pale line, a short wait, the shoulder folds along it, goes slightly too far, settles.
- The fold runs from neck to armpit and the arm goes with it. The waist closes a little, so she ends up really smaller.
- The crease must be a rubbed line in the sheet. Raised, it looks like a stick lying on her.

**Moving by hand**
- Fold her afresh for every pose from a list of numbers. In-between poses come free and nothing drifts.
- Lock the hand to whatever it holds for the whole move. Moving them separately pushes fingers through it.
- Add a very small random unevenness to head and body on each pose, about 0.2 degrees.

## Lighter pastel version (to explore later)

The test looks **rather dark**. Next time, try lighter pastel shades. These are starting ideas, not approved colours:

| Part | Now | Try |
|---|---|---|
| Wall | `#d9c7a8` | cream `#f6ecdc` or pale peach `#f8dfd0` |
| Top | `#1f4f9e` | powder blue `#a9c8e8` or a clearer `#7fa9da` |
| Jeans | `#4e6680` | pale denim `#a3b8cf` |
| Desk and stool | `#a8784c`, `#8a5f41` | light birch `#e3c9a6` |
| Pot, frame, leaves | `#b4583a`, `#e8b84a`, `#5c7a4e` | dusty pink `#eab5a8`, butter `#f5dc98`, sage `#b4ccaa` |

- Light: raise the fill (now .13) to about .3 and the exposure slightly, and use the lower-contrast colour setting. Keep the
  window as the main light: with no shadows, the folds disappear.
- **Don't lighten her skin.** It stays warm brown; brighten it with light, not paint. Hair stays black and becomes the strongest shape.
- On pale paper the worn folds barely show. Use a slightly darker fold line there instead of a paler one.
- The sad moment must still feel heavy. Consider cooler, dimmer light as the smile drops.
- Show me two or three colour versions of one still before changing anything else.

## How to work

1. **Stills:** the key expressions, one picture each. Wait for my approval.
2. **Previs:** the whole shot, small and rough, with sound. I review the motion here.
3. **Full render** only after I approve the motion.

Draft at 0.5 size while building, and check face close-ups as well as the whole frame: mouth and grip mistakes don't show small.

## Code

It lives in `../../style-test/origami/`. It needs Blender 5.3 and an Apple GPU, and runs without opening Blender's window.

```
paper.py      fibre picture, paper material, and the folding tools: sheet, hull, tube, strip, cutout
scene.py      colours, room, light, camera, her body, face, hair and hands, and the four poses
animate.py    the shot: what happens at which pose
stills.py     the four stills
sound.py      keys, ring, voice, paper folding, timed from animate.py
of_course.wav her line, cut from episode 4
```

```bash
./build.sh previs    # rough video for checking motion, about a minute
./build.sh           # four stills, all 60 poses, sound and the finished video
./build.sh mux       # join picture and sound again
```

Measured on the M4 Pro at 1080x1920: about 13 seconds a pose (10 to 21), 25 for the first, 13 minutes for the 5-second shot.
A 40-second episode would be about 480 poses, so roughly 1 hour 45 minutes for one full render at this quality.

## Not built yet

- **Connection to the episode tools:** captions, voices, verse, thumbnail and final render.
- **Other people**, and two people in one shot. **Other places** and camera angles.
- Standing, walking, and other strong emotions. Traditional clothes.
- A clear paper crease at phone size; it can look like a hunch.
