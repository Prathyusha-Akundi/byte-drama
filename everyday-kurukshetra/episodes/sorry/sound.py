# "Sorry". One tune of two notes that step down, like the word itself. It comes with every ask, stops when Riya shouts, and turns upwards on "I can't."
# The places, pages, peel, phone buzz and laughter were made with ElevenLabs (sounds/). Typing, "tok" and the music are made here. A sketch for the rough cut.
import subprocess
from pathlib import Path
from sound import *

note = lambda k: 2 * SA * 2 ** (k / 12)
CHORDS = dict(i=(0, 3, 7), VI=(-4, 0, 3), iv=(-7, 0, 5), v=(-5, -2, 2), III=(-9, -2, 3), I=(-12, 4, 7), IV=(-7, 0, 9), V=(-5, 2, 11), low=(-12, -5, 0))


def piano(k, d=2.4):
    f = note(k); x = secs(d); return sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * x) * np.exp(-x * (1.5 + 1.1 * h)) / h ** 1.6 for h in range(1, 7)) * np.minimum(1, x / .006) * np.minimum(1, (d - x) / .2)
def strings(ks, d, rise=.6):
    x = secs(d); s = sum(np.sin(2 * np.pi * h * (note(k) * w * x + .0016 * note(k) / SA * np.sin(2 * np.pi * 4.7 * x + k))) / h ** 1.2 for k in ks for w in (.997, 1, 1.004) for h in range(1, 6)); return s / len(ks) / 3 * swell(x, d, rise)
def pluck(k): x = secs(.4); return sum(np.sin(2 * np.pi * note(k) * h * x) * np.exp(-x * (10 + 5 * h)) / h for h in range(1, 6)) * np.minimum(1, x / .002)
def tok(): x = secs(.16); return np.sin(2 * np.pi * np.cumsum(190 + 160 * np.exp(-x * 90)) / R) * np.exp(-x * 34) + .25 * band(noise(.16), 300, 1400) * np.exp(-x * 70)


def clip(name, a=0, z=None):
    """A recorded sound, from a to z seconds, as loud as the others."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", Path(__file__).with_name("sounds") / f"{name}.mp3", *"-af highpass=f=90 -ac 1 -ar 48000 -f f32le -".split()], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "f4")[int(a * R):int(z * R) if z else None].copy(); k = min(len(x) // 2, int(.03 * R)); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); w = np.sqrt((x ** 2).mean()); return x / w


def score(music, fx, t, b, dur):
    def place(x, a, z, much, skip=0): n = int((z - a) * R); y = np.resize(x[int(skip * R):], n); s = np.arange(n) / R; add(fx, y * np.minimum(1, np.minimum(s, n / R - s) / .12), a, much)
    room = lambda a, z, much=.008: add(fx, band(noise(z - a), 90, 380) * np.minimum(1, np.minimum(secs(z - a), z - a - secs(z - a)) / .1), a, much)
    for a, z in ((0, b["shop"]), (b["ask2"], b["auto"]), (b["ask3"], b["dinner"]), (b["frozen"], b["sweet"]), (b["cant"], b["drop"]), (b["are"], dur)): room(a, z)
    place(clip("auto"), b["auto"], b["ask3"], .035, 4); food = clip("restaurant"); place(food, b["dinner"], b["snap"] + .2, .050); place(food, b["snap"] + .2, b["frozen"], .018, 5); place(food, b["shop"], b["ask2"], .012, 12); place(food, b["sweet"], b["cant"], .016, 8); place(food, b["drop"], b["are"], .016, 15)

    # thumbs on glass, on the same poses as in the picture
    BEAT = dict(type="R.LR..L.RL.R...L.", fast="RLR.LRLR.RL.LRLRL", hard="RLR.LR..RLRL.R..", one="R..R.R....", left="L..L.L....")
    def typing(mode, a, z, much=.05):
        for n in range(int(a * 12 + .5), int(z * 12 + .5)):
            if BEAT[mode][n % len(BEAT[mode])] != ".": add(fx, thump(300 + 45 * (n % 3), .05, .5), n / 12, much)
    k, m, o, w = t["check"], t["mind"], t["month"], t["why"]
    for mode, a, z, *much in (("type", 0, b["falter"]), ("type", b["on"], b["send"] - .25), ("left", b["shop"] + .5, b["ask2"] - .9), ("one", b["ask2"], b["ask2"] + .9), ("type", b["ask2"] + .9, k.b - .1), ("left", b["auto"] + .7, b["auto"] + 2.3), ("type", m.a, m.a + 1.75), ("type", m.a + 3.3, m.b), ("fast", b["ask4"], b["freeze"], .07), ("type", o.a, b["sent4"] - .2),
                              ("hard", b["snap"], w.a + 7.7, .075), ("type", b["sweet"], t["hi"].a + 8.1, .03), ("type", t["promise"].a, t["promise"].a + 1.45), ("type", t["promise"].a + 1.9, b["sent5"] - .2), ("hard", b["drop"] + 1.4, t["serious"].a + 5.9, .05), ("type", t["are"].a, t["are"].a + .9, .04)): typing(mode, a, z, *much)
    for at in (b["send"], k.b + .08, m.b, b["sent4"], b["sent5"], t["cant"].b + .08, t["are"].b + .08): add(fx, ping(True), at, .06)
    for a, z in ((m.a + 1.75, m.a + 2.4), (b["undo"], o.a), (b["fold"] + .3, b["fold"] + 1.1)):      # the delete key, held
        for at in np.arange(a, z, 1 / 12): add(fx, tick(), at, .05)
    for at in (b["up1"] + 5 / 12, b["up2"] + 5 / 12): add(fx, tok(), at, .34)
    add(fx, clip("buzz", .15, 2.0), b["dinner"] + 1 / 12, .07)
    page = clip("page", 1.1, 3.85)
    for at, much in ((m.a + 1.6, .020), (b["frozen"] + .6, .022), (t["answer"].b - .1, .030)): add(fx, page, at, much)
    for i in range(8): add(fx, thump(240 + 12 * i, .07, .8), b["sorry"] + ((0, 2, 4, 6, 8, 11, 12, 13)[i] + 2) / 12, .07)
    add(fx, thump(200, .10, .8), b["press"], .16); add(fx, clip("peel", 2.6, 4.6), b["press"] + .45, .055); add(fx, whoosh(.3, 400, 2500), b["press"] + 1, .05)
    for at in (b["ask4"], b["sweet"]): add(fx, whoosh(.5, 700, 5000), at - .25, .10)          # the paper wipe
    laugh = clip("laugh", 1.4, 6.0); add(fx, laugh[:int(1.2 * R)], b["up2"] + .75, .022); add(fx, laugh, b["join"] + .2, .050); add(fx, thump(120, .16, .7), b["join"] + 17 / 12, .16)
    murmur = sf.read(Path(__file__).with_name("vo.wav"))[0]; v = t["story"]; hum = band(murmur[int(v.a * R):int((v.a + 1.8) * R)], 120, 520); add(fx, hum / np.sqrt((hum ** 2).mean()), b["frozen"] + .05, .012)      # Dadi, in the next room, before the words are clear

    # the music: one line that never stops, except while Meera is frozen
    def bed(rows, much):
        for (a, c), (z, _) in zip(rows, rows[1:]): add(music, strings(CHORDS[c], z - a + .7), a, much)
    bed([(0, "i"), (2.4, "VI"), (b["shop"], "III"), (b["ask2"], "i"), (b["ask2"] + 2.2, "iv"), (b["auto"], "VI"), (b["ask3"], "i"), (m.a + 2.6, "iv"), (b["up1"], "v"), (b["ask4"], "i"), (b["freeze"], "iv"), (o.a, "VI"), (b["dinner"], "III"), (b["snap"], "i"), (w.a + 2.2, "v"), (w.a + 4.1, "iv"), (w.a + 6.2, "v"), (b["frozen"] - .75, "v")], .055)
    bed([(b["sorry"], "low"), (b["read"], "VI"), (b["tell"], "iv"), (b["boy"], "III"), (b["dadi"], "IV"), (b["reach"], "VI"), (t["answer"].a + 2.2, "III"), (b["fold"], "i"), (b["answer"], "VI"), (t["promise"].a + 1.9, "III"), (b["card"], "iv"), (b["press"], "v"), (b["press"] + 1.0, "I"), (b["sweet"], "IV"), (b["sweet"] + 2.4, "I"), (b["sweet"] + 4.8, "iv"), (b["sweet"] + 6.8, "V"), (b["cant"], "I"), (b["drop"], "iv"), (b["drop"] + 3.4, "v"), (b["are"], "IV"), (b["up2"], "V"), (b["join"], "I"), (b["join"] + 1.7, "IV"), (dur - .7, "I")], .055)
    two = lambda at, hi, lo, much=.11: (add(music, piano(hi), at, much), add(music, piano(lo), at + .42, much))
    for at, hi, lo in ((.05, 8, 7), (2.9, 3, 2), (k.a + 2.6, 8, 7), (m.a, 8, 7), (m.a + 4.4, 3, 2), (o.a + .5, 8, 7)): two(at, hi, lo)
    for i, q in enumerate((3, 7, 10, 7, 12, 10)): add(music, pluck(q), b["shop"] + .1 + i * .42, .05); add(music, pluck(q), b["sweet"] + .1 + i * .42, .05); add(music, pluck(q), b["sweet"] + 2.7 + i * .42, .04)
    for i, at in enumerate(np.arange(b["snap"] + .1, b["frozen"] - .3, .25)): add(music, pluck((-12, -12, -9, -12, -5, -12, -10, -12)[i % 8]), at, .055)      # low and quick under the shouting
    for i in range(5): add(music, piano((8, 7, 8, 7, 7)[i]), b["sorry"] + (2 + 2 * i) / 12, .07)
    two(t["answer"].a + 3.5, 3, 7, .09)
    for i, at in enumerate((4, 5, 6, 7, 8, 10)): add(music, piano((12, 10, 8, 7, 3, 0)[i]), b["fold"] + at / 12, .07)
    two(t["promise"].a + 1.9, 3, 7, .10); two(t["cant"].a, 7, 12, .14); two(t["are"].a, 9, 16, .13)                                   # the same two notes, now going up
    for i, (at, q) in enumerate(((.1, 7), (.55, 9), (1.0, 12), (1.45, 16), (2.1, 14), (2.55, 12))): add(music, piano(q), b["join"] + at, .10)
    for i, at in enumerate(np.arange(t["are"].b + .1, b["join"] - .1, .42)): add(music, pluck((0, 4, 7, 4, 9, 7, 4, 7)[i % 8]), at, .07)
    s = np.arange(len(music)) / R; music *= np.interp(s, [b["frozen"] - .05, b["frozen"] + .25, b["sorry"] - .05, b["sorry"] + .4], [1, 0, 0, 1]) * np.interp(s, [t["are"].b, t["are"].b + .5, b["join"], b["join"] + 1], [1, 1.8, 1.8, 1])
