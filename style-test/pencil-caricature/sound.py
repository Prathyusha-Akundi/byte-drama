"""Sound for the clip, all synthesised: typing, ring and buzz on wood, a sigh, the pick-up, and a muffled caller with no words. Times match T in main.js."""
import numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import butter, sosfilt
SR, D = 48000, 10.0; n = int(SR * D); rng = np.random.default_rng(4); x = np.zeros(n)
band = lambda s, a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), s)
sec = lambda d: np.arange(int(d * SR)) / SR
def put(at, s, g): i = int(at * SR); s = s[:n - i]; x[i:i + len(s)] += g * s
noise = lambda d: rng.standard_normal(int(d * SR))
x += band(rng.standard_normal(n), 60, 420) * .010                                      # quiet room
at = .05
while at < 2.3:                                                                        # tired typing, uneven
    q = sec(.06); put(at, band(noise(.06), 900, 5200) * np.exp(-q * 95) + .5 * np.sin(2 * np.pi * 185 * q) * np.exp(-q * 70), .15 * rng.uniform(.6, 1)); at += rng.choice([.1, .13, .17, .31])
for a, b in ((2.3, 3.45), (3.95, 4.95)):                                               # ring
    for k, u in enumerate(np.arange(a, b - .1, .13)):
        f = [659, 784, 988, 784, 659, 988, 1175, 988][k % 8]; q = sec(.5); put(u, np.exp(-q * 11) * (np.sin(2 * np.pi * f * q) + .3 * np.exp(-q * 30) * np.sin(2 * np.pi * f * 3.9 * q)), .13)
    e = min(b, 4.45); q = sec(e - a); put(a, np.minimum(1, np.minimum(q / .03, (e - a - q) / .05)) * band(np.sign(np.sin(2 * np.pi * 155 * q)) + .3 * rng.standard_normal(len(q)), 120, 900), .05)
def breath(at, d, lo, hi, g): q = sec(d) / d; put(at, band(noise(d), lo, hi) * np.sin(np.pi * q ** .7) ** 1.5, g)
breath(3.55, .3, 900, 4200, .05); breath(3.85, .6, 350, 2100, .13); breath(5.55, .45, 900, 4500, .08)   # sigh, then the breath before the smile
q = sec(.09); put(4.45, band(noise(.09), 400, 2500) * np.exp(-q * 50) + np.sin(2 * np.pi * 140 * q) * np.exp(-q * 45), .22); breath(4.5, .8, 700, 3800, .035)   # lifts off the desk, sleeve
q = sec(.08); put(4.95, np.sin(2 * np.pi * 880 * q) * np.exp(-q * 45), .1)              # answers
at = 6.2                                                                               # muffled caller: made-up syllables
while at < 9.75:
    if 7.25 < at < 7.5 or 8.5 < at < 8.75: at += .12; continue
    d = rng.uniform(.09, .19); q = sec(d); f = 205 * rng.uniform(.85, 1.3) * (1 - .12 * q / d); s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * q / d); c = rng.uniform(420, 1100)
    put(at, band(s, c * .8, c * 1.3) + .3 * band(s, 1500, 2400), .10); at += d + rng.uniform(.01, .06)
x *= np.minimum(1, (D - np.arange(n) / SR) / .15)
sf.write(Path(__file__).parent / "out/mix.wav", np.stack([x, x], 1) * .7, SR)
