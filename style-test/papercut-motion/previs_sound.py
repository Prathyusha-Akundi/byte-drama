"""Rough sound for the previs: scratch voices from this Mac, and fight sounds in the spirit of South Indian masala films.
python previs_sound.py out.wav"""
import os, sys, subprocess, tempfile; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{HERE}/../../everyday-kurukshetra/engine')
import numpy as np, soundfile as sf
from sound import R, secs, noise, band, add, bell, whoosh, thump
from scipy.signal import resample_poly, butter, sosfilt
N = int(38.5 * R); voice, fx, drums = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(5)
WHO = dict(her='Tara (English (India))', aunty='Geeta', aunty2='Vani', friend='Soumya', man='Rishi (English (India))', man2='Aman (English (India))')


def speak(who, text, rate=200):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['say', '-v', WHO[who], '-r', str(rate), '-o', f'{d}/a.aiff', text], check=True); subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{d}/a.aiff', '-ar', str(R), '-ac', '1', f'{d}/a.wav'], check=True); x, _ = sf.read(f'{d}/a.wav')
    on = np.where(np.abs(x) > .02)[0]; x = x[on[0]:on[-1]]; return x / np.abs(x).max()

def fit(x, d): return x if len(x) <= d * R else np.interp(np.linspace(0, len(x) - 1, int(d * R)), np.arange(len(x)), x)
def low(x, f): return sosfilt(butter(2, f, 'low', fs=R, output='sos'), x)


# ---------- the sounds
def dishoom(big=1.):                                     # the film punch: crack, deep drop, slap-back
    x = secs(.55); f = 46 + 95 * np.exp(-x * 17); body = np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-x * 7); crack = band(noise(.55), 700, 6500) * np.exp(-x * 42) * 2.4; slap_ = band(noise(.55), 300, 1800) * np.exp(-x * 17) * .9
    hit = np.tanh((body * 1.5 + crack + slap_) * 1.5); o = np.zeros(int(1.1 * R)); [add(o, hit, d, g) for d, g in ((0, 1), (.10, .34), (.20, .17), (.31, .08))]; return o * big
def jet(d):                                              # a plane coming: rising hiss, whistle on top
    x = secs(d); u = x / d; w = np.sin(2 * np.pi * np.cumsum(500 + 1900 * u ** 2) / R) * .35 + np.sin(2 * np.pi * np.cumsum(760 + 2850 * u ** 2) / R) * .2; return (band(noise(d), 900, 7000) * .9 + w) * u ** 2.2 * np.minimum(1, (d - x) / .012)
def snap(): x = secs(.07); return band(noise(.07), 1200, 8000) * np.exp(-x * 70) * 1.5
def shing(): return sum(bell(f, .7, k) * g for f, k, g in ((2410, 6, .5), (3670, 7, .4), (5230, 9, .3), (7100, 12, .2)))
def crunch(d=.34):
    o = np.zeros(int((d + .1) * R))
    for a in np.sort(rng.uniform(0, d, 20)): g = rng.uniform(.01, .04); add(o, band(noise(g + .02), 900, 7500) * np.exp(-secs(g + .02) * 90), a, rng.uniform(.5, 1.6))
    return o
def stab(root=110):                                      # brass hit on a zoom
    x = secs(.55); y = sum(((root * r * w * x) % 1 - .5) * g for r, g in ((1, 1), (1.5, .7), (2, .8), (2.4, .5)) for w in (.996, 1.004)); return low(y, 2600) * np.minimum(1, x / .008) * np.exp(-x * 6.5) * .6
def parai(tone):                                         # frame drum: open or rim
    x = secs(.24); return np.sin(2 * np.pi * (105 * x + 2.4 * (1 - np.exp(-x * 45)))) * np.exp(-x * 17) * 1.2 + band(noise(.24), 400, 3000) * np.exp(-x * 45) * .7 if tone else band(noise(.24), 1900, 7000) * np.exp(-x * 75) + np.sin(2 * np.pi * 420 * x) * np.exp(-x * 60) * .5
def swish(d=.16): return whoosh(d, 1200, 7000) * 1.3
def groove(a, b, g=1., bpm=152):                         # fast six-eight: DUM ka ka DUM DUM ka
    s = 60 / bpm / 3; i = 0
    while a + i * s < b: k = (1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0)[i % 12]; add(drums, parai(k), a + i * s, g * (.55 if k else .26) * (1.25 if i % 6 == 0 else 1)); i += 1
def roll(a, b, g=.5):
    t = a
    while t < b: u = (t - a) / (b - a); add(drums, parai(1 if int((t - a) * 40) % 3 == 0 else 0), t, g * (.3 + .8 * u)); t += .085 - .045 * u


# ---------- voices: when, who, words, longest
V = [(.05, 'aunty', "You've put on weight.", 1.05), (3.75, 'friend', "You're home anyway, no?", 1.15), (6.1, 'her', 'Home. Not free.', 1.1), (7.45, 'man2', "You're too sensitive.", .9), (9.9, 'her', 'Very.', .5), (11.3, 'aunty2', 'Still not', .6), (13.6, 'her', 'Still happy.', .8), (14.7, 'man', "You won't understand.", 1.0), (15.88, 'her', 'Try me.', .45),
     (17.65, 'friend', 'Good salary! Lend me some.', 1.35), (20.5, 'her', "I don't lend money.", 1.2), (22.2, 'aunty', 'Too loud.', .5), (22.65, 'man2', 'Too quiet.', .5), (24.55, 'aunty2', 'Too thin.', .45), (24.85, 'man', 'Too healthy.', .5), (25.95, 'her', 'Pick one.', .6), (31.4, 'her', 'No.', .4), (33.15, 'aunty', "You've put on weight.", 1.15), (35.1, 'her', 'And?', .4)]
for t, who, words, most in V: add(voice, fit(speak(who, words, 205), most), t, 1. if who == 'her' else .85)
m = speak('aunty2', 'married', 190)[:int(.20 * R)]; n = np.cumsum(np.linspace(.75, .22, int(.68 * R))); n = n[n < len(m) - 1]; slow = np.interp(n, np.arange(len(m)), m); add(voice, slow * np.minimum(1, (len(slow) - np.arange(len(slow))) / 200), 12.62, .9)      # the word melts with the slow motion, and is cut off
x = speak('her', "Maybe they're right.", 165); e = np.zeros(len(x) + R); [add(e, x, d, g) for d, g in ((0, 1), (.16, .32), (.33, .15), (.5, .07))]; add(voice, e, 27.65, .75)
for i, (w, k) in enumerate((('aunty', 'too simple, too modern'), ('man', 'too slow, too fast'), ('friend', 'too much, too little'), ('man2', 'so young, so old'), ('aunty2', 'talk more, talk less'))): z = speak(w, k, 250)[:int((25.9 - 25.0 - i * .05) * R)]; add(voice, z, 25.0 + i * .05, .38)

# ---------- fight
def attack(fold, launch, hit, big=1., end='crunch'):
    for i in range(3): add(fx, snap(), fold + i * .09, .7)
    add(fx, shing(), fold + .30, .42); add(fx, jet(hit - launch), launch, 1.0); add(fx, dishoom(big), hit, 1.)
    if end: add(fx, crunch(), hit + .03, .55)
attack(1.02, 1.55, 2.10, 1.); add(fx, stab(98), 2.72, .7)
add(fx, whoosh(.3, 400, 3000), 3.6, .6); add(fx, swish(.2), 4.93, .9); add(fx, dishoom(.9), 5.10); add(fx, crunch(.4), 5.14, .7); [add(fx, stab(f), t, .75) for t, f in ((5.12, 110), (5.30, 131), (5.50, 165))]
attack(8.36, 8.82, 9.10, .9); add(fx, swish(), 9.0, .6)
add(fx, whoosh(.3, 400, 3000), 11.0, .6); attack(11.92, 12.34, 12.66, 0, None); x = secs(.7); add(fx, low(noise(.7), 260) * np.sin(np.pi * x / .7) * 2.2 + np.sin(2 * np.pi * (70 - 22 * x) * x) * np.sin(np.pi * x / .7) * .7, 12.62, .9); add(fx, thump(52, .3, .1), 12.72, .8); add(fx, thump(52, .3, .1), 13.0, .8); add(fx, dishoom(.9), 13.30); add(fx, crunch(), 13.32, .7)
attack(15.77, 16.42, 16.72, 1.15); add(fx, swish(), 15.84, .8); add(fx, stab(123), 15.88, .6)
add(fx, whoosh(.3, 400, 3000), 17.6, .6); add(fx, whoosh(.42, 300, 4500), 18.88, 1.3); [(add(fx, dishoom(1.25), t), add(fx, crunch(.16), t + .04, .6)) for t in (19.30, 19.61, 19.91)]; add(fx, crunch(.3), 20.0, .5)
roll(20.2, 20.5, .5); add(fx, swish(.35), 20.25, .8); add(fx, shing(), 20.78, .35)
attack(23.06, 23.40, 23.70, .95); add(fx, jet(.28), 23.72, .9); add(fx, dishoom(.95), 24.0); add(fx, crunch(), 24.03, .5); add(fx, swish(), 23.60, .8); add(fx, swish(), 23.90, .8)
for i in range(7): add(fx, snap(), 24.98 + i * .045, .6)
add(fx, shing(), 25.26, .5); [add(fx, jet(.58 - .03 * i), 25.32 + .03 * i, .5) for i in range(4)]; x = secs(.5); add(fx, np.sin(2 * np.pi * 43 * x) * np.exp(-x * 6) * 1.4, 25.9, 1.)
for i in range(8): add(fx, crunch(.3), 26.6 + .035 * i, .45)
for i in range(9): add(fx, thump(150 + 20 * (i % 3), .12, .8), 26.95 + .05 * i, .16)
add(fx, thump(62, .8, .1), 30.3, .30); add(fx, crunch(.3), 31.9, .8); add(fx, thump(130, .15, .6), 32.6, .3)
add(fx, whoosh(.5, 300, 2500), 33.0, .6); add(fx, stab(131), 35.03, .7); add(fx, swish(.2), 35.0, .6); add(fx, crunch(.22), 36.0, .6); add(fx, thump(150, .12, .8), 36.75, .2); add(fx, stab(110), 37.22, .9); add(fx, dishoom(.8), 37.22)
# ---------- drums: start on the first crunch, melt in the slow motion, stop dead on her own doubt
groove(5.7, 8.6, .8); groove(9.35, 12.2, .9); groove(13.62, 15.7, 1.); roll(16.0, 16.42, .6); groove(16.95, 18.85, 1.05); groove(20.8, 23.0, 1.1); groove(24.2, 25.25, 1.15); groove(27.2, 28.72, .45); groove(33.5, 34.95, .55); groove(35.65, 37.15, .9)
duck = 1 - .55 * np.minimum(1, np.convolve(np.abs(voice), np.ones(2400) / 2400, 'same') * 8); mix = voice * .85 + (fx * .62 + drums * .55) * duck; mix[int(28.8 * R):int(30.3 * R)] *= .0
rest = (fx * .62 + drums * .55) * duck; db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
for t, who, words, most in V: i, j = int(t * R), int((t + most) * R); print(f'{t:5.2f} {words:28s} voice over the fight: {db(voice[i:j] * .85) - db(rest[i:j]):5.1f} dB')
mix = np.tanh(mix * .95); sf.write(sys.argv[1], mix[:38 * R] / np.abs(mix).max() * .89, R)
