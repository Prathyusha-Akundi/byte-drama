"""Instruments for the background scores of The Hand. All synthesised here; no samples, no downloads. Every instrument returns a sound with a peak of 1."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../everyday-kurukshetra/engine'))
import numpy as np; from scipy.signal import butter, sosfilt, fftconvolve; from sound import R, band; from functools import lru_cache
rng = np.random.default_rng(11); pi = np.pi
secs = lambda d: np.arange(int(d * R)) / R
noise = lambda d: rng.normal(size=int(d * R))
one = lambda x: x / (np.abs(x).max() + 1e-9)
def low(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=R, output='sos'), x)
def high(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=R, output='sos'), x)
def midi(n): return dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[n[0]] + n.count('#') - n[1:].count('b') + 12 * (int(n[-1]) + 1)
def hz(n): return 440 * 2 ** ((midi(n) - 69) / 12)
def ph(f): return 2 * pi * np.cumsum(f) / R
def ends(d, a=.01, r=.04): t = secs(d); return np.minimum(1, t / a) * np.clip((d - t) / r, 0, 1)
def voices(f, d, amp, n, tune=(0,), late=.0):            # several players, a little out of tune and out of time; amp(k, t) = strength of overtone k
    t = secs(d); o = np.zeros(len(t))
    for c in tune:
        p = ph(f * 2 ** (c / 1200)) + rng.uniform(0, 6)
        for k in range(1, n + 1):
            if np.max(f) * k < 15000: o += amp(k, t) * np.sin(k * p + k * .3)
    return o

# ---------- melody
@lru_cache(None)
def brass(n, d, fat=1., scoop=1.2):
    t = secs(d); f = hz(n) * 2 ** (-scoop * np.exp(-t * 26) / 12) * (1 + .005 * np.sin(2 * pi * 5.6 * t) * np.clip((t - .16) * 6, 0, 1)); e = np.minimum(1, t / .028) * (.78 + .22 * np.exp(-t * 7)) * np.clip((d - t) / .05, 0, 1)
    return one(np.tanh(voices(f, d, lambda k, t: e ** (1 + .28 * k) / k ** .72, 15, (-7, 0, 6)) * .5 * fat))
@lru_cache(None)
def reed(n, d, slide=2.):                                # a loud double reed, sliding into each note
    t = secs(d); f = hz(n) * 2 ** (-slide * np.exp(-t * 20) / 12) * (1 + .011 * np.sin(2 * pi * 6.2 * t) * np.clip((t - .1) * 7, 0, 1)); e = ends(d, .012, .04); h = hz(n)
    return one(voices(f, d, lambda k, t: e * (np.exp(-((k * h - 1500) / 900) ** 2) + .55 * np.exp(-((k * h - 3100) / 700) ** 2) + .16 / k), 16, (-4, 5)))
@lru_cache(None)
def lead(n, d, came=None):                               # bright anime synth; came = the note it glides from
    t = secs(d); a, b = np.log2(hz(came or n)), np.log2(hz(n)); f = 2 ** (b + (a - b) * np.exp(-t * 60)) * (1 + .008 * np.sin(2 * pi * 6 * t) * np.clip((t - .14) * 6, 0, 1)); e = ends(d, .008, .05) * (.8 + .2 * np.exp(-t * 9))
    return one(np.tanh(voices(f, d, lambda k, t: e / k ** .85 * (1 if k % 2 else .7), 18, (-11, -4, 4, 11)) * .35))
@lru_cache(None)
def wah(n, d):                                           # muted trumpet: wah
    t = secs(d); h = hz(n); f = h * 2 ** (-.8 * np.exp(-t * 24) / 12) * (1 + .010 * np.sin(2 * pi * 5.4 * t) * np.clip((t - .12) * 6, 0, 1)); e = ends(d, .018, .05); c = 650 + 1500 * np.sin(pi * np.clip(t / max(d, .12), 0, 1)) ** 1.4
    return one(voices(f, d, lambda k, t: e * (np.exp(-((k * h - c) / 520) ** 2) + .12 / k), 16, (-3, 3)))
@lru_cache(None)
def pluck(n, d=.5, soft=1.): t = secs(d); return one(voices(np.full(len(t), hz(n)), d, lambda k, t: np.sin(k * .55) / k * np.exp(-t * (5 + 3.2 * k) * soft), 14, (0, 4)) * np.minimum(1, t / .002) * ends(d, .001, .05))
@lru_cache(None)
def xylo(n): t = secs(.45); f = hz(n); return one((np.sin(2 * pi * f * t) * np.exp(-t * 11) + .5 * np.sin(2 * pi * 3 * f * t) * np.exp(-t * 30) + .25 * np.sin(2 * pi * min(9.1 * f, 14000) * t) * np.exp(-t * 90)) * np.minimum(1, t / .001))
@lru_cache(None)
def soft(n, d): t = secs(d); f = hz(n) * (1 + .006 * np.sin(2 * pi * 4.8 * t) * np.clip((t - .35) * 2, 0, 1)); e = np.minimum(1, t / .22) * np.clip((d - t) / .45, 0, 1); return one(voices(f, d, lambda k, t: e * (1 if k % 2 else .35) / k ** 2, 7, (-3, 3)))
def strings(n, d): t = secs(d); e = ends(d, .05, .1); return one(low(voices(np.full(len(t), hz(n)), d, lambda k, t: e / k, 14, (-9, -3, 4, 10)), 4200))

# ---------- low end and chords
@lru_cache(None)
def bass(n, d): t = secs(d); return one(np.tanh(voices(np.full(len(t), hz(n)), d, lambda k, t: np.exp(-t * (1.5 + 1.1 * k)) / k ** .8, 9) * 1.4) * ends(d, .004, .03))
@lru_cache(None)
def guitar(n, d, mute=False):                            # power chord through a loud amplifier
    t = secs(d); h = hz(n); o = np.zeros(len(t))
    for take in range(2):
        x = sum(voices(np.full(len(t), h * r), d, lambda k, t: np.exp(-t * ((16 + 3 * k) if mute else (.9 + .12 * k))) / k, 11, (rng.uniform(-5, 5),)) for r in (1, 1.498, 2)); o += low(high(np.tanh(x * 3.2), 85), 4300, 4)
    return one(o * ends(d, .003, .025))
@lru_cache(None)
def tuba(n, d): t = secs(d); e = np.minimum(1, t / .022) * np.exp(-t * 2.2) * np.clip((d - t) / .05, 0, 1); return one(voices(hz(n) * 2 ** (-.7 * np.exp(-t * 30) / 12), d, lambda k, t: e ** (1 + .2 * k) / k ** 1.15, 9, (-3, 3)))
@lru_cache(None)
def bassoon(n, d): t = secs(d); h = hz(n); e = ends(d, .014, .035) * np.exp(-t * 1.5); return one(voices(h * 2 ** (-.4 * np.exp(-t * 30) / 12), d, lambda k, t: e * (np.exp(-((k * h - 480) / 230) ** 2) + .35 * np.exp(-((k * h - 1200) / 350) ** 2) + .1 / k), 16))

# ---------- drums
def _kick(): t = secs(.32); return one(np.tanh((np.sin(ph(47 + 150 * np.exp(-t * 34))) * np.exp(-t * 10) + .25 * high(noise(.32), 2500) * np.exp(-t * 180)) * 1.6))
def _snare(): t = secs(.26); return one((np.sin(ph(178 + 70 * np.exp(-t * 40))) * np.exp(-t * 22) * .9 + band(noise(.26), 1400, 9500) * np.exp(-t * 20) * .8))
def _hat(o=70): t = secs(.20); return one(high(noise(.20), 7500) * np.exp(-t * o))
def _crash(): t = secs(1.5); return one(band(noise(1.5), 3200, 14000) * np.exp(-t * 3.4))
def _clap(): t = secs(.22); return one(band(sum(np.where(t >= a, noise(.22) * np.exp(-(t - a) * k), 0) for a, k in ((0, 160), (.011, 160), (.023, 34))), 900, 3200))
def _dhum(): t = secs(.34); return one(np.tanh((np.sin(ph(74 + 42 * (1 - np.exp(-t * 10)) + 60 * np.exp(-t * 60))) * np.exp(-t * 9) + .5 * band(noise(.34), 300, 2200) * np.exp(-t * 60)) * 1.5))      # open skin, the pitch bends up
def _ta(): t = secs(.16); return one(sum(np.sin(2 * pi * f * t) * np.exp(-t * k) * g for f, k, g in ((395, 34, .8), (640, 42, 1), (905, 50, .6), (1410, 70, .35))) + .9 * band(noise(.16), 1800, 7500) * np.exp(-t * 85))      # rim: sharp and ringing
def _taiko(): t = secs(.7); return one(np.tanh((np.sin(ph(62 + 55 * np.exp(-t * 22))) * np.exp(-t * 6) + .4 * band(noise(.7), 200, 1800) * np.exp(-t * 40)) * 1.5))
def _shake(): t = secs(.07); return one(high(noise(.07), 5500) * np.sin(pi * t / .07) ** 2)
def _wood(f): t = secs(.10); return one((np.sin(2 * pi * f * t) + .4 * np.sin(2 * pi * f * 2.42 * t)) * np.exp(-t * 55) * np.minimum(1, t / .001))
def _cow(): t = secs(.28); return one(band(np.sign(np.sin(2 * pi * 562 * t)) + np.sign(np.sin(2 * pi * 845 * t)), 500, 5000) * (np.exp(-t * 16) + .6 * np.exp(-t * 60)))
def _urumi(): t = secs(.42); f = 82 + 78 * np.clip(t / .3, 0, 1) ** 1.6; return one(low(np.tanh(voices(f, .42, lambda k, t: 1 / k, 8) * 2) * (1 + .5 * np.sin(2 * pi * 31 * t)), 900) * np.sin(pi * np.clip(t / .42, 0, 1)) ** .7)      # the growling drum
def _tom(f): t = secs(.36); return one(np.sin(ph(f * (1 + .7 * np.exp(-t * 26)))) * np.exp(-t * 10) + .2 * band(noise(.36), 400, 3000) * np.exp(-t * 60))
D = dict(kick=_kick(), snare=_snare(), hat=_hat(), open=_hat(16), crash=_crash(), clap=_clap(), dhum=_dhum(), ta=_ta(), taiko=_taiko(), shake=_shake(), wood=_wood(1150), wood2=_wood(820), cow=_cow(), urumi=_urumi(), tom1=_tom(165), tom2=_tom(122), tom3=_tom(88))

# ---------- jokes
def slide(a, b, d, bend=1.): t = secs(d); u = (t / d) ** bend; f = a * (b / a) ** u * (1 + .018 * np.sin(2 * pi * 7 * t)); return one((np.sin(ph(f)) + .12 * np.sin(2 * ph(f))) * ends(d, .03, .06) + .03 * band(noise(d), 1200, 5000) * ends(d, .03, .06))      # slide whistle
def boing(d=.5): t = secs(d); return one(np.sin(ph(190 + 110 * np.exp(-t * 5) * np.sin(2 * pi * 13 * t) + 60 * t)) * np.exp(-t * 6) + .4 * np.sin(2 * ph(190 + 110 * np.exp(-t * 5) * np.sin(2 * pi * 13 * t) + 60 * t)) * np.exp(-t * 9))
def rattle(d=.7): o = np.zeros(int(d * R)); c = _wood(2100) * .7; [o.__setitem__(slice(i, i + len(c[:len(o) - i])), o[i:i + len(c)] + c[:len(o) - i] * np.exp(-i / R * 4)) for i in range(0, len(o) - 400, int(.033 * R))]; return one(o)
def fiu(): t = secs(.55); f = np.interp(t, [0, .10, .24, .30, .42, .55], [1500, 2550, 2450, 1700, 2850, 2500]); return one((np.sin(ph(f)) + .05 * noise(.55)) * ends(.55, .02, .08) * (1 - .9 * np.exp(-((t - .27) / .02) ** 2)))      # a two-finger whistle from the crowd
_ir = (lambda t: low(noise(.9) * np.exp(-t * 6.5), 5200))(secs(.9)); _ir[:int(.012 * R)] = 0; _ir /= np.sqrt(np.sum(_ir ** 2))
def room(x, wet=.2): return x + wet * fftconvolve(x, _ir)[:len(x)]
