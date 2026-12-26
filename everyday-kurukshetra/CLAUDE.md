# Everyday Kurukshetra

Animated YouTube Shorts for **@thecalmkatana**. Each episode takes one real Bhagavad Gita
verse and applies it to one modern situation. It is a modern interpretation, never presented
as Krishna's literal advice on that situation.

Playlist: *Everyday Kurukshetra | Bhagavad Gita in Real Life*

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
1. Length 30-40s. Hard limit 45s.
2. One situation, one verse, one action. Save other lessons for another episode.
3. Structure:
   - 0-2s: the conflict, already happening
   - 2-12s: it gets worse
   - 12-20s: the verse and its plain meaning
   - 20-35s: the same moment, handled differently
   - end: one short closing line
4. Verse starts by 15s. Highlight one key phrase.
5. Act it out. The story should be clear on mute with captions hidden.
6. Don't replay a setup shot. On return, cut straight to what changes.

### First 2 seconds
7. Frame 1 shows a large, well-lit face with strong emotion, plus the hook caption.
   No fade-in, empty screen or object-only shot.
8. The hook names a feeling or situation the viewer knows.

### Picture
9. Faces must read on a phone at low brightness. Use a key light plus a rim light behind
   dark hair. Dark mood is fine, dark faces are not.
10. Mostly close or medium shots. Use a tiny full-body figure only briefly.
11. Visible change every 2-3s: angle, expression or action.
12. Same character model in every shot: hands with fingers, same proportions, hair and
    skin tone. No stump arms or spiky hair.

### Text
13. Max 2 lines and about 7 words per caption.
14. Captions never overlap other text, chat bubbles, buttons or counters.
15. Keep important text out of the top 10%, bottom 25% and right 15%, where the Shorts
    interface can cover it. At 1080x1920 that means **x below 918, y between 192 and 1440**.
16. One on-screen device per episode at most (e.g. a counter).

### Before the final render
17. Show me the timed script first and wait for approval.
18. Then show stills at 0s, 1s, 2s and every 3s, and list any rule that fails.
19. Vary setting, hook and visual idea each episode so the series doesn't look templated.

### After publishing
20. Log length, verse time, stayed-to-watch % and average % viewed (table below). Change
    these rules only when 3+ videos agree.

## Tone and message

- Speak to the viewer as "you". Short, plain, spoken English.
- Never name therapy techniques or make science claims ("dopamine" and similar).
- Ignoring is not tolerating. Show the action clearly: step back, limit, mute, block, walk away.
- No contempt. The person who hurts you is not "menial" or "worthless"; you just stop giving
  them your time.
- No cliche taunts. Insults and messages stay unreadable: blurred shapes or made-up syllables,
  muffled murmur for speech. Never use a line someone really said to anyone.
- Don't label who the other person is (relative, boss, friend) unless the script needs it.

## The verse

- Before scripting, check the Sanskrit and meaning against at least two published sources, and
  tell me which. Never quote a verse from memory.
- Translate plainly. Say separately what is the verse and what is our interpretation.
- End credit on screen: "A modern reflection, inspired by Bhagavad Gita X.Y".

## Characters and look

- Stylised 3D clay look, not realistic. Two young women, both with loose hair, no buns.
- Lead: red dress, dark wavy hair. The other person: teal. Everyone else: muted colours.
- Emotions show in the face: shock, hurt, anger, calm.
- Phone: screen faces her, palms at the sides, fingers wrapped behind, thumbs on the screen.
  In close-ups the thumb presses each button as it is named.
- Captions: Cormorant Garamond bold, cream with one orange highlight. Sanskrit: Tiro
  Devanagari. Thumbnails and counters: Anton.

## Sound

- Cut all sound at the moments that matter, such as when she stops or decides. Plan each
  silence in the timed script.
- No pause inside or just before the closing line. Let the music carry through it.
- Everything is synthesised in `snd.py`. No downloaded music.
- You can't hear the result, so say so and list the timestamps I should listen to.

## Project layout and commands

```
assets/fonts, assets/voice      shared; voice models are downloaded by setup.sh
episodes/NN-name/
  voice.py    script lines, pauses, voice -> vo.wav, t.json (timings drive everything)
  scene.js    Three.js scenes, one shot function per scene
  film.py     captions, overlays, stills and chunk rendering (Playwright + ffmpeg)
  snd.py      music, effects and silences -> mix.wav
  thumb.py    thumbnail.jpg, 2160x3840 (uses thumb.html and thumb.js)
```

```bash
./setup.sh                                  # once
source .venv/bin/activate
cd episodes/NN-name
python3 voice.py                            # after any script change
SW=430 python3 film.py sheet stills.jpg 0 1 2 5 8 11   # stills at these seconds
python3 thumb.py
cd ../.. && ./build.sh episodes/NN-name     # full render -> final.mp4
```

- 1080x1920, 30 fps, H.264, about -14 LUFS.
- The film renders in 2-second chunks (`c000.mp4`...). After a change, re-render only the
  affected chunks. If timings change, re-render everything after that point.
- Start a new episode by copying the newest episode folder, then replace the story.
- Sanskrit letters join wrongly if Pillow lacks raqm (setup.sh prints True or False). Always look at a Sanskrit still.
- In scripts, `A(i)` and `B(i)` are the start and end of line `i` in `t.json`. Adding or removing
  a line shifts every later index in `scene.js`, `film.py` and `snd.py`.
- Ask before deleting files or replacing a finished film.

## Fix these before episode 3

The current code predates the rules:
- **Rule 15:** `film.py` centres captions on the full width and places them at y 1385-1600.
  Move them into the safe area (about 850px wide, centred near x 489, ending by y 1440).
  The counter and verse heading also start too high.
- **Rule 12:** only shots using `rig()` or `grip()` have fingers. `person()` still ends in ball
  hands. Give the base model real hands and smoother shoulders and arms.
- **Rule 12:** the hair in episode 2's bed scene is separate, spiky geometry. Replace it.

## Publishing

- Title: hook + common search phrase, e.g. "You Won the Argument. You Lost the Day. | How to
  Control Anger".
- Thumbnail: one big emotional face and 2-4 huge words that add to the title, not repeat it.
  Must read at 100px wide.
- Description: tease, don't reveal the turn or the last line. Name the verse at the end, with
  3 hashtags. Say so if a keyword's search volume hasn't been checked.

## Episode log

| # | Episode | Verse | Length | Verse at | Stayed | Avg viewed | Notes |
|---|---|---|---|---|---|---|---|
| 1 | The Insult Only You Heard | 12.15 | 67s | ~33s | 59.6% | ~24% (16s of 67s) | First-day numbers, 1.3K views |
| 2 | You Won the Argument. You Lost the Day. | 5.23 | 74s | ~32s | | | Made before the rules; fails 1, 3, 4, 6, 7, 10, 12, 14, 15 |

## Episode ideas

Verse matches are unverified. Check each one first.

| Verse | Situation |
|---|---|
| 2.62-63 | Replaying one thought until it ruins you |
| 2.47 | Working hard, then obsessing over the appraisal |
| 3.35 | Comparing your life with someone's Instagram |
| 17.15 | "I'm just being honest" as an excuse to hurt |
| 6.5 | The way you talk to yourself |
