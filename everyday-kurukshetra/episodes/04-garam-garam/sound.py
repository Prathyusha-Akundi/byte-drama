# Episode 4 sound cues. t = line times, b = beats. The music is made in the kitchen: hands on dough and steel bowls.
# One pair of hands while she is alone; a second pair joins when he does.
from pathlib import Path
from film import recording
from sound import *

HERE = Path(__file__).parent


def pat(freq): return thump(freq, .16, .7)  # a palm on dough


def steel(ratio): return cup(SA * ratio) * np.exp(-secs(.9) * 2)


def sizzle(d): return band(noise(d), 2500, 9000) * (.6 + .4 * np.interp(secs(d), np.arange(0, d + .1, .05), rng.uniform(0, 1, len(np.arange(0, d + .1, .05))))) * swell(secs(d), d, .3)


table, couple = (recording(HERE / f"{name}.mp3") for name in ("table", "couple"))  # real laughter


def laughter(d, start=.4):  # the family at the table, repeated smoothly when a scene is longer than the recording
    out, x, lap = np.zeros(int(d * R)), 0, .5
    while x < d:
        part = table[int(start * R):int(6.9 * R)]; w = secs(len(part) / R)[:len(part)]
        add(out, part * np.clip(np.minimum((w + .02) / (lap if x else .06), (len(part) / R - w) / lap), 0, 1), x); x += len(part) / R - lap; start = .4
    return out * np.clip((d - secs(d)[:len(out)]) / min(.6, d / 3), 0, 1)


def room(fx, a, b, gain, start=.4): add(fx, laughter(b - a, start), a, 2 * gain)


def hands(music, a, b, gain, two=False):  # her pattern leaves gaps; his fills them
    for i, x in enumerate(np.arange(a, b, .25)):
        if i % 8 in (0, 3, 6): add(music, pat(98), x, gain)
        if two and i % 8 in (1, 2, 4, 7): add(music, pat(147), x, gain * .75)
        if i % 4 == 2: add(music, steel((4, 5, 6, 5)[i // 4 % 4]), x, gain * .28)
        if two: add(music, steel((8, 6, 10, 9, 8, 12, 10, 6)[i % 8]), x, gain * .16)


def score(music, fx, t, b, dur):
    # the full, happy room; her hands keep working
    room(fx, 0, t["amma"].a, 1); room(fx, t["amma"].a, t["bubble"].a + .4, .45, 3); add(fx, sizzle(t["bubble"].a), 0, .05)
    hands(music, .05, t["amma"].a - .1, .3); add(music, pad((1, 1.25, 1.5), t["bubble"].a - t["amma"].a + .5), t["amma"].a, .1)
    # the steam opens: the same laughter, long ago and far away
    a, e = t["bubble"].a, t["alone"].a
    add(fx, whoosh(1.1, 400, 4000), a - .1, .3); old = laughter(e - a, 1.2); add(fx, band(old, 250, 900), a, 2.2)
    for i, r in enumerate((8, 10, 12, 15)): add(fx, bell(SA * r, 1.4, 4), a + .3 + i * .16, .035)
    add(music, glass(SA * 3, t["match"].a - a), a, .045); add(music, pad((.5, .75, 1), e - t["girl"].a), t["girl"].a, .13); add(fx, sizzle(e - t["girl"].a + 1), t["girl"].a, .07)
    # the table goes dark: the laughter thins out until only the roti is left
    room(fx, e - .4, b["dark"] + .9, .6, 4.5); add(fx, whoosh(1.6, 80, 500), b["dark"], .35); add(fx, sizzle(t["gita"].a - e), e, .05); add(music, pad((.5,), t["gita"].a - e), e, .14)
    # the verse: one low note, and small hands patting in the dark
    add(music, pad((.5, .75, 1), t["notice"].a - t["gita"].a + .5), t["gita"].a, .2); add(fx, bell(SA * 4, 3, 1.4), t["gita"].a + .15, .1)
    for i in range(9): add(fx, pat(190), t["gita"].a + .9 + i * .63, .1)
    # she sees; almost silent
    add(music, glass(SA * 4, t["again"].a - t["notice"].a), t["notice"].a, .035); add(fx, thump(55, .6, .1), b["see"], .3); add(fx, thump(55, .6, .1), t["drop"].a + .3, .35)
    # the room returns, then only her heart
    room(fx, t["again"].a - .3, t["fear"].a + .3, 1, 1); add(fx, whoosh(.5, 300, 3000), t["again"].a - .3, .2)
    a = t["fear"].a
    room(fx, a, t["his"].a + .4, .3, 3); add(music, tension(t["his"].a - a), a, .1)
    for x in np.arange(a, t["his"].a - .3, .8): add(fx, thump(58, .3, .1), x, .4); add(fx, thump(50, .3, .1), x + .22, .28)
    add(fx, tick(), b["flame"], .3); add(fx, whoosh(.5, 200, 900), b["flame"], .2); add(music, pad((.5, 1, 1.5), t["come"].b - t["his"].a), t["his"].a, .14); hands(music, t["stop"].a, t["cook"].b, .16)
    # after the silence: his chair, and a second pair of hands
    a = b["stand"]; add(fx, band(noise(.4), 180, 900) * np.sin(np.pi * secs(.4) / .4) * (1 + .7 * np.sin(2 * np.pi * 38 * secs(.4))), a, .3)
    hands(music, t["roll"].a, dur - 1.6, .3, two=True); add(music, pad((.5, 1, 1.25, 1.5), dur - a), a, .2); add(fx, sizzle(t["wait"].a - t["roll"].a), t["roll"].a, .05)
    for x in np.arange(t["roll"].a, t["map"].a, .45): add(fx, whoosh(.4, 150, 900), x, .16)  # the rolling pin
    for i, r in enumerate((6, 5, 4)): add(fx, steel(r), b["show"] + i * .13, .14)
    add(fx, couple, b["laugh"] - .1, 2.6)
    # everyone waits, then everyone eats
    for x in (t["wait"].a + .3, t["wait"].a + 1.2): add(fx, steel(7), x, .1)
    room(fx, t["sit"].a, dur, .5)
    for i in range(5): add(fx, steel(rng.uniform(6, 11)), t["sit"].a + 1.4 + i * .75, .07)
    for i, r in enumerate((4, 5, 6, 8, 10)): add(music, bell(SA * r, 2.2, 2.2), dur - 2.0 + i * .12, .15)
