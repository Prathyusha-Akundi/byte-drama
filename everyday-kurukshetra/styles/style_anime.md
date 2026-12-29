# Style: indian_anime

A drawn 2D look: soft painted anime faces with Indian features, in front of a glowing dusk. Approved by me on one
3-second test shot (her desk at dusk, a polite smile falling). First episode: 4, Just 2 Minutes.
Read "Not built yet" before planning a new one.

The rules in `../CLAUDE.md` still apply. This file only covers the look and the code that draws it.

## Look

- Drawn, not 3D. Thin dark-brown outlines (`#5a2a22`, never black), soft blurred shading on skin, hair and cloth.
- Background: deep violet to pink to orange dusk, painted soft, with small lit city windows. It glows; she stays clear.
- Light: warm orange edge from the window behind her, cool light from a screen on the side of her face nearest it.
- A very faint video-tape texture over the whole picture. It must never be noticeable on her face.
- Drawings change 10 times a second. The camera and phone light move smoothly at 30.

## The lead

Drawn by `head.js`; never redraw her from scratch or change these without asking me.

- **Face:** about three-quarters as wide as it is tall. Soft cheeks tapering to a defined jaw and a small, slightly
  pointed chin. Low hairline, small forehead. Never a long face, a broad forehead or a round jaw.
- **Skin:** warm and light, `#eeb98c`, with a soft blush. **Hair:** black, `#17131a`, centre parting, long loose waves
  with soft shine and a few stray strands.
- **Features:** large calm brown eyes, soft dark brows, small nose, small soft lips. Short, round ear lobes.
- **Traditional:** red kurta with maroon and gold trim, cream dupatta, small red bindi, gold jhumkas.
- **Modern:** red t-shirt, blue jeans, no bindi, red and gold studs that match the t-shirt.
- **Modern blue** (approved for episode 4): closed light blue textured top with black crochet edges, high-waist light jeans,
  pearl studs, no bindi, tan-strap watch on her left wrist. An exception to the red-clothes rule; whoever is with her must
  not wear teal or blue. Picture: `out/her_blue.jpg`, code: `cardigan()`.

## Acting

- Small and tired beats big. She should look like someone holding it in.
- **Polite smile:** mouth closed, one thin curved line, no teeth, no creases beside the nose, no chin line. The far side is
  shorter and the near corner lifts more. Eyes don't smile: lids slightly lowered, brows worried. The approved one is
  "Gentle", `POLITE[2]`.
- **A smile falling:** hold it still for 0.5s; eyes drop into a slow blink; near corner falls, far corner 0.2s later;
  shoulders sink on one small breath out; hold the sad face. About 1.5s, using the drawn mouths in `FALL`.
- Draw the in-between mouths. Never fade or stretch one mouth into another.
- **Speaking:** a small open mouth with one plain white shape for the upper teeth, no lines between them.
- Check half-closed eyes on stills: they turn sly easily.
- Don't use the wide toothy smile (`grin` in `head.js`). I rejected it.

## Code

It lives in `../../style-test/`, outside this folder.

```
character/head.js          her face, hair, expressions; colours in C, smiles in POLITE and FALL
character/clothes.js       kurta() with dupatta, tee() with jeans
character/main.js          the two outfit portraits
cel-anime-80s/main.js      the desk shot: room, table, laptop, cup, phone, and her acting drawing by drawing
cel-anime-80s/her.js       an older head. Only its jhumka() is still used
cel-anime-80s/engine/      drawing helpers (cel.js) and the glow and tape finish (post.js), from Lemo-Opuscar, MIT
out/                       approved pictures: her_traditional.jpg, her_modern.jpg, cel-anime-80s.mp4
```

It is rendered with the Lemo-Opuscar library in `~/lemo-opuscar`. From `style-test/`:

```bash
ONLY=cel-anime-80s ./build.sh      # desk clip, stills, comparison and both portraits, into out/
```

Keep the library's credit from `style-test/CREDITS` in anything published in this style.

## Making an episode

Use `../episodes/04-just-2-minutes` as the example. `STYLE = "indian_anime"` in `script.py` makes `engine/film.py` use `engine/anime.html`
and `engine/anime.js`, which draw with the code in `../../style-test/`. All the usual commands work.

- `scene.js` exports `shots` (one function per shot: `(back, front, t)`) and `thumb`. Each returns its camera: `{at, zoom, post}`.
- `character/screen.js`: `figure()` places anyone, `callWindow()`, `report()`, `phoneTop()`, `cupTop()`, `deskTop()`.
- `character/hands.js`: `reach()` over a phone, `holdCup()` to the mouth. `character/desk.js`: laptop, cup, phone, wood in three lights.
- `cel-anime-80s/main.js` `room(light)`: the same window in the morning, afternoon and dusk.
- **People:** the lead, the colleague (round face, narrow eyes, mustard shirt) and the manager (`manager.js`, facing front, olive shirt).
- After changing any drawing code, check that the approved pictures in `out/` still come out the same.

## Not built yet

- **Other head angles** for the lead and the colleague: they only exist three-quarter on. The manager only faces front.
- **Strong emotions** such as anger, shock and tears. **Full bodies**, walking, and two people in one room.
- **Hands on a phone** (rule for the phone grip) and visible typing.
- **Other places.** Only the desk by the window and the call background exist.
