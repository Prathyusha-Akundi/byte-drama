# Episode 6. One tune: she plays it to the cupboard, it breaks off in front of people, comes back in pieces at home, and is finished only on presentation day.
# Under it water: single drops from a tap, a steady rain by the end. The rest is a home, a hall and paper.
import subprocess
from pathlib import Path
from sound import *


def drop(freq):  # one drop falling into a bucket: the pitch slips up as it lands
    x = secs(.5); return np.sin(2 * np.pi * np.cumsum(freq * (1 + .35 * (1 - np.exp(-x * 40)))) / R) * np.exp(-x * 13) * np.minimum(1, x / .002)


C = 2 * SA                                                   # the tune's home note
note = lambda k: C * 2 ** (k / 12)
CHORDS = dict(IV=(5, 9, 12), V=(7, 11, 14), vi=(9, 12, 16), I=(0, 4, 7), i=(0, 3, 7), VI=(-4, 0, 3), v=(-5, 0, 2))
TUNE = (("IV", 9, 12), ("V", 11, 14), ("vi", 12, 16), ("V", 14, 19))      # it climbs, and waits for the last note


def piano(k, d=1.8):
    f = note(k); x = secs(d); return sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * x) * np.exp(-x * (1.6 + 1.1 * h)) / h ** 1.5 for h in range(1, 7)) * np.minimum(1, x / .004) * np.minimum(1, (d - x) / .1)


def strings(ks, d, rise=.5):
    """A small string section holding a chord."""
    x = secs(d); s = sum(np.sin(2 * np.pi * h * (note(k) * w * x + .0016 * note(k) / C * np.sin(2 * np.pi * 5.1 * x + k))) / h for k in ks for w in (.997, 1, 1.004) for h in range(1, 7)); return s / len(ks) / 3 * swell(x, d, rise)


def pluck(k): x = secs(.35); return sum(np.sin(2 * np.pi * note(k) * h * x) * np.exp(-x * (11 + 5 * h)) / h for h in range(1, 6)) * np.minimum(1, x / .002)
def heart(): return np.concatenate([thump(52, .22, .1), thump(46, .30, .1)])


def scrub(fx, t, b):
    """A tape pulled backwards: the film's own voices, reversed and fast. It ends dead on the last frame."""
    said = sf.read(Path(__file__).with_name("vo.wav"))[0]; span = b["open"] - b["back"]; x = secs(span)
    lines = [said[int(t[n].a * R):int(t[n].b * R)][::-1] for n in ("who", "thanks", "broke", "present", "no")]
    voice = np.concatenate([v / np.sqrt((v ** 2).mean()) for v in lines]); run = np.cumsum(1 + .22 * np.sin(2 * np.pi * 5 * x) + .5 * x)
    voice = np.interp(run / run[-1] * (len(voice) - 1), np.arange(len(voice)), voice)
    hiss = band(noise(span), 900, 7000); hiss *= (.65 + .35 * np.sin(2 * np.pi * 17 * x)) / np.sqrt((hiss ** 2).mean())
    whine = np.sin(2 * np.pi * np.cumsum(620 + 700 * x + 60 * np.sin(2 * np.pi * 9 * x)) / R); add(fx, np.tanh((voice + .55 * hiss + .35 * whine) * .7) * np.minimum(1, x / .01), b["back"], .28)


def murmur():
    """The ElevenLabs hall (murmur.mp3), evened out and without the rumble a phone loses."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", Path(__file__).with_name("murmur.mp3"), *"-af highpass=f=300,highpass=f=300 -ac 1 -ar 48000 -f f32le -".split()], capture_output=True, check=True).stdout
    m = np.frombuffer(raw, "f4")[R // 2:-R]; return m / np.sqrt(np.convolve(m ** 2, np.ones(R // 2) / (R // 2), "same") + 1e-9)


def score(music, fx, t, b, dur):
    voices = murmur()
    def people(a, z, *level, skip=0):  # murmuring from a to z; level: (time, loudness) points
        n = int((z - a) * R); x = a + np.arange(n) / R; add(fx, np.roll(voices, -int(skip * R))[:n] * np.interp(x, *zip(*level)) * np.minimum(1, np.minimum(x - a, z - x) / .04), a)
    people(b["hall"] - .3, b["eyes"], (b["hall"] - .3, .052), (b["stage"] + .4, .052), (b["stage"] + 1.2, .022))
    people(b["flee"], b["steps"], (b["flee"], .020), (b["turn"], .034), (b["steps"], .026), skip=1.5)
    people(b["crowd"], b["eyes2"], (b["crowd"], .052), (b["hall2"], .046), (b["hall2"] + .8, .022), (b["eyes2"], .018))
    people(b["whole"], b["faces"], (b["whole"], .010), (b["faces"], .010), skip=2)
    def place(a, z, lo, hi, much): d = z - a; add(fx, band(noise(d), lo, hi) * np.minimum(1, np.minimum(secs(d), d - secs(d)) / .08) * much, a)
    creak = lambda d, f: np.sign(np.sin(2 * np.pi * np.cumsum(f + 26 * np.sin(2 * np.pi * 3.1 * secs(d))) / R)) * np.sin(np.pi * secs(d) / d) ** 2
    paper = lambda at, much=.14: add(fx, whoosh(.14, 2500, 9000), at, much)
    for a, z in ((0, b["alone"]), (b["open"], b["crowd"])): place(a, z, 90, 420, .012)                 # home
    place(b["alone"], b["hall"], 90, 300, .008)
    for a, z in ((b["hall"], b["eyes"]), (b["flee"], b["steps"]), (b["crowd"], b["eyes2"]), (b["still"], dur)): place(a, z, 120, 700, .016)      # the hall itself
    place(b["steps"], b["verse"], 200, 1200, .010)
    for o in (0, b["open"]):                                                                           # the tug of war, both times
        for at, d, f in ((.06, .30, 74), (.42, .30, 88), (.84, .28, 78)): add(fx, band(creak(d, f), 300, 1800), o + at, .12)
    add(fx, band(creak(.45, 66), 300, 1800), b["push"], .10); add(fx, band(creak(.75, 58), 300, 1500), t["okay"].a - .1, .12)      # she pushes; later she lets it open
    for at in (b["look"] + .20, b["look"] + .32): paper(at)
    for i in range(3): add(fx, cup(1900 + 260 * i), b["family"] + .06 + .13 * i, .035)
    add(fx, whoosh(.42, 200, 1400), b["slam"], .22); add(fx, thump(78, .45, .9), b["closed"] - .02, .85); add(fx, tick(), b["closed"] + .10, .5)
    x = secs(dur); rustle = band(noise(dur), 2500, 9000) * (.4 + .6 * np.sin(2 * np.pi * 12 * x) ** 2)      # her notes, exactly while they tremble: the bursts of tremor(3, t0) in scene.py
    for a, z, much in ((b["stage"], b["eyes"], .05), (b["broke"], b["block"], .02), (b["dusk"], b["breath"], .02), (b["hall2"], b["eyes2"], .042), (b["whole"], b["faces"], .008)):
        add(fx, rustle[int(a * R):int(z * R)] * np.clip(.15 + .75 * np.sin(8.3 * (x[int(a * R):int(z * R)] - a) + 3.8) + .5 * np.sin(13.7 * (x[int(a * R):int(z * R)] - a) + 2.4), .15, 1), a, much)
    # inside her head: the eyes open, one after another
    for i in range(10): add(fx, whoosh(.10, 700, 3000), b["eyes"] + .10 + .07 * i, .10)
    for i in range(4): add(fx, thump(95, .12, .8), b["run"] + .10 + .13 * i, .30 - .05 * i)               # she runs; a page comes down; sixty heads turn
    paper(b["run"] + .16, .12); add(fx, whoosh(.5, 400, 1800), b["turn"], .10)
    for i in range(10): add(fx, whoosh(.45, 300, 1500), b["out"] - .40 + .125 * i, .035)                   # the eyes go, softly
    # the drops: few and far apart until the verse
    for at, f in ((b["turn"] + .5, 740), (b["steps"] + .02, 660), (t["twenty"].b + .06, 740), (t["who"].b + .12, 587), (b["verse"] + .1, 880)): add(music, drop(f), at, .20)
    add(music, pad((1, 1.5, 2), b["back"] - b["verse"]), b["verse"], .16); add(fx, bell(SA * 4, 2.4, 1.6), t["mind"].a - .1, .06); add(fx, band(creak(.5, 60), 300, 1500), b["way"], .06)
    scrub(fx, t, b)
    for i in range(3): add(fx, cup(1900 + 200 * i), b["look2"] - .02 + .10 * i, .03)
    add(fx, thump(110, .16, .7), b["block"] + .12, .35)                                                # his feet in the doorway
    for i in range(5): add(fx, cup(1800 + 170 * (i * 3 % 5)), b["family2"] + .05 + .23 * i, .022)
    v = sf.read(Path(__file__).with_name("vo.wav"))[0]; add(fx, v[int(t["again1"].a * R):int(t["again1"].b * R)], t["again"].a - .02, .16)      # his "Again!", faint, under hers
    add(fx, tick(), b["click2"], .8); tune(music, t, b, dur)


def tune(music, t, b, dur):
    """The feeling of each scene, always under the voices."""
    def play(at, beat, much, bars=4, soft=0):                 # the tune on a piano; soft: how loud the strings are
        for i, (c, *m) in enumerate(TUNE[:bars]):
            for j, k in enumerate(m): add(music, piano(k), at + (2 * i + j) * beat, much)
            add(music, piano(CHORDS[c][0] - 12), at + 2 * i * beat, much * .7)
            if soft: add(music, strings(CHORDS[c], 2 * beat + .4), at + 2 * i * beat, soft)
    def fear(a, z, much):                                     # a cold string chord that tightens, and her heart, faster and faster
        x = secs(z - a); u = x / (z - a); s = strings((0, 1, 7), z - a + 1.2, .3)[:len(x)] * (.55 + .45 * np.sin(2 * np.pi * np.cumsum(7 + 6 * u) / R)); add(music, s * (.35 + .65 * u) * np.minimum(1, (z - a - x) / .03), a, much); at, gap = a, .92
        while at < z - .4: add(music, heart(), at, much * 2.0); at += gap; gap = max(.52, gap * .92)
    for o, z in ((.0, b["push"]), (b["open"], b["stop"])):    # the door: quick, nervous plucks
        for i, at in enumerate(np.arange(o + .06, z, .21)): add(music, pluck((0, 7, 3, 7, 0, 8, 3, 8)[i % 8]), at, .18)
    play(t["present"].a, .42, .15)                            # alone she is good: the whole climb, cut off before its last note
    fear(b["hall"], b["flee"], .20)
    for i, k in enumerate((12, 8, 7, 3)): add(music, piano(k, 2.4), b["run"] + .30 + .42 * i, .17)      # it falls down the stairs with her
    for i, c in enumerate(("i", "VI", "v")): at = b["steps"] + .1 + 1.5 * i; add(music, strings(CHORDS[c], 2.0, .8), at, .11); add(music, piano(CHORDS[c][1] + 12, 2.4), at + .1, .14); add(music, piano(CHORDS[c][0], 2.4), at + .75, .09)
    for i, k in enumerate((9, 12)): add(music, piano(k), t["broke2"].a + .42 * i, .13)                  # at home it starts, and stops
    for i, k in enumerate((9, 12, 11)): add(music, piano(k), t["broke3"].a + .42 * i, .13)
    play(t["whole"].a, .36, .12, soft=.04)                    # and climbs again, with a little warmth
    fear(b["crowd"], t["breathe"].a, .19)
    add(music, strings((5, 12), b["whole"] - b["out"] + .6, 2.2), b["out"] + .2, .10)                  # she breathes; the eyes go; one warm note opens
    beat = (b["click2"] - b["whole"]) / 8                     # her line: the full tune, and its last note lands on her click
    play(b["whole"], beat, .16, soft=.10)
    for i in range(16):
        c = CHORDS[TUNE[i // 4][0]]; add(music, piano(c[(0, 1, 2, 1)[i % 4]] + 12, .8), b["whole"] + i * beat / 2, .035 + .003 * i)
        if i > 3 and i % 2 == 0: add(music, thump(58, .30, .15), b["whole"] + i * beat / 2, .16 + .010 * i)
    end = dur - b["click2"]; add(music, strings((-12, 0, 4, 7, 12), end + .9, .05), b["click2"], .30); add(music, thump(50, .5, .2), b["click2"], .55)
    for k in (-12, 0, 7, 16, 24): add(music, piano(k, 2.4), b["click2"], .20)
    for i, k in enumerate((12, 16, 19, 24)): add(music, drop(note(k)), b["click2"] + .12 * i, .06)
