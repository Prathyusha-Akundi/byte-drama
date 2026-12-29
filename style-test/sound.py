"""The clip's sound, the same for every version: phone ring and buzz on wood, quiet room. Paper also gets its tape, flutter and landing; the cel version a faint tape hiss."""
import sys, numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import butter, sosfilt
SR, D = 48000, 3.0; n = int(SR * D); t = np.arange(n) / SR; rng = np.random.default_rng(4); out = Path(__file__).parent / "out"
band = lambda x, a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def put(buf, at, x, g): i = int(at * SR); x = x[:n - i]; buf[i:i + len(x)] += g * x
room = band(rng.standard_normal(n), 60, 500) * .012
ring = np.zeros(n)
for a, b in ((0, 1.05), (1.95, 3.0)):
    for k, at in enumerate(np.arange(a, b - .1, .13)):          # a soft marimba-like ringtone
        f = [659, 784, 988, 784, 659, 988, 1175, 988][k % 8]; q = np.arange(int(.5 * SR)) / SR
        put(ring, at, np.exp(-q * 11) * (np.sin(2 * np.pi * f * q) + .3 * np.exp(-q * 30) * np.sin(2 * np.pi * f * 3.9 * q)), .16)
    q = np.arange(int((b - a) * SR)) / SR; e = np.minimum(1, np.minimum(q / .03, (b - a - q) / .05))
    put(ring, a, e * band(np.sign(np.sin(2 * np.pi * 155 * q)) + .3 * rng.standard_normal(len(q)), 120, 900), .05)
for style in ("threejs", "impasto", "paper-popup", "cel-anime-80s"):
    x = room + ring
    if style == "paper-popup":
        q = np.arange(int(.35 * SR)) / SR
        put(x, 1.1, band(rng.standard_normal(len(q)), 1800, 8000) * np.exp(-q * 28), .5)                                    # tape lets go
        put(x, 1.56, band(rng.standard_normal(len(q)), 900, 4000) * np.exp(-q * 7) * (.5 + .5 * np.sin(2 * np.pi * 17 * q)), .16)  # flutter
        put(x, 1.92, np.exp(-q * 45) * (np.sin(2 * np.pi * 190 * q) + band(rng.standard_normal(len(q)), 700, 5000)), .4)     # lands
    if style == "impasto":
        q = np.arange(int(.6 * SR)) / SR; put(x, 1.12, band(rng.standard_normal(len(q)), 1200, 5200) * np.sin(np.pi * q / .6) ** 2 * (.6 + .4 * np.sin(2 * np.pi * 31 * q)), .12)  # knife scrape
    if style == "cel-anime-80s": x = x + band(rng.standard_normal(n), 2500, 9000) * .006 + .002 * np.sin(2 * np.pi * 100 * t)
    sf.write(out / f"{style}.wav", np.stack([x, x], 1) * .6, SR)
