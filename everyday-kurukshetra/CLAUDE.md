# Everyday Kurukshetra

Animated YouTube Shorts for **@thecalmkatana**. Each episode takes one real Bhagavad Gita
verse and applies it to one modern situation. It is a modern interpretation, never presented
as Krishna's literal advice on that situation.

Playlist: *Everyday Kurukshetra | Bhagavad Gita in Real Life*

Before any script, shot plan or render for a Short, read shorts_rules.md.

For Shorts, `shorts_rules.md` wins over this file and the style files. The clashes found on 29 December 2026 are settled
below. If you find a new one, stop and show me both rules.

## Styles

Each look has a name and its own file. I will name the style when I ask for an episode.

| Name | File | What it is | Ready for episodes |
|---|---|---|---|
| `webgl_og` | `styles/style_webgl_og.md` | The original 3D clay look, episodes 1-3 and Garam Garam | Yes |
| `indian_anime` | `styles/style_anime.md` | Drawn 2D anime with Indian faces | Yes, from episode 4; see its "Not built yet" list |
| `origami` | `styles/style_origami.md` | Folded paper in Blender, moved like stop motion | No, test only; lighter pastel colours still to explore |
| `papercut` | `styles/style_papercut.md` | The origami look, built from reusable Blender assets | Yes, from episode 4 |

- **Before writing a script or any scene code, read the file of the named style, and only that one.** Don't mix styles
  in one episode.
- If I don't name one, use `webgl_og` and say so. If the name isn't in the table, show me the names and ask.
- When changing an existing episode, keep the style it was made in.
- Write the style's name at the top of the timed script (rule 17) and in the episode log.
- This file holds what is true in every style: story, verse, text, sound, publishing. Looks, character drawing and
  rendering code belong in the style file. If the two disagree, stop and show me both rules.
- **New style:** add `styles/style_<name>.md` with the same sections, and a row here.

## ASSETS
Library: assets/<style>/   Index: assets/<style>/INDEX.md

Before every episode:
1. List every asset the script needs.
2. Check INDEX.md. Mark each REUSE, VARIANT or NEW.
3. Show me the list. Build only after I approve.
4. Prefer a VARIANT over a NEW asset.

Rules:
- Link assets into episodes. Don't copy and edit them there.
- Never change an asset an old episode uses. Save as _v2.
- Build only what the script needs.
- After building, add it to INDEX.md with a preview image, the
  episode it's used in, and its licence if downloaded.
- Read the style file for the current style before building.

## Standing rule for every video

Realism: every situation, line of dialogue and prop must be something an average person meets in day-to-day life. No labels, props or lines that exist only to explain the story to the viewer. If viewers need the information, give it through natural dialogue or action. Only things clearly shown as a character's imagination are exempt.

## Standing rules for every Short

Check each new script and render against these. Refer to them by number.

Why (episode 1, first day, 1.3K views, 67s long):
- 59.6% stayed to watch, 40.4% swiped away
- About 16s watched per view, so most people likely never reached the verse at ~33s
- 90% of views came from the Shorts feed

This is one video, so treat the targets as starting points.

### Targets
- Stayed to watch: 70%+
- Average percentage viewed: 70%+

### Story
1. Length 40-50s, never over 58s. Guideline: up to about 95 spoken words, verse included. Use the room
   for lines that hit, not for more explaining.
2. One situation, one verse, one turn: a physical action or one short sentence. Save other lessons for another episode.
3. Every story needs these parts, but don't tell them in the same shape each time. Say in the plan what differs from the
   last two episodes.
   - the conflict, already happening in frame 1
   - it gets worse, and we see what it costs
   - the verse
   - the turn
   - the end: a look, an action or a repeated line whose meaning has changed. Don't state the moral.
4. The verse comes after the cost lands and stays 5s or less. Highlight one key phrase.
5. Act it out. The story should be clear on mute with captions hidden. Only the verse's own
   words are exempt.
6. Don't replay a setup shot. On return, cut straight to what changes.

### First 2 seconds
7. Frame 1 shows a large, well-lit face with strong emotion, plus the hook caption.
   No fade-in, empty screen or object-only shot. The caption is fully visible on frame 1.
8. The hook names a feeling or situation the viewer knows. Someone is already asking her for something or doing something
   to her, and the voice starts within 0.3s.

### Picture
9. Faces must read on a phone at low brightness. Use a key light plus a rim light behind
   dark hair. Dark mood is fine, dark faces are not.
10. Mostly close or medium shots. Use a tiny full-body figure only briefly.
11. Visible change every 2-3s: angle, expression or action.
12. Same character model in every shot: hands with fingers, same proportions, hair and
    skin tone. No stump arms or spiky hair.

### Text
13. Captions are 1-5 words at a time, on 2 lines at most. The verse is one Sanskrit word, its meaning and a small verse
    number, never the full verse. While it is up, only its English meaning may show with it.
14. Captions never overlap other text, chat bubbles, buttons or counters.
15. All text, end credit included, stays inside **x 48-888, y 288-1248** at 1080x1920. This is
    Google's vertical safe area (services.google.com/fh/files/misc/universalsafezones-youtube.pdf).
    It is written for ads, so it is on the safe side.
16. One on-screen device per episode at most (e.g. a counter).

### Before the final render
17. Show me the plan first (first line, timed shot table, most important second) and wait for approval.
18. Then follow `shorts_rules.md` section 7: frame 1 at phone size, a rough cut, and the filled-in check table with stills at
    0, 0.5, 1 and 2s, then every 2s. Wait for approval of frame 1 and of the rough cut. Fix every failure before the final
    render, unless I waive that one explicitly.
19. Vary setting, hook and visual idea each episode so the series doesn't look templated.

### After publishing
20. Log the results in `results.md`, always 7 days after publishing. `shorts_rules.md` section 9 says when to change the
    opening or the style.

## What worked in episode 2 (approved by me; reuse the craft, not the same scene)

- **Get inside her head early,** but not before someone asks her or does something to her (rule 8). Her thought is what the
  viewer would think too: "This is the perfect reply." Then the short-lived win: "I win!"
- **Two voices, two jobs.** She thinks and speaks. The narrator arrives only once we have seen the cost, and
  his first line answers hers: "I win!" becomes "You lost the whole day."
- **Show what was lost, never what was gained**: an object, a moment or a person. A number people feel can add to it:
  "Eighty-six thousand seconds... gone."
- **Complete, emotional sentences** when she replays it: "Why didn't I say that?", not fragments.
- **Time must be visible.** When hours pass, the light, window and room change smoothly with them.
- **Put her where people really do it.** Replaying an argument happens in bed, not in the kitchen.
- **Only people the viewer needs.** Cutting to an unexplained second person confused the story.
- **One object carries the feeling** (the milk rises as the anger does), and the ending makes the
  viewer smile by turning a serious line into an ordinary one.
- **Allowed when the story needs it:** one second of the opening shot again so viewers recognise the moment. Mention it
  with the stills.
- **No cliche "Indian" background music** (sitar, tanpura, flute). The music should come from the story.

## Tone and message

- Speak to the viewer as "you". Short, plain, spoken English.
- Never name therapy techniques or make science claims ("dopamine" and similar).
- Ignoring is not tolerating. Show the action clearly. Pick one per episode: step
  back, limit, mute, block, walk away, put the phone down.
- No contempt. The person who hurts you is not "menial" or "worthless"; you just stop giving
  them your time.
- No cliche taunts. Insults and messages stay unreadable: blurred shapes or made-up syllables,
  muffled murmur for speech. Never use a line someone really said to anyone.
- Don't label who the other person is (relative, boss, friend) unless the script needs it.

## The verse

- I choose the verse; if I haven't given you one, ask. Before scripting, still check its Sanskrit and meaning against at least
  two published sources, and tell me which. Never quote a verse from memory.
- Translate plainly. The spoken meaning uses only what the verse says; anything the published
  translations don't say is interpretation and belongs outside the verse lines. Tell me which
  is which.
- End credit on screen: "A modern reflection, inspired by Bhagavad Gita X.Y".

## Characters and look

- The style file says how people are drawn. These hold in every style:
- Two young women, both with loose hair, no buns.
- Lead: red clothes, dark wavy hair. The other person: teal. Everyone else: muted colours.
- Emotions show in the face: shock, hurt, anger, calm.
- Phone: screen faces her, palms at the sides, fingers wrapped behind, thumbs on the screen.
  In close-ups the thumb presses each button as it is named.
- Captions: Anton with a dark outline, cream with one yellow highlight; a line that is all highlight is drawn larger (episodes
  1-4: Cormorant Garamond bold, orange highlight). Sanskrit: Tiro
  Devanagari. Thumbnails and counters: Anton.

## Sound

- One silence of 1-2s, at the most important moment, such as when she stops or decides. The music drops out, and she keeps
  a small movement, such as a blink or a breath. Plan it in the timed script.
- No pause inside or just before the closing line. Let the music carry through it.
- Voices come from ElevenLabs (model `eleven_v4`): narrator **Prashant Nair** (`XWBnHn9U9jH8OYZ1nfdO`),
  the lead **Manisha** (`mMcCLwaDQUSVP7qt0uCP`). Episode 3 also uses **Alisha** (`OHY6EjdeHKeQymoihwfz`)
  for the guest and **Sarvy** (`pjYNJJLEKsDtxxDvshjZ`) for the friend. Episode 4 uses Sarvy
  for the colleague and **Puneet** (`J6PG1todfcXriRLxBRCR`) for the manager. Garam Garam uses **Dimple M**
  (`qKLkoitFoOXibMYCpPvL`) for the aunty and Puneet for the husband. Record once per approved script, one take per voice
  with a pause between lines, and save as `narrator.mp3` and `her.mp3` in the episode folder (`her2.mp3` and so on for retakes).
  Recordings cost credits and rendering reuses them, so record again only when the words change or
  a line can't be heard. Ask for spoken lines, never a mutter or whisper: the music buries them.
- The lead's own thoughts and words are always in her voice. The narrator speaks to the viewer: the
  verse and the turn, and the cost only after we have seen it.
- Her thoughts get a soft echo and her spoken lines get none, so viewers can tell them apart: name the thoughts and
  their echo strength in `THOUGHTS`. Firm lines need about half, or they sound like two voices.
- When she speaks to someone, she calls them first ("Dear!") and we see them react.
- Music and effects are synthesised in `engine/sound.py`. No downloaded music. Human sounds such as laughter are the
  exception: synthesised laughter sounds bad, so make it with ElevenLabs sound effects (`eleven_text_to_sound_v3`).
- You can't hear the result, so say so and list the timestamps I should listen to.

## Project layout and commands

```
engine/            shared by every episode from 2 on; change it here, never copy it
  film.py          all commands: voice, checks, text, stills, render, thumbnail
  sound.py         instruments, voice ducking, silences, final mix
  stage.js, people.js, props.js, page.html    draw the webgl_og style; see its file
  anime.js, anime.html     draw the indian_anime style; see its file
  papercut/        draws the papercut style in Blender; see its file
styles/            one file per look
shorts_rules.md    what keeps people watching; read it before any Short
results.md         how each episode did after publishing
assets/<style>/    reusable assets for that look, listed in its INDEX.md
episodes/NN-name/  only the story
  script.py        verse, thumbnail words, lines, voice clips, pauses, captions, beats, silences
  *.mp3            the recorded voices
  scene.js         one function per shot, plus thumb() (papercut: scene.py). New Shorts: one file per scene; see "Not built yet"
  sound.py         score(): music and effects cues
```

```bash
./setup.sh                                         # once
source .venv/bin/activate
E=episodes/02-dont-hit-send
python engine/film.py voice $E                     # after any script change
python engine/film.py stills $E                    # rule 18 times; or list seconds: stills $E 0 4.5
python engine/film.py thumb $E                     # thumbnail.jpg, 2160x3840
python engine/film.py previs $E                    # rough cut, papercut only: small, with sound; approve it before render
python engine/film.py render $E                    # full render -> final.mp4
python engine/film.py long $E                      # after render, papercut only: shots without words, and voice, music and effects, in long/
```

- 1080x1920, 30 fps (papercut 24), H.264, about -14 LUFS.
- **New episode:** read the named style's file first. Make a folder with `script.py`, `scene.js` and `sound.py`; use the
  newest episode in that style as the example. Add a prop, set or instrument to `engine/` only when a story needs it.
- **Line names:** every line in `script.py` has a name. Use `t["name"].a` / `.b` in Python and
  `L.name.a` / `.b` in JavaScript for its start and end. Put moments that both picture and sound
  need in `beats()`. A wrong or repeated name stops with an error.
- **Voice clips:** each line names its recording and the seconds to cut out of it. A line with no
  clip is an acted moment without speech; it lasts as long as its pause.
- **Checked by code:** spoken lines too quiet to hear, 15 (safe area), 14 for text over text, and these from
  `shorts_rules.md`: length, first line and when the voice starts, one-word verse and its 5s, caption size. Check the rest on the stills, including text over bubbles,
  hands and phone buttons, which the code cannot see.
- **Finished episodes** (`FINISHED` in `film.py`) were made under older rules, so the new checks skip them. If we rework one, take
  it off that list.
- **Not built yet** (`shorts_rules.md` sections 7 and 8): outside papercut, a rough cut, and the scenes, captions and sound kept apart for the long
  film. In papercut, `long` makes them after the render.
- **Waived rules:** when I waive a rule the code checks, list the start of its message in `WAIVED` in
  that episode's `script.py`. It applies to that episode only.
- **One-word verse:** put a single word in `SANSKRIT` to show it large, with a small verse number under it. The
  full verse goes in the episode's `youtube.md`. `ROMAN` puts the same word in English letters under it,
  and `GLOSS` its meaning.
- **Even voices:** `EVEN` (0 to 1) in `script.py` brings quiet and loud lines together.
- `render` always starts from scratch, so it never reuses old pictures or timings.
- Always look at a Sanskrit still.
- Ask before deleting files or replacing a finished film.
- Test a new rendering style or engine in a new folder beside `everyday-kurukshetra/` instead of changing this one. Its style file
  says where its code is.
- Episode 1 is frozen in its original form: self-contained, rendered with `build.sh`.

## Publishing

- Title: give me 3 options that name the situation in plain words people would say or search for.
- Thumbnail: one big emotional face and 2-4 huge words that add to the title, not repeat it.
  Must read at 100px wide.
  The channel page shows only the middle 2:3 and cuts 300 px off the top and bottom of 2160x3840: keep every
  word between 340 and 3500 (`thumb` checks this) and look at the cropped version before showing me.
- Description: tease, don't reveal the turn or the last line. Name the verse at the end, with
  3 hashtags. Say so if a keyword's search volume hasn't been checked.

## Episode log

How each one did after publishing is in `results.md`.

| # | Episode | Style | Verse | Length | Verse at | Notes |
|---|---|---|---|---|---|---|
| 1 | The Insult Only You Heard | webgl_og | 12.15 | 67s | ~33s | |
| 2 | You Won the Argument. You Lost the Day. | webgl_og | 5.23 | 43s | 15s | Kitchen and bed version with ElevenLabs voices; earlier versions were never published |
| 3 | You Don't Mind, No? | webgl_og | 17.21 | 54s | 21s | Longer inner thoughts, one-word verse, rewind. Length and verse time waived as a test. First 12 hours: about 12K views, almost 400 likes, good retention |
| 4 | Just 2 Minutes | papercut | 3.35 | 60s | 28s | Length, verse time and rule 7 waived: she works, the phone rings, and the hook caption comes at 1.3s. Calls stand up like a pop-up book over her report and fold away during the verse; ringtone becomes the music. In `episodes/04-just-2-minutes-papercut`; the first version in indian_anime (59s) is kept as a backup in `episodes/04-just-2-minutes` |
| 5 | Two Seconds | papercut | 17.16 | 43s | 22s | She says no, can't bear the silence, and explains until she gives in. The film rewinds and she stays quiet. Blue light means her thoughts, plus a light tint under the verse. Rewind is the series signature: earlier shots run backwards, faded, with ⏪ and a tape scrub. Lead in baby pink. In `episodes/05-two-seconds` |
| 6 | Again | papercut | 6.35 | 56s | 23s | She practised twenty times, only alone, and freezes in front of the hall; then she practises in front of her family. Giant eyes are her imagination, and they leave as she breathes. Rewind again. Lead in red. In `episodes/06-everyone-is-watching` |
| no number yet | The Hand | papercut | none | 48s | none | Everyone judges her; each remark folds into a plane, and she stops it with one move. Only a friend's "You've changed" hits. Fight moves from Mixamo, bold cameras, black-and-white hit flashes, masala score. No verse and no narrator. Ends on "Anything else?" and a wink. In `episodes/the-hand`, drawn by `style-test/papercut-motion/film.py`; approved 1 January 2027 |
| later | Garam Garam | webgl_og | 3.21 | 55s | 13s | Finished but on hold after feedback, in `episodes/garam-garam`; gets its number when we return to it. Length waived. Same pose passed from mother to daughter; one-word verse with its meaning; echo on thoughts |

## Episode ideas

Verse matches are unverified. Check each one first.

| Verse | Situation |
|---|---|
| 2.62-63 | Replaying one thought until it ruins you |
| 2.47 | Working hard, then obsessing over the appraisal |
| 3.35 | Comparing your life with someone's Instagram |
| 17.15 | "I'm just being honest" as an excuse to hurt |
| 6.5 | The way you talk to yourself |
