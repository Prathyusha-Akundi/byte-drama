# Episode 5: a cafe, a clock, paper, and very little music. The silences are only the room and the tick.
from pathlib import Path
from sound import *


def scrub(fx, t, b):
    """A tape pulled backwards: the film's own voices, reversed and about three times too fast, with hiss and flutter. It ends dead on the last frame."""
    said = sf.read(Path(__file__).with_name("vo.wav"))[0]; span = b["hold"] - b["back"]; x = secs(span)
    lines = [said[int(t[n].a * R):int(t[n].b * R)][::-1] for n in ("five", "rent", "upi", "no", "ask")]
    voice = np.concatenate([v / np.sqrt((v ** 2).mean()) for v in lines]); run = np.cumsum(1 + .22 * np.sin(2 * np.pi * 5 * x) + .5 * x)
    voice = np.interp(run / run[-1] * (len(voice) - 1), np.arange(len(voice)), voice)
    hiss = band(noise(span), 900, 7000); hiss *= (.65 + .35 * np.sin(2 * np.pi * 17 * x)) / np.sqrt((hiss ** 2).mean())
    whine = np.sin(2 * np.pi * np.cumsum(620 + 700 * x + 60 * np.sin(2 * np.pi * 9 * x)) / R)
    out = np.tanh((voice + .55 * hiss + .35 * whine) * .7); add(fx, out * np.minimum(1, x / .01), b["back"], .28)


def score(music, fx, t, b, dur):
    add(fx, band(noise(dur), 90, 420) * .012, 0)                                        # the room
    for s in np.arange(0, dur, 1):                                                       # the clock, clearer in the silences
        quiet = b["quiet"] <= s < b["one"] or b["still"] <= s < b["fine"]
        if not b["verse"] <= s < b["again"]: add(fx, tick(), s, .32 if quiet else .05)
    for at in (1.40, 1.46): add(fx, whoosh(.10 if at < 1.45 else .26, 1200, 6000), at, .12)      # she pulls the envelope in
    for i, name in enumerate(("upi", "actually", "salary")):                             # each excuse: one spoon tap, a little higher
        add(fx, cup(880 * 1.122 ** i), t[name].a - .10, .07)
    add(fx, whoosh(.55, 900, 6500), b["money"] + .22, .22); add(fx, whoosh(.12, 2500, 8000), b["money"] + .20, .16)      # the notes leave
    add(music, pad((.5, .75), 1.6), b["falls"], .16); add(fx, thump(62, .7, .1), b["falls"] + .15, .30)
    add(music, pad((1, 1.5, 2, 3), b["back"] - b["verse"]), b["verse"], .20); add(fx, bell(SA * 4, 2.6, 1.6), t["gita"].a - .1, .07)
    scrub(fx, t, b)
    add(fx, whoosh(.45, 500, 2600), b["breath"], .05); add(fx, whoosh(.75, 350, 1900), b["breath"] + .48, .08)            # she breathes
    add(music, pad((1, 1.25, 1.5, 2), dur - b["end"] + .6), b["end"] + .2, .17); add(fx, cup(1318), t["that"].b + .4, .06)
