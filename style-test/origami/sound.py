"""Room, keys, ring, her "Of course!" and paper folding. Times come from the poses in animate.py."""
import re, subprocess, numpy as np
from pathlib import Path
from scipy.signal import butter, sosfilt
import soundfile as sf
HERE = Path(__file__).parent; SR, D, FPS = 48000, 5.0, 12; n = int(SR * D); rng = np.random.default_rng(5)
src = (HERE / 'animate.py').read_text(); RING, SAY, CREASE, FOLD, DROP = map(int, re.search(r'RING, SAY, CREASE, FOLD, DROP = ([\d, ]+\d)', src)[1].split(','))
band = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
q = lambda s: np.arange(int(s * SR)) / SR
x = band(rng.standard_normal(n), 60, 500) * .012
def put(pose, s, g): i = int(pose / FPS * SR); s = s[:n - i]; x[i:i + len(s)] += g * s
for i in range(9):                                                            # keys
    t = q(.05); put(i + .15 * rng.random(), band(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 130) + .5 * np.sin(6.283 * 210 * t) * np.exp(-t * 90), .10 + .05 * rng.random())
for k in range(5):                                                            # ring, until she picks it up
    f = [659, 784, 988, 784, 659][k]; t = q(.4); put(RING + k * 1.3, np.exp(-t * 12) * (np.sin(6.283 * f * t) + .3 * np.exp(-t * 30) * np.sin(6.283 * f * 3.9 * t)), .16)
t = q(.5); put(RING, np.minimum(1, np.minimum(t / .03, (.5 - t) / .05)) * band(np.sign(np.sin(6.283 * 155 * t)), 120, 900), .05)
def rustle(pose, s, g, lo=1200, hi=7000, grain=60):
    t = q(s); steps = np.repeat(rng.random(int(s * grain) + 2) ** 3, SR // grain)[:len(t)]
    put(pose, band(rng.standard_normal(len(t)), lo, hi) * np.convolve(steps, np.ones(200) / 200, 'same') * np.sin(np.pi * t / s) ** .7, g)
rustle(12, .5, .10); rustle(DROP + 4, .7, .10)                                # sleeve and phone
v, sr = sf.read(HERE / 'of_course.wav'); assert sr == SR; put(SAY, v / np.abs(v).max(), .62)
rustle(CREASE - 1, .28, .20, 2500, 9000, 140)                                 # the crease is pressed in
rustle(FOLD, .55, .30, 900, 7000, 90)                                         # the shoulder folds
t = q(.2); put(FOLD + 5, np.exp(-t * 40) * (np.sin(6.283 * 150 * t) + .6 * band(rng.standard_normal(len(t)), 700, 5000)), .20)
rustle(DROP, .8, .13, 700, 4000, 40)                                          # the smile goes, the head bows
t = q(.12); put(DROP + 11.5, np.exp(-t * 50) * (np.sin(6.283 * 180 * t) + .3 * band(rng.standard_normal(len(t)), 900, 5000)), .16)   # phone down
x = np.tanh(x * 2.2) / 2.2; x[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR)); sf.write(HERE / 'out/origami.wav', np.stack([x, x], 1) * .8, SR)
