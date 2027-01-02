"""The masala score for The Hand, played by the recordings ElevenLabs made on 1 January 2027 from a description of score A in scores.py (its audio input failed every time).
It plays straight through: no cuts between scenes, only softer under the voices. masala_live_before_continuous.py is the version that stopped and started.
music/fight.mp3: 154 bpm, bar = 1.5584 s from 0.00; drums alone in bars 0-5, full band from bar 6, a rise into bar 16, biggest in bars 16-23, ends on bar 24. music/sneaky.mp3: the same bars, in D, moved up to E to sit with the fight.
python masala_live.py OUT.wav      (only the music)"""
import os, subprocess, sys; import numpy as np, soundfile as sf; from scipy.signal import resample_poly, fftconvolve; from fight_sounds import R, band; from timeline import TOTAL
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../everyday-kurukshetra/episodes/the-hand/music'); N = int(50 * R); BEAT = 60 / 154; BAR = 4 * BEAT; dice = np.random.default_rng(4)
def filt(x, f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-', '-af', f, '-f', 'f32le', '-ar', str(R), '-ac', '1', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
def load(n): x, r = sf.read(f'{DIR}/{n}.mp3'); x = x.mean(1) if x.ndim > 1 else x; return resample_poly(x, R, r)
def semis(x, k): r = 2 ** (k / 12); return filt(x, f'asetrate={int(R * r)},aresample={R},atempo={1 / r:.5f}')
rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9
fight, sneaky, violin = load('fight'), semis(load('sneaky'), 2), load('violin'); fight = fight / rms(fight[int(26 * R):int(36 * R)]) * .30; sneaky = sneaky / rms(sneaky) * .085; violin = violin / rms(violin) * .055
hits = {k: (lambda x: x / np.abs(x).max())(semis(load(n), k)) for n, k in (('hit1', -7), ('hit3', -2), ('hit1', 0))}      # brass and drum together on E, A and B
rolls = [(lambda x: x / np.abs(x).max())(load(n)[:int(d * R)]) for n, d in (('roll1', 1.33), ('roll2', 1.07))]
whistles = [(lambda x: x / np.abs(x).max())(load(n)) for n in ('whistle3', 'whistle1')]
_t = np.arange(int(.9 * R)) / R; _ir = band(dice.normal(size=len(_t)) * np.exp(-_t * 7), 150, 4800); _ir[:int(.012 * R)] = 0; _ir /= np.sqrt(np.sum(_ir ** 2))
out = np.zeros(N); stops = []
def edge(x, a, r): t = np.arange(len(x)) / R; return x * np.clip(t / a, 0, 1) * np.clip((len(x) / R - t) / r, 0, 1)
def put(x, t, g=1.):
    i = int(t * R); out[i:i + len(x)] += x[:N - i] * g
def play(x, t1, t2, bar, beats=None, g=1., a=.003, r=.06):      # put bar number `bar` at t1 and stop at t2. beats: how many must fit in between, so the next beat lands on t2
    n = (beats * BEAT) if beats else t2 - t1 + r; y = x[int(bar * BAR * R):int((bar * BAR + n + .25) * R)]; k = n / (t2 - t1) if beats else 1.
    if abs(k - 1) > .004: y = filt(y, f'atempo={k:.5f}')
    put(edge(y[:int((t2 - t1 + r * .5) * R)], a, r), t1, g)
def low_part(a, b, bar, g=1.): play(sneaky, a, b, bar, g=g, r=.12)
def roll(a, b, g=.34, which=0):  # g .34 is the usual; scaled here because the recordings are short taps
    g *= 1.9                         # ends just before b, where the blow is; grows all the way
    x = rolls[which]; n = int((b - a) * R); y = x[-n:] if n < len(x) else x; u = np.arange(len(y)) / len(y); put(edge(y * (.18 + .82 * u ** 1.6), .01, .012), b - len(y) / R, g)
def hit(t, g=1., k=-7, d=.62): put(edge(hits[k][:int(d * R)], .001, d * .6), t, g * .50)
def stab(root=110): k = {98: -7, 110: -7, 131: -2, 165: 0}.get(root, -7); return edge(hits[k][:int(.42 * R)], .001, .28) * .62      # the real brass, for the zooms
def slowing(a, b, bar):                                  # the band winds down like a record being stopped by hand, while she leans back
    n = int((b - a) * R); u = np.arange(n) / n; speed = np.interp(u, [0, .18, .6, 1], [1., .62, .36, .22]); p = bar * BAR * R + np.cumsum(speed); put(edge(np.interp(p, np.arange(len(fight)), fight) * np.interp(u, [0, .2, 1], [1, .75, .45]), .004, .10), a)
# ---------- one performance, never cut. It starts on the first blow and uses the band's biggest bars (16 to 23) from there on, because the tune is 6 dB fainter in bars 6 to 14. masala_live_v10.py started at 0:00 with those.
# LONG is fight.mp3 up to beat 96, then bars 16-23 again, then bars 16 to the end: beat 96 and beat 128 are both bar 16 coming round again.
def split(x):                                            # the tune (what rings on) and the drums (what strikes), so each can be set by itself
    from scipy.signal import stft, istft; from scipy.ndimage import median_filter
    f, t, Z = stft(x, R, nperseg=4096, noverlap=3072); A = np.abs(Z); H, Q = median_filter(A, (1, 25)), median_filter(A, (25, 1)); k = H ** 2 / (H ** 2 + Q ** 2 + 1e-12); k[f < 150] = 0; y = istft(Z * k, R, nperseg=4096, noverlap=3072)[1]; y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]; return np.stack([y, x - y])
def joined(x):
    b = lambda n: int(n * BEAT * R); q = int(.010 * R); up = np.linspace(0, 1, q); o = x[:, :b(96)].copy()
    for end in (96, 100.5): y = x[:, b(64) - q:b(end)].copy(); o[:, -q:] = o[:, -q:] * (1 - up) + y[:, :q] * up; o = np.concatenate([o, y[:, q:]], 1)
    return o
LONG = joined(split(fight)); TUNE = 1.5                  # the tune is lifted 3.5 dB over the drums
MAP = (((2.12, 62), (2.97, 64), (5.30, 70), (9.32, 80), (13.70, 91), (17.0, 100), (20.94, 110), (25.10, 120), (32.0, 137.7)),      # the plane hits: drums. Her eyes open: the whole band. Then a beat on every blow
       ((33.92, 64), (38.88, 77), (41.28, 83), (42.49, 86), (46.57, 96), (48.2, 100)))
LEVEL = ((0, 1), (11.8, 1), (12.2, .9), (13.6, .9), (13.70, 1), (22.3, 1), (22.7, .92), (24.1, .92), (25.1, 1.05), (27.15, 1.1), (27.35, .46), (28.2, .46), (28.6, .62), (28.9, .62), (30.2, .40), (31.3, .16), (31.72, 0), (33.90, 0), (33.92, .9), (35.5, 1), (41.28, 1.05), (44.4, 1.05), (45.0, .72), (46.1, .72), (46.5, 1.05), (48, 1.05))
MUFFLE = ((0, 0), (11.95, 0), (12.25, .7), (13.50, .7), (13.69, 0), (27.16, 0), (27.32, 1), (28.30, 1), (28.50, .35), (28.95, .35), (29.6, .9), (31.7, 1), (31.8, 0), (48, 0))      # 1: heard through a wall. Her slow lean, her raised palm, and the friend
def warp(x, points):                                     # stretch x (tune, drums) so that each beat lands at its time: overlapping 40 ms slices, each slid up to 9 ms to join smoothly
    from scipy.interpolate import PchipInterpolator; t, b = np.array(points).T; f = PchipInterpolator(t, b * BEAT * R); w = int(.040 * R) // 2 * 2; h = w // 2; seek = int(.009 * R); win = .5 - .5 * np.cos(2 * np.pi * np.arange(w) / w); n = int((t[-1] - t[0]) * R); o = np.zeros((2, n + w)); x = np.pad(x, ((0, 0), (w, 3 * w + int(3 * R)))); s = x.sum(0); last = None
    for k in range(0, n, h):
        want = int(f(t[0] + k / R)) + w - h
        if last is not None: nat = s[last + h:last + h + w]; zone = s[max(0, want - seek):want + seek + w]; c = np.correlate(zone, nat, 'valid') / (np.sqrt(np.convolve(zone ** 2, np.ones(w), 'valid')) + 1e-6); want = max(0, want - seek) + int(np.argmax(c))
        o[:, k:k + w] += x[:, want:want + w] * win; last = want
    return t[0], o[:, h:n]
def curve(points): t, v = np.array(points).T; return np.interp(np.arange(N) / R, t, v)
def zero_phase(x, lo, hi=None): from scipy.signal import butter, sosfiltfilt; return sosfiltfilt(butter(2, [lo, hi] if hi else lo, 'band' if hi else 'low', fs=R, output='sos'), x)
def talking(spans):                                      # 1 while someone speaks: eases down before the word and back up after it
    a = np.zeros(N); k = np.arange(N) / R
    for t1, t2, much in spans: a = np.maximum(a, much * np.interp(k, [t1 - .18, t1 + .02, t2 - .02, t2 + .32], [0, 1, 1, 0]))
    return a * a * (3 - 2 * a)
def score(spans=()):
    global out; parts = np.zeros((2, N)); a = talking(spans)
    for points in MAP: t0, y = warp(LONG if t0_first(points) else split(fight), points); i = int(t0 * R); n = min(y.shape[1], N - i); parts[:, i:i + n] += np.stack([edge(v, .002, .05) for v in y])[:, :n]
    tune, drum = parts; tune = tune * TUNE * (1 - DUCK[0] * a); drum = drum * (1 - DUCK[1] * a); out = tune + drum
    talk = zero_phase(out, 1000, 4000); out = out - talk * DUCK[2] * a                                                  # room for the consonants, without thinning the whole tune
    m = curve(MUFFLE); out = (out * (1 - m) + zero_phase(out, 620) * 1.25 * m) * curve(LEVEL); out = .62 * out + .38 * np.tanh(out * 3.2) / 1.9      # squeezed a little, for punch
    for t, g, k in ((2.12, 1.15, -7), (2.97, 1., -7), (5.30, .75, -7), (9.32, .75, -7), (13.70, .85, -7), (17.0, 1., -7), (20.94, .95, -7), (25.10, 1., -7), (33.92, .55, -7), (38.88, .6, -7), (41.28, .7, -7), (42.49, .85, -2), (46.57, 1., -7)): hit(t, g, k)
    put(edge(violin[:int(2.55 * R)], .25, .25), 29.12); put(whistles[0], 40.98, .15); put(whistles[1], 46.72, .10); hit(47.30, .5, -2, .16); hit(47.42, .95, -7, .36)
    i, j = int(31.72 * R), int(33.88 * R); out[i:j] = 0; return np.tanh(out * 1.05)[:int(TOTAL * R)]
t0_first = lambda points: points[0][0] < 10
DUCK = (.53, .66, .45)                                   # how far the tune, the drums and the 1 to 4 kHz band step back under a voice
if __name__ == '__main__':
    x = score(); sf.write(sys.argv[1], x / np.abs(x).max() * .85, R); print(' '.join(f'{t}:{20 * np.log10(rms(x[int(t * R):int((t + 1) * R)])):.0f}' for t in range(47)))
