# Episode 4 rebuilt: calls, paper, and one tune, her ringtone. It nags, piles up, and comes back slow and warm when the time is hers.
from pathlib import Path
from sound import *

TUNE = (4, 5, 6, 5, 7.5, 6)                                                              # ratios to SA


def marimba(ratio, d=.5): x = secs(d); f = SA * ratio; return (np.sin(2 * np.pi * f * x) * np.exp(-x * 9) + .3 * np.sin(2 * np.pi * f * 3.9 * x) * np.exp(-x * 26)) * np.minimum(1, x / .002)


def ringtone(track, at, gain, step=.13, notes=6):
    for i in range(notes): add(track, marimba(TUNE[i % 6]), at + i * step, gain)


def key(low):
    """One laptop key: the click going down, the soft knock of the key, the smaller click coming up."""
    x = secs(.11); up = np.maximum(0, x - .055)
    return band(noise(.11), 1800, 7000) * (np.exp(-x * 260) + .35 * np.exp(-up * 320) * (x > .055)) + .55 * np.sin(2 * np.pi * low * x) * np.exp(-x * 75)


def typing(fx, a, b, gain):
    """Quick typing from a, cut dead at b."""
    keys, i = np.zeros(int((b - a) * R)), 0; at = 0.
    while at < b - a - .03: add(keys, key(190 + 45 * (i * 7 % 4)), at, gain * (1, .75, .9, .65)[i % 4]); at += (.085, .070, .105, .080)[i % 4]; i += 1
    add(fx, keys * np.clip((len(keys) - np.arange(len(keys))) / 200, 0, 1), a)


def pop(fx, at, gain=.2): add(fx, whoosh(.16, 700, 5000), at, gain); add(fx, thump(120, .2, .5), at + .10, gain)      # a card snaps up


def scrub(fx, t, b):
    """A tape pulled backwards: the film's own voices, reversed and too fast. It ends dead on frame 1."""
    said = sf.read(Path(__file__).with_name("vo.wav"))[0]; span = b["again"] - b["back"]; x = secs(span)
    lines = [said[int(t[n].a * R):int(t[n].b * R)][::-1] for n in ("report", "last", "more", "life", "ask")]
    voice = np.concatenate([v / np.sqrt((v ** 2).mean()) for v in lines]); run = np.cumsum(1 + .22 * np.sin(2 * np.pi * 5 * x) + .5 * x)
    voice = np.interp(run / run[-1] * (len(voice) - 1), np.arange(len(voice)), voice)
    hiss = band(noise(span), 900, 7000); hiss *= (.65 + .35 * np.sin(2 * np.pi * 17 * x)) / np.sqrt((hiss ** 2).mean())
    whine = np.sin(2 * np.pi * np.cumsum(620 + 700 * x + 60 * np.sin(2 * np.pi * 9 * x)) / R)
    add(fx, np.tanh((voice + .55 * hiss + .35 * whine) * .7) * np.minimum(1, x / .01), b["back"], .28)


def score(music, fx, t, b, dur):
    add(fx, band(noise(dur), 90, 420) * .012, 0)                                        # the room
    for a, e in ((t["ask"].b, b["doubt"] + .1), (b["stop"] - .1, t["middle"].a + .1)):      # her silences: the same room, a little nearer, so they never sound like a fault
        d = e - a; add(fx, band(noise(d), 160, 1600) * np.minimum(1, np.minimum(secs(d), d - secs(d)) / .2), a, .036)
    typing(fx, 0, .49, .42); typing(fx, b["again"], b["again"] + .42, .42)               # her hands stop when she hears the question, both times
    add(music, pad((.5, .75, 1.06), b["yes"] - b["doubt"]), b["doubt"], .16); add(fx, whoosh(.3, 500, 3500), b["team"] + .48, .20)      # the thought; she turns away
    pop(fx, b["life"]); add(fx, bell(SA * 8, .8, 5), t["life"].a, .06)
    # each call: the ring comes sooner, faster and lower
    ringtone(fx, b["noon"], .30, .09, 4); pop(fx, b["noon"] + .25); ringtone(fx, b["tired"], .34, .075, 7); pop(fx, b["last"], .24)
    a, e = b["noon"], b["update"]; add(music, tension(e - a) * np.linspace(.3, 1, int((e - a) * R)), a, .09); add(music, pad((.5, .75, 1), e - a), a, .12)
    for i, x in enumerate(np.arange(b["noon"] + .7, e - .1, .19)): add(music, marimba(TUNE[i % 6] / 2), x, .09 + .006 * i)
    # the meeting, thin; then one low note through the verse
    add(music, pad((.5, .75), b["fall"] - b["update"] + .3), b["update"], .13); add(fx, thump(55, .7, .1), t["fixed"].b - .1, .26); add(fx, thump(52, .8, .1), b["fall"] + .3, .34)
    for x in (.3, .7, 1.1): add(fx, whoosh(.24, 500, 4500), b["reveal"] + x, .20)
    add(music, pad((.5, 1), b["back"] - b["fall"] + .2), b["fall"], .19); add(fx, bell(SA * 4, 2.6, 1.6), t["own"].a + .15, .08)
    for x in (0, .17, .29): add(fx, whoosh(.5, 250, 2600), t["better"].a + .70 + x, .13)      # the closed calls fall
    scrub(fx, t, b)
    add(music, pad((.5,), b["stop"] - b["again"]), b["again"] + .1, .14)
    # her answer, then her own time: the tune again, slow and warm
    add(music, pad((.5, 1, 1.5), b["done"] - b["answer"] + .4), b["answer"], .15)
    a = b["done"]; add(music, pad((.5, 1, 1.25, 1.5), b["meet2"] - a + .4), a, .18)
    for i, x in enumerate(np.arange(a + .1, b["four"] - .2, .30)): add(music, bell(SA * TUNE[i % 6], 1.4, 2.6), x, .13)
    typing(fx, a, b["four"] - .5, .20); pop(fx, b["four"], .16)
    # the same meeting, and an answer
    add(music, pad((.5, .75, 1), b["end"] - b["meet2"] + .3), b["meet2"], .15); add(fx, whoosh(.4, 500, 4000), b["end"] + .25, .20); add(fx, thump(120, .25, .4), b["end"] + .6, .18)
    add(music, pad((.5, 1, 1.25, 1.5, 2), dur - b["end"] + .5), b["end"] + .2, .20)
    for i, r in enumerate((4, 5, 6, 8)): add(music, bell(SA * r, 2.4, 1.8), t["done"].b + .05 + i * .13, .14)
