# Episode 4 sound cues. t = line times, b = beats. One tune runs through it: her ringtone. It nags, it piles up,
# it falls apart in the verse, and once she has her own time back it returns slow and warm as the music.
from sound import *

TUNE = (4, 5, 6, 5, 7.5, 6)  # ratios to SA


def marimba(ratio, d=.5): x = secs(d); f = SA * ratio; return (np.sin(2 * np.pi * f * x) * np.exp(-x * 9) + .3 * np.sin(2 * np.pi * f * 3.9 * x) * np.exp(-x * 26)) * np.minimum(1, x / .002)


def ringtone(track, at, gain, step=.13, notes=6):
    for i in range(notes): add(track, marimba(TUNE[i % 6]), at + i * step, gain)


def buzz(d): return np.sin(2 * np.pi * 82 * secs(d)) * (np.sin(2 * np.pi * 11 * secs(d)) > -.2) * swell(secs(d), d, .05)


def typing(fx, a, b, gain):
    x = a
    while x < b: add(fx, tick(), x, gain * rng.uniform(.6, 1)); x += rng.uniform(.07, .17)


def score(music, fx, t, b, dur):
    # the first call: ring, pick up
    ringtone(fx, b["ring1"], .3); add(fx, buzz(.7), b["ring1"], .12); add(fx, ping(False), b["pick1"], .1)
    add(music, pad((1, 1.25, 1.5), t["life"].a - t["busy"].a + .3), t["busy"].a, .13); add(fx, thump(60, .5, .1), t["team"].a - .1, .25)
    add(fx, bell(SA * 8, .8, 5), t["life"].a, .06)
    # again and again: the tune loops under everything, faster and lower each time
    typing(fx, t["noon"].a + .05, b["ring2"], .22)
    ringtone(fx, b["ring2"], .3, .11); add(fx, buzz(.6), b["ring2"], .12); add(fx, ping(False), t["more"].a - .08, .1)
    ringtone(fx, b["ring3"], .32, .09, 8); add(fx, buzz(.7), b["ring3"], .14); add(fx, ping(False), t["last"].a - .08, .1)
    a, e = t["noon"].a, t["update"].a - .15
    add(music, tension(e - a) * np.linspace(.3, 1, int((e - a) * R)), a, .1); add(music, pad((.5, .75, 1), e - a), a, .12)
    x, i = b["ring2"] + .8, 0
    while x < e: add(music, marimba(TUNE[i % 6] / 2), x, .1 + .008 * i); x += max(.11, .24 - .006 * i); i += 1
    # the meeting: thin and exposed
    add(music, pad((.5, .75), t["gita"].a - t["update"].a), t["update"].a, .13); add(fx, thump(55, .7, .1), t["fixed"].b - .1, .3); add(fx, thump(52, .8, .1), t["fall"].a + .2, .38)
    # the verse: each window that closes gives back one note of the tune
    add(music, pad((.5, .75, 1), t["hot"].a - t["gita"].a + .4), t["gita"].a, .2); add(fx, bell(SA * 4, 3, 1.4), t["gita"].a + .2, .1)
    for at, r in ((b["shut1"], 7.5), (b["shut2"], 6), (b["shut3"], 5)): add(fx, bell(SA * r, 2, 2), at, .16); add(fx, whoosh(.3, 400, 3000), at - .05, .12)
    add(fx, bell(SA * 4, 2.6, 1.5), b["clear"], .18)
    # morning again: it rings, and stops when her hand stops
    typing(fx, t["hot"].a + .05, b["ring4"], .22); ringtone(fx, b["ring4"], .3, .13, 8); add(fx, buzz(.9), b["ring4"], .12)
    add(music, pad((.5, 1, 1.5), t["four"].b - t["help"].a + .4), t["help"].a, .15); add(fx, ping(True), b["pick4"], .1)
    # her own time: the tune, slow and warm
    a = t["work"].a; add(music, pad((.5, 1, 1.25, 1.5), b["ring5"] - a), a, .17)
    for i, x in enumerate(np.arange(a + .1, b["ring5"] - .5, .42)): add(music, bell(SA * TUNE[i % 6], 1.6, 2.4), x, .13)
    typing(fx, a, t["sip"].a - .1, .2); add(fx, cup(1500), t["sip"].b - .15, .07)
    for i, r in enumerate((4, 5, 6, 7.5, 8)): add(fx, marimba(r), t["done"].a + .2 + i * (b["full"] - t["done"].a - .3) / 5, .13)
    for r in (8, 10, 12): add(fx, bell(SA * r, 1.6, 2.6), b["full"], .08)
    add(fx, whoosh(.35, 300, 2500), b["close"], .16); add(fx, whoosh(1.0, 250, 1200), t["breathe"].a + .25, .13)   # she breathes out
    # 4:00
    for x in (.1, .4): add(fx, tick(), t["clock"].a + x, .3)
    ringtone(fx, b["ring5"], .2, .17)
    add(music, pad((.5, 1, 1.25, 1.5), dur - t["now"].a), t["now"].a, .19)
    for i, x in enumerate(np.arange(t["yes"].a + .2, dur - 1.7, .42)): add(music, bell(SA * TUNE[i % 6], 1.6, 2.4), x, .12)
    for i, r in enumerate((4, 5, 6, 8)): add(music, bell(SA * r, 2, 2), dur - 1.6 + i * .12, .15)
