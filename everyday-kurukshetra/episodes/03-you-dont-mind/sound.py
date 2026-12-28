# Episode 3 sound cues. t = line times, b = beats. The music is made of the party: claps, hangers and glasses.
from sound import *


def clap(): return band(noise(.12), 900, 3500) * np.exp(-secs(.12) * 55)


def hanger(): return cup(rng.uniform(2300, 3100)) * np.exp(-secs(.9) * 9)


def fabric(d): return whoosh(d, 1200, 6000) * (1 + .5 * np.sin(2 * np.pi * 23 * secs(d)))


def applause(fx, a, b, people, gain):  # each person claps at their own speed
    for p in range(people):
        for x in np.arange(a + p * .04, b, .19 + .017 * p): add(fx, clap(), x + rng.uniform(-.015, .015), gain * rng.uniform(.7, 1))


def chatter(d):  # a room full of voices, no words
    beat = np.arange(0, d + .3, .13)
    return sum(band(noise(d), f, f * 1.5) * np.interp(secs(d), beat, rng.uniform(0, 1, len(beat)) ** 2) for f in (260, 420, 700, 1100)) * swell(secs(d), d, .3)


def pop():
    x = secs(.14)
    return np.sin(2 * np.pi * (420 * x + 2600 * x ** 2)) * np.exp(-x * 30)


def groove(music, a, b, gain):  # claps, a soft low beat and glasses
    for i, x in enumerate(np.arange(a, b, .27)):
        if i % 4 == 0: add(music, thump(82, .3, .2), x, gain * 2)
        if i % 4 == 2: add(music, clap(), x, gain * 1.6)
        add(music, cup(SA * (4, 6, 5, 6, 8, 6, 5, 6)[i % 8]), x, gain * .55)


def score(music, fx, t, b, dur):
    # getting ready: hangers on the rail, a light beat that stops at the first daydream
    for x in (.02, .5, 1.5): add(fx, hanger(), x, .05)
    groove(music, .05, t["no"].a - .1, .12)
    # no: cold, two notes rubbing, and footsteps walking away. yes: warm, quicker and quicker, then everyone claps
    add(fx, thump(55, .6, .3), t["no"].a - .03, .4); add(music, tension(t["yes"].a - t["no"].a), t["no"].a, .16)
    for i in range(4): add(fx, thump(95, .12, .5), t["cold"].a + .6 + i * .32, .16 - .03 * i)
    add(fx, whoosh(.4, 600, 5000), t["yes"].a - .2, .16); add(music, pad((1, 1.25, 1.5, 2), t["give"].a - t["yes"].a), t["yes"].a, .16)
    groove(music, t["like"].a, t["give"].a - .1, .1); applause(fx, t["adore"].a, t["heart"].a, 3, .08); applause(fx, t["heart"].a, t["give"].a - .05, 5, .12)
    for i, r in enumerate((8, 10, 12, 15, 16)): add(fx, bell(SA * r, .7, 7), t["heart"].a + i * .09, .05)
    # the dress pulls tight, then goes
    add(fx, fabric(.5), b["hold"], .14); add(music, tension(b["slip"] - b["hold"]), b["hold"], .12); add(fx, fabric(.4), b["slip"], .3)
    # the party that passes her by; the room thins out while she waits
    a, hush = t["praise"].a - .15, t["thanks"].a
    add(fx, chatter(hush - a + .3), a, .3); groove(music, a, hush, .12)
    add(fx, chatter(t["crush"].a + .4 - hush), hush, .12)
    # the cup crumples
    for i in range(34): add(fx, band(noise(.03), 1500, 9000) * np.exp(-secs(.03) * 150), b["crumple"] + .24 * rng.random(), rng.uniform(.15, .45))
    # the daydream empties: one clapper fewer each time, until only a low note is left
    edges, end = [t["gita"].a, *b["leave"]], t["again"].a
    for i, x in enumerate(b["leave"]): applause(fx, edges[i], x + .2, 5 - i, .1); add(fx, whoosh(.45, 300, 1800), x, .08)
    add(music, pad((1, 1.25, 1.5), end - edges[0]), edges[0], .13); add(music, pad((.5,), end - edges[2]), edges[2], .18)
    # time runs backwards: a tape squeal that slows down, with chirps of the scenes going past
    a, d = t["rewind"].a, t["again"].a - t["rewind"].a; x = secs(d)
    add(fx, np.sin(2 * np.pi * np.cumsum(500 + 1500 * np.sin(np.pi * x / d) + 160 * np.sin(2 * np.pi * 19 * x)) / R) * swell(x, d, .1), a, .1)
    add(fx, whoosh(d, 900, 7000), a, .4); add(fx, thump(70, .3, .6), t["again"].a - .04, .4)
    # the same question; the fear returns, the fake yes rings for a moment, then the truth is quiet
    add(fx, hanger(), t["again"].a, .05); add(music, tension(t["fake"].a - t["fear"].a), t["fear"].a, .15)
    add(music, pad((1, 1.25, 1.5, 2), t["mean"].a - t["fake"].a), t["fake"].a, .12)
    add(music, glass(SA * 3, t["happy"].a - t["planned"].a), t["planned"].a, .05); add(music, pad((.5, .75), t["enough"].a - t["happy"].a), t["happy"].a, .12)
    # she holds on: it builds and stops dead
    add(fx, fabric(.8), t["enough"].a + .2, .12); add(fx, fabric(.4), t["enough"].b - .9, .16); add(music, tension(t["enough"].b - t["enough"].a), t["enough"].a, .14)
    # her "No." stands alone; the bubble bursts and a warm chord opens under her answer
    add(fx, pop(), b["pop"], .5)
    for i, r in enumerate((8, 10, 12, 16, 20, 24)): add(fx, bell(SA * r, .5, 9), b["pop"] + .03 + i * .045, .035)
    add(music, pad((.5, 1, 1.25, 1.5), b["pick"] + .8 - b["pop"]), b["pop"], .13)
    add(fx, hanger(), b["pick"], .07); add(fx, fabric(.4), b["pick"], .16)
    # the party again, warm, through to the end without a gap
    a = b["pick"] + .3; groove(music, a, dur - .7, .14); add(music, pad((.5, 1, 1.25, 1.5), dur - a), a, .2); add(fx, chatter(dur - a), a, .2)
    for i, r in enumerate((4, 5, 6, 8)): add(music, bell(SA * r, 1.6, 3), t["thankyou"].b + i * .09, .16)
