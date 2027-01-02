"""The fight sounds and scratch voices, shared by the previs sound scripts from previs 2 on."""
import os, sys, subprocess, tempfile; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{HERE}/../../everyday-kurukshetra/engine')
import numpy as np, soundfile as sf
from sound import R, secs, noise, band, add, bell, whoosh, thump
from scipy.signal import resample_poly, butter, sosfilt
N = int(50 * R); voice, fx, drums = np.zeros(N), np.zeros(N), np.zeros(N); rng = np.random.default_rng(5)
WHO = dict(her='Tara (English (India))', aunty='Geeta', aunty2='Vani', friend='Soumya', man='Rishi (English (India))', man2='Aman (English (India))', colleague='Piya')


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

def attack(fold, launch, hit, big=1., end='crunch'):     # folds, shines, flies, hits
    for i in range(3): add(fx, snap(), fold + i * .09, .7)
    add(fx, shing(), fold + .30, .42); add(fx, jet(hit - launch), launch, 1.0)
    if big: add(fx, dishoom(big), hit, 1.)
    if end: add(fx, crunch(), hit + .03, .55)
def gulp(): x = secs(.20); f = 420 * np.exp(-x * 11) + 90; return low(np.sin(2 * np.pi * np.cumsum(f) / R) * np.minimum(1, x / .012) * np.exp(-x * 13), 1400) * 1.5
def sweep(d): return whoosh(d, 350, 3600)                # the camera itself moving fast
def higher(x, k): return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)
