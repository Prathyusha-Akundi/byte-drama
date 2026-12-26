# Episode 2 sound cues. t = line times, b = beats. The music is made of kitchen sounds: glasses and cups.
from sound import *


def typing(fx, a, b):
    for x in np.arange(a, b, .1): add(fx, tick(), x + rng.uniform(-.02, .02), rng.uniform(.12, .22))


def hiss(d): return band(noise(d), 2500, 9000) * np.linspace(0, 1, int(d * R)) ** 2  # milk coming up


def bird(freq):
    x = secs(.16)
    return np.sin(2 * np.pi * (freq * x + 1800 * x ** 2)) * np.sin(np.pi * x / .16) ** 2


def score(music, fx, t, b, dur):
    # hook: angry typing
    add(music, tension(b["sent"]), 0, .07); typing(fx, 0, t["good"].b)
    # send, then a bright chime
    add(fx, thump(70, .3, 1), b["sent"], .3); add(fx, whoosh(.55, 500, 5000), b["sent"], .2); add(fx, ping(True), b["sent"] + .1, .13)
    for i, r in enumerate((1, 1.25, 1.5, 2)): add(music, bell(SA * 4 * r, 1.4, 3), b["sent"] + .25 + i * .08, .07)
    # the lost day: pings pile up, the milk goes over
    for i, x in enumerate(b["bubbles"]):
        add(fx, ping(i % 2), x, .11 if i < 3 else .06); add(fx, thump(70 + i * 2, .25, .5), x, .16)
    add(fx, hiss(b["boil"] - t["win"].a), t["win"].a, .12)
    over = t["said"].a - b["boil"]; add(fx, hiss(over)[::-1], b["boil"], .22)
    for i in range(14):  # cups tapped faster and higher
        u = i / 14; add(music, cup((700, 930)[i % 2] * (1 + .15 * u)), t["fight"].a + (t["said"].a - t["fight"].a) * u ** .75, .09 + .08 * u)
    # in bed, arguing with nobody, while the clock ticks
    for x in np.arange(t["said"].a, t["gone"].b - .3, .5): add(fx, tick(), x, .35)
    add(music, tension(t["gone"].b - t["said"].a), t["said"].a, .07)
    # verse: the rush rises, then lets go
    rise = t["yogi"].a - t["vega"].a; x = secs(rise)
    add(music, (np.sin(2 * np.pi * 46 * x) + .5 * np.sin(2 * np.pi * 69 * x)) * (x / rise) ** 1.5 * np.minimum(1, (rise - x) / .3), t["vega"].a, .14)
    calm = t["yogi"].b - t["yogi"].a
    add(music, glass(SA * 3, rise + .8), t["vega"].a, .045); add(music, glass(SA * 3.2, rise), t["vega"].a + .8, .03)
    add(music, glass(SA * 4, calm + 1.2), t["yogi"].a, .05); add(music, glass(SA * 3, calm), t["yogi"].a + .8, .045)
    add(music, pad((.5, 1), rise + calm), t["vega"].a, .05)
    # time runs back
    back = b["rewound"] - t["yogi"].b; add(fx, hiss(back), t["yogi"].b, .2)
    for i, x in enumerate(np.linspace(t["same"].a, b["rewound"], 8)): add(fx, ping(i % 2)[::-1], x, .05)
    for i, r in enumerate((1, 1.5, 2)): add(music, bell(SA * 4 * r, 1.6, 3), b["rewound"] + i * .1, .05)
    # same insult, same fury, then nothing
    add(fx, ping(False), b["insult"], .16); add(fx, thump(75, .3, .8), b["insult"], .25)
    up = t["send"].a - b["insult"]; add(music, tension(up), b["insult"], .2); add(fx, hiss(up), b["insult"], .2); typing(fx, b["insult"] + .5, t["send"].a)
    # a breath, one click, the flame goes down
    add(fx, whoosh(.65, 300, 1500), t["mute"].a, .25); add(fx, thump(320, .08, 1.5), b["muted"], .4)
    add(fx, whoosh(1.1, 250, 1200), b["muted"] + .35, .28); add(fx, thump(240, .08, 1.5), b["low"], .3)
    # morning; carries through to the end without a gap
    for i, x in enumerate(np.arange(b["muted"] + .3, dur - .8, 2.6)):
        add(music, glass(SA * (3, 10 / 3, 8 / 3, 3)[i % 4], 3.6), x, .04); add(music, pad((.5, 1, 1.5), 3.6), x, .055)
    for bar in range(4):
        for x, r in ((0, 4), (.42, 5), (.63, 6), (1.26, 5), (1.68, 4), (2.1, 8 if bar % 2 else 6)):
            if (x := t["walk"].a + bar * 2.52 + x) < dur - .4: add(music, cup(SA * r), x, .075)
    for x in np.arange(t["walk"].a - .4, dur - .5, .85):
        for i in range(rng.integers(1, 4)): add(fx, bird(rng.uniform(2600, 3600)), x + i * .19, .035)
