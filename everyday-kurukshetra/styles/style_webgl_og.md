# Style: webgl_og

The original look of the series, used in episodes 1-4: stylised 3D clay people in real 3D rooms, drawn with
three.js. Ready for full episodes.

The rules in `../CLAUDE.md` still apply. This file only covers the look and the code that draws it.

## Look

- Stylised 3D clay, not realistic. Soft shadows, warm rooms, real depth.
- Lead: red dress or kurta, dark wavy loose hair. Always start from `LEAD` in `engine/people.js`
  (cloth `#a32b28`, skin `#b57a58`, hair `#1c1110`); don't retype her colours.
- Every scene with a face uses `portrait()`: a warm key light in front, one orange and one blue rim light behind
  dark hair.
- Moves smoothly on every frame, 30 a second.

## Code

```
engine/
  stage.js         renderer, lights (portrait()), helpers; page.html loads it
  people.js        the one character model: face, hair, arms, hands, two-handed phone grip; saree, kurta, watch, plaits,
                   ponytail with flower band, moustache, child(); `swept: 1` or `-1` gives men short hair without a parting
  props.js         phone, message bubble, stove, kitchen, bedroom, garden, dress, paper cup, dressing room, party,
                   dining room, tawa, roti, rolling pin
episodes/NN-name/
  scene.js         one function per shot, plus thumb()
```

- Use the newest `webgl_og` episode as the example. Add a prop or set to `engine/` only when a story needs it.
- **Faces:** `p.face({open, raise, slant, curve, gx, gy, flush, wid, say, laugh})`. Name each expression once at the top of
  `scene.js`, as episode 4 does.
- **Rewind and fade:** a shot `{back: seconds}` plays the film backwards to that moment, and
  `fade = [object, opacity]` makes one object see-through.
- **Memory in a bubble:** a shot's `inset = {s, c, x, y, r, a}` shows a second scene in a circle.
- Voice, checks, stills, thumbnail and render all use the `engine/film.py` commands in `../CLAUDE.md`.
