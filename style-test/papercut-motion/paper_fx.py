"""Recorded-sounding paper and air for The Hand, in place of the filtered noise in fight_sounds.py. Made with ElevenLabs sound effects v3 on 1 January 2027 (flow "The Hand paper sounds"),
kept in episodes/the-hand/paper_sounds/. Import this after fight_sounds: it takes over jet, sweep, swish, crunch and snap, there and here, and softens the hiss inside the punch."""
import os; import numpy as np, soundfile as sf, fight_sounds as fs; from scipy.signal import butter, sosfiltfilt, resample_poly
from fight_sounds import R, secs, add, band, low
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../everyday-kurukshetra/episodes/the-hand/paper_sounds'); dice = np.random.default_rng(8); turn = {}
def cut(x, lo, hi): return sosfiltfilt(butter(2, [lo, hi], 'band', fs=R, output='sos'), x)
def loud(x, w=.03): n = int(w * R); return np.sqrt(np.convolve(x ** 2, np.ones(n) / n, 'same'))
def clip(name, lo=120, hi=9000):
    x, r = sf.read(f'{DIR}/{name}.mp3'); x = x.mean(1) if x.ndim > 1 else x; return cut(resample_poly(x, R, r), lo, hi)
BANK = dict(plane=[clip(f'plane{i}', 250, 6500) for i in (1, 2, 3, 4)], crumple=[clip(f'crumple{i}', 200, 8000) for i in (1, 2, 3, 4)], arm=[clip(f'arm{i}', 220, 6000) for i in (1, 2, 3)], air=[clip(f'air{i}', 90, 4000) for i in (1, 2, 3)],
            crease=[clip(n, 300, 7000) for n in ('grab2', 'fold1', 'grab1', 'fold3')], smack=[clip(f'smack{i}', 200, 7500) for i in (1, 2)], drop=[clip(f'drop{i}', 200, 7000) for i in (3, 1, 2)], grab=[clip('grab2', 200, 7500)])
def nxt(kind): turn[kind] = turn.get(kind, -1) + 1; return BANK[kind][turn[kind] % len(BANK[kind])]      # a different recording each time
def pitch(x, k): return np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x)                          # k > 1: higher and shorter
def edges(x, a=.004, r=.03): t = np.arange(len(x)) / R; d = len(x) / R; return x * np.minimum(1, t / a) * np.clip((d - t) / r, 0, 1)
def level(x, g): return x / (loud(x).max() + 1e-9) * g
def piece(x, a, b): a, b = int(a), int(b); y = np.zeros(b - a); i, j = max(0, a), min(len(x), b); y[i - a:j - a] = x[i:j]; return y

JET, SWEEP, SWISH, CRUNCH, SNAP = .30, .20, .15, .30, .16      # how loud each one is; the old noise was about 1.0, .5, .5, .6 and .5
def jet(d):                                              # a paper plane coming at her: it swells and is loudest as it arrives
    x = nxt('plane'); k = np.clip(.42 / d, .75, 1.7) * dice.uniform(.95, 1.06); x = pitch(x, k); p = int(np.argmax(loud(x))); n = int(d * R); u = np.arange(n) / n
    return edges(level(piece(x, p - n + .02 * R, p + .02 * R) * (.15 + .85 * u ** 1.5), JET), .02, .02)
def sweep(d):                                            # the camera moving fast: lower and rounder than a plane
    a, b = nxt('plane'), nxt('air'); o = np.zeros(int(d * R)); m = len(o) // 2
    for x, k, g in ((a, np.clip(.45 / d, .5, 1.1) * .72, 1.), (b, np.clip(.35 / d, .5, 1.6), .5)): x = pitch(x, k); p = int(np.argmax(loud(x))); o += level(piece(x, p - m, p - m + len(o)), g)
    return level(o * np.sin(np.pi * np.arange(len(o)) / len(o)) ** .7, SWEEP)
def swish(d=.16): x = nxt('arm'); p = int(np.argmax(loud(x))); n = int((d + .08) * R); return edges(level(piece(x, p - n * .45, p + n * .55), SWISH), .015, .05)
def crunch(d=.34):                                       # a sheet crushed in the hand: starts on a crackle, so it lands on time
    x = pitch(nxt('crumple'), dice.uniform(.94, 1.07) * np.clip(.5 / d, 1, 1.25)); e = loud(x, .008); n = int((d + .16) * R); s = np.where(e[:max(1, len(x) - n)] > .45 * e.max())[0]; s = s[dice.integers(len(s))] if len(s) else int(np.argmax(e)); y = piece(x, s - .006 * R, s - .006 * R + n); return edges(y / (loud(y).max() + 1e-9) * CRUNCH, .003, .12)
def snap(): x = nxt('crease'); p = int(np.argmax(loud(x, .008))); return edges(level(piece(x, p - .03 * R, p + .07 * R), SNAP), .012, .04)
def smack(): x = nxt('smack'); p = int(np.argmax(loud(x, .008))); return edges(level(piece(x, p - .02 * R, p + .16 * R), .45), .004, .08)
def grab(): x = nxt('grab'); p = int(np.argmax(loud(x, .008))); return edges(level(piece(x, p - .02 * R, p + .15 * R), .34), .006, .08)
def drop(): x = pitch(nxt('drop'), dice.uniform(.9, 1.12)); p = int(np.argmax(loud(x, .008))); return edges(level(piece(x, p - .01 * R, p + .25 * R), .10), .004, .08)
def wipe(d=.46): x = pitch(nxt('arm'), .5); p = int(np.argmax(loud(x))); n = int(d * R); return level(piece(x, p - n * .4, p + n * .6) * np.sin(np.pi * np.arange(n) / n), .09)
def dishoom(big=1.):                                     # the same film punch, with far less hiss in it
    x = secs(.55); f = 46 + 95 * np.exp(-x * 17); body = np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-x * 7); noise_ = dice.normal(size=len(x)); hit = np.tanh((body * 1.5 + band(noise_, 500, 3200) * np.exp(-x * 48) * 1.3 + band(noise_, 250, 1100) * np.exp(-x * 19) * .6) * 1.4)
    o = np.zeros(int(1.1 * R)); [add(o, hit, d, g) for d, g in ((0, 1), (.10, .26), (.20, .10))]; return o * big * .85
OLD = dict(jet=fs.jet, sweep=fs.sweep, swish=fs.swish, crunch=fs.crunch, snap=fs.snap, dishoom=fs.dishoom)
for n_, f_ in dict(jet=jet, sweep=sweep, swish=swish, crunch=crunch, snap=snap, dishoom=dishoom).items(): setattr(fs, n_, f_)      # so that fs.attack uses them too
