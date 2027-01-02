"""Three background scores for The Hand, in A minor to fit the brass hits. Each band plays the same story: sneaky under a remark, a rise before the blow, loud after it.
A masala: fast six-eight frame drums, brass, a loud reed.   B anime: fast rock, guitars, a bright hero tune.   C funny: tiptoe bassoon, tuba and muted trumpet that burst into masala drums.
python scores.py OUT.wav A      (only the music)"""
import sys, zlib; from band import *; from timeline import START, TOTAL
N = int(50 * R)

class Band:
    def __init__(s): s.up = 1.; s.bus = {k: np.zeros(N) for k in ('drums', 'low', 'mid', 'tune')}; s.cut = []
    def put(s, bus, x, t, g=1.):
        i = int(t * R); g *= s.up
        if 0 <= i < N: s.bus[bus][i:i + len(x)] += x[:N - i] * g
    def d(s, name, t, g=1.): s.put('drums', D[name], t, g * rng.uniform(.9, 1.06))
    def grid(s, a, b, steps):                            # yields (bar, step, time) from a until just before b
        i = 0
        while a + i * s.step < b - .02: yield i // steps, i % steps, a + i * s.step; i += 1
    def line(s, play, notes, a, b, g=1., bus='tune', gate=.92):      # notes: (step, length, name); stops at b
        for st, ln, n in notes:
            t = a + st * s.step
            if t < b - .03: s.put(bus, play(n, round(min(ln * s.step * gate, b - t), 3)), t, g)
    def rise(s, a, b, drum=('ta', 'dhum'), g=.8):        # a roll that gets faster and louder
        t, i = a, 0
        while t < b - .01: u = (t - a) / (b - a); s.d(drum[i % 3 == 0], t, g * (.25 + .75 * u)); t += max(.045, .11 - .065 * u); i += 1
    def stop(s, t, t2): s.cut.append((t, t2))
    def out(s, gains):
        m = np.zeros(N)
        for k, x in s.bus.items(): y = x if k == 'drums' else low(x, 6500); m += room(y, dict(drums=.14, low=.04, mid=.20, tune=.24)[k]) * gains[k]
        for a, b in s.cut: i, j, q = int(a * R), int(b * R), int(.025 * R); m[i - q:i] *= np.linspace(1, 0, q); m[i:j] = 0      # dead stops, no ringing on
        m = np.tanh(m * 1.1); return m[:int(TOTAL * R)]

class Masala(Band):
    step = 60 / 154 / 3; GAINS = dict(drums=.50, low=.34, mid=.20, tune=.30)
    TUNE = [[(0, 2, 'A4'), (2, 1, 'A4'), (3, 2, 'C5'), (5, 1, 'A4'), (6, 2, 'D5'), (8, 1, 'C5'), (9, 1, 'A4'), (10, 2, 'G4')], [(0, 2, 'E5'), (2, 1, 'E5'), (3, 2, 'D5'), (5, 1, 'C5'), (6, 1, 'D5'), (7, 1, 'C5'), (8, 1, 'A4'), (9, 3, 'A4')],
            [(0, 1, 'A4'), (1, 1, 'C5'), (2, 1, 'D5'), (3, 3, 'E5'), (6, 1, 'G5'), (7, 1, 'E5'), (8, 1, 'D5'), (9, 3, 'E5')], [(0, 3, 'A5'), (3, 2, 'G5'), (5, 1, 'E5'), (6, 2, 'D5'), (8, 1, 'C5'), (9, 3, 'A4')]]
    HERO = [3, 2, 1, 3, 1]
    def beat(s, a, b, g=1., busy=True):
        for bar_, k, t in s.grid(a, b, 12):
            last = b - t < 3.2 * s.step
            if k in (0, 3, 6, 8, 9): s.d('dhum', t, g * (1. if k in (0, 6) else .72))
            if k in (2, 4, 5, 7, 10, 11): s.d('ta', t, g * (.62 if k in (2, 5, 11) else .36))
            if k % 3 == 0: s.d('kick', t, g * .55)
            if k in (3, 9): s.d('clap', t, g * .8)
            if busy: s.d('shake', t, g * (.30 if k % 3 == 0 else .18))
            if last: s.d('ta', t, g * .5); s.d('ta', t + s.step / 2, g * .6)      # a quick roll into the next moment
    def bassline(s, a, b, root='A', g=1.):
        for bar_, k, t in s.grid(a, b, 12):
            n = {0: 'A1', 3: 'A2', 6: 'G1' if bar_ % 2 else 'A1', 8: 'G2' if bar_ % 2 else 'A2', 9: 'E1' if bar_ % 2 else 'C2', 11: 'G1'}.get(k)
            if n: s.put('low', bass(n, round(s.step * 1.7, 3)), t, g)
    def light(s, a, b, i=0):
        for bar_, k, t in s.grid(a, b, 12):
            if k % 3 == 0: s.d('ta', t, .16); s.put('low', bass('A1', .16), t, .42 if k in (0, 6) else .0)
            if k % 3 == 2: s.d('shake', t, .22)
            n = [{2: 'A3', 3: 'C4', 5: 'A3', 9: 'G3', 11: 'E3'}, {0: 'E4', 2: 'D4', 3: 'C4', 6: 'A3', 8: 'C4'}][i % 2].get(k)
            if n: s.put('mid', pluck(n, .3, 1.5), t, .8)
    def full(s, a, b, i=0, g=1., fight=False):
        s.beat(a, b, g); s.bassline(a, b, g=g)
        for bar_ in range(int((b - a) / (12 * s.step)) + 1):
            o = a + bar_ * 12 * s.step; tune = s.TUNE[(i + bar_) % 4]; s.line(brass, tune, o, b, g); s.line(reed, [(x, l, n[:-1] + str(int(n[-1]) + 1)) for x, l, n in tune] if fight else [], o, b, .55 * g)
    def hero(s, a, b, g=1., start=0):
        s.beat(a, b, g); s.bassline(a, b, g=g)
        for bar_ in range(int((b - a) / (12 * s.step)) + 1): o = a + bar_ * 12 * s.step; tune = s.TUNE[s.HERO[(start + bar_) % 5]]; s.line(brass, tune, o, b, g); s.line(reed, tune, o, b, .7 * g); s.line(brass, [(x, l, {'A5': 'E5', 'G5': 'D5', 'E5': 'C5', 'D5': 'A4', 'C5': 'G4', 'A4': 'E4', 'G4': 'D4'}[n]) for x, l, n in tune], o, b, .5 * g, 'mid')
    def build(s, a, b):
        s.rise(a, b); k = max(1, round((b - a) / .42)); [s.d('urumi', a + (b - a) * j / k, .8) for j in range(k)]; t = secs(b - a); u = t / (b - a); s.put('mid', one(voices(220 * 2 ** (u ** 1.5), b - a, lambda k, t: u ** 1.5 / k ** .8, 12, (-12, 0, 12))), a, .7)
    def hit(s, t, g=1.): [s.put('tune', brass(n, .30, 1.6, 3.), t, .55 * g) for n in ('A4', 'E5', 'A5')]; s.put('low', bass('A1', .5), t, g); s.d('dhum', t, 1.1 * g); s.d('crash', t, .55 * g); s.d('clap', t, .7 * g)
    def slow(s, a, b): s.put('tune', s.melt('E5', b - a), a, .8); [s.d('urumi', t, .9) for t in (a + .15, a + .62, a + 1.12)]
    def melt(s, n, d): t = secs(d); f = hz(n) * 2 ** (-np.interp(t / d, [0, .2, 1], [0, .5, 9]) / 12) * (1 + .02 * np.sin(2 * pi * 4 * t)); return one(voices(f, d, lambda k, t: ends(d, .02, .1) * (np.exp(-((k * f - 1500) / 900) ** 2) + .2 / k), 16))
    def quarrel(s, ts):
        for i, t in enumerate(ts): s.put('tune', brass(('A4', 'D5', 'G4', 'E5')[i], .13), t, .9); s.d('ta', t, .8); s.d('dhum', t + .13, .7)
    def chaos(s, a, b): s.beat(a, b, 1.05); s.rise(a + .5, b, g=.9); s.bassline(a, b); s.line(reed, [(k, 1, n) for k, n in enumerate(('A4', 'C5', 'D5', 'E5', 'G5', 'A5', 'C6', 'D6', 'E6', 'D6', 'E6', 'D6'))], a, b, .9); s.line(brass, [(0, 3, 'A4'), (3, 3, 'C5'), (6, 3, 'D5'), (9, 3, 'E5')], a, b, .9)
    def drop(s, a, b): [s.put('mid', pluck(n, .35), a + i * .10, 1.) for i, n in enumerate(('E5', 'D5', 'C5', 'A4', 'G4', 'E4', 'D4', 'A3'))]
    def sad(s, a, b): s.put('mid', soft('A3', b - a), a, .55); s.line(soft, [(0, 7, 'E4'), (6, 5, 'D4'), (10, 9, 'C4')], a + .15, b, .75)
    def sneak(s, a, b): s.light(a, b, 1); s.put('tune', reed('A4', .12), a + .1, .35)
    def entry(s, t): s.put('tune', fiu(), t, .55)
    def wink(s, t): s.put('tune', fiu(), t + .02, .42)
    def end(s, t): s.hit(t, .7); s.hit(t + .12, 1.05)

class Anime(Masala):
    step = 60 / 176 / 4; GAINS = dict(drums=.46, low=.30, mid=.27, tune=.27)
    CH = ['A2', 'F2', 'G2', 'A2', 'F2', 'G2', 'E2', 'A2']
    TUNE = [[(0, 3, 'A4'), (3, 3, 'C5'), (6, 2, 'E5'), (8, 3, 'F5'), (11, 3, 'E5'), (14, 2, 'C5')], [(0, 3, 'D5'), (3, 3, 'B4'), (6, 2, 'D5'), (8, 6, 'E5'), (14, 2, 'E5')], [(0, 2, 'C6'), (2, 2, 'B5'), (4, 2, 'A5'), (6, 2, 'F5'), (8, 3, 'G5'), (11, 3, 'A5'), (14, 2, 'B5')], [(0, 3, 'G5'), (3, 3, 'E5'), (6, 2, 'D5'), (8, 7, 'E5')]]
    THEME = [[(0, 3, 'A5'), (3, 3, 'G5'), (6, 2, 'A5'), (8, 4, 'B5'), (12, 2, 'G5'), (14, 2, 'D5')], [(0, 4, 'G5'), (4, 2, 'E5'), (6, 2, 'D5'), (8, 6, 'E5'), (14, 2, 'E5')], [(0, 3, 'F5'), (3, 3, 'G5'), (6, 2, 'A5'), (8, 3, 'B5'), (11, 3, 'C6'), (14, 2, 'D6')], [(0, 6, 'E6'), (6, 2, 'D6'), (8, 8, 'C6')]]
    def rock(s, a, b, chords, g=1., push=False):
        for bar_, k, t in s.grid(a, b, 16):
            c = chords[(bar_ * 2 + k // 8) % len(chords)]
            if k in ((0, 2, 6, 8, 10, 14) if push else (0, 6, 8, 10)): s.d('kick', t, g)
            if k in (4, 12): s.d('snare', t, g * .95)
            if k % 2 == 0: s.d('hat', t, g * (.42 if k % 4 == 0 else .28))
            if k == 0: s.d('taiko', t, g * .7); s.d('crash', t, g * (.55 if bar_ == 0 else .3))
            if k in (0, 8): s.put('mid', guitar(c, round(min(7.6 * s.step, b - t), 3)), t, g)
            elif k % 4 != 1: s.put('mid', guitar(c, .12, True), t, g * .55)
            if k % 2 == 0: s.put('low', bass(c[0] + '1' if c[0] in 'AFGE' else c, round(1.8 * s.step, 3)), t, g * .9)
            if b - t < 4.2 * s.step: s.d(('tom1', 'tom1', 'tom2', 'tom3')[max(0, 3 - int((b - t) / s.step)) % 4], t, g)      # fill
    def sing(s, notes, a, b, g=1.):
        came = None
        for st, ln, n in notes:
            t = a + st * s.step
            if t < b - .03: x = lead(n, round(min(ln * s.step * .96, b - t), 3), came); s.put('tune', x, t, g); s.put('tune', x, t + 3 * s.step, g * .16) if t + 3 * s.step + len(x) / R < b else None; came = n
    def light(s, a, b, i=0):
        for bar_, k, t in s.grid(a, b, 16):
            if k % 4 == 0: s.d('hat', t, .22); s.put('mid', guitar('A2', .12, True), t, .30)
            if k % 2 == 0: s.put('mid', pluck((('A4', 'E5', 'C5', 'E5', 'B4', 'E5', 'C5', 'G4'), ('E5', 'D5', 'C5', 'A4', 'C5', 'A4', 'G4', 'A4'))[i % 2][k // 2], .28, 1.3), t, .50)
    def full(s, a, b, i=0, g=1., fight=False):
        s.rock(a, b, s.CH[2 * (i % 4):] + s.CH[:2 * (i % 4)], g, fight)
        for bar_ in range(int((b - a) / (16 * s.step)) + 1): s.sing(s.TUNE[(i + bar_) % 4], a + bar_ * 16 * s.step, b, g)
    def hero(s, a, b, g=1., start=0):
        s.rock(a, b, ['F2', 'G2', 'E2', 'A2', 'F2', 'G2', 'A2', 'A2'], g, True)
        for bar_ in range(int((b - a) / (16 * s.step)) + 1):
            o = a + bar_ * 16 * s.step; tune = s.THEME[(start + bar_) % 4]; s.sing(tune, o, b, g); s.line(brass, [(x, l, n[:-1] + str(int(n[-1]) - 1)) for x, l, n in tune], o, b, .55 * g)
    def build(s, a, b):
        s.rise(a, b, ('snare', 'tom2'), .7); run = 'A3 B3 C4 D4 E4 F4 G4 A4 B4 C5 D5 E5 F5 G5 A5 B5 C6 D6 E6'.split(); m = max(4, min(len(run), int((b - a) / .062))); [s.put('mid', strings(n, .09), a + (b - a) * j / m, .35 + .5 * j / m) for j, n in enumerate(run[-m:])]
    def hit(s, t, g=1.): s.put('mid', guitar('A2', .55), t, 1.1 * g); s.put('tune', brass('A4', .3, 1.5), t, .6 * g); s.put('tune', brass('E5', .3, 1.5), t, .5 * g); s.put('low', bass('A1', .5), t, g); s.d('taiko', t, g); s.d('kick', t, g); s.d('crash', t, .7 * g)
    def slow(s, a, b): s.put('tune', s.melt('A5', b - a), a, .55); [s.put('mid', soft(n, b - a), a, .4) for n in ('A3', 'E4')]; [s.d('taiko', t, .8) for t in (a + .12, a + .50, a + .88, a + 1.26)]
    def quarrel(s, ts):
        for i, t in enumerate(ts): s.put('mid', guitar(('A2', 'C3', 'G2', 'D3')[i], .14, True), t, 1.2); s.put('tune', lead(('A4', 'C5', 'G4', 'D5')[i], .12), t, .8); s.d('snare', t, .7); s.d('kick', t + .15, .8)
    def chaos(s, a, b): s.rock(a, b, ['A2', 'A2'], 1.05, True); s.rise(a + .5, b, ('snare', 'tom1'), .8); [s.put('tune', lead(n, .08), a + i * s.step, .7) for i, n in enumerate('A4 C5 E5 A4 C5 E5 B4 D5 F5 B4 D5 F5 C5 E5 G5 C5 E5 A5'.split()) if a + i * s.step < b - .05]
    def drop(s, a, b): [s.put('mid', pluck(n, .4), a + i * .09, .9) for i, n in enumerate(('E6', 'C6', 'B5', 'A5', 'E5', 'C5', 'B4', 'A4'))]
    def sad(s, a, b): [s.put('mid', soft(n, b - a), a, .42) for n in ('F3', 'C4')]; s.line(pluck, [(0, 6, 'A4'), (6, 6, 'G4'), (12, 6, 'E4'), (18, 8, 'C4')], a + .15, b, .8, 'mid')
    def sneak(s, a, b): s.light(a, b, 1)
    def entry(s, t): s.d('crash', t, .5)
    def wink(s, t): [s.put('tune', xylo(n), t + .03 * i, .6) for i, n in enumerate(('E6', 'A6', 'C7'))]

class Funny(Masala):
    step = 60 / 140 / 3; GAINS = dict(drums=.46, low=.36, mid=.28, tune=.32)
    TUNE = [[(0, 2, 'E5'), (2, 1, 'D#5'), (3, 2, 'E5'), (5, 1, 'C5'), (6, 2, 'A4'), (8, 1, 'C5'), (9, 3, 'E5')], [(0, 2, 'D5'), (2, 1, 'C#5'), (3, 2, 'D5'), (5, 1, 'B4'), (6, 2, 'G#4'), (8, 1, 'B4'), (9, 3, 'A4')], [(0, 1, 'A4'), (1, 1, 'B4'), (2, 1, 'C5'), (3, 2, 'D#5'), (5, 1, 'E5'), (6, 2, 'A5'), (8, 1, 'G#5'), (9, 3, 'A5')], [(0, 2, 'C6'), (2, 1, 'B5'), (3, 2, 'A5'), (5, 1, 'E5'), (6, 1, 'F5'), (7, 1, 'E5'), (8, 1, 'D#5'), (9, 3, 'E5')]]
    HERO = [2, 3, 0, 1, 2]
    def oompah(s, a, b, g=1.):
        for bar_, k, t in s.grid(a, b, 12):
            if k in (0, 6): s.put('low', tuba(('A2', 'E2', 'E2', 'A2')[(bar_ % 2) * 2 + k // 6], .30), t, g); s.d('dhum', t, .8 * g)
            if k in (3, 9): [s.put('mid', pluck(n, .22, 1.6), t, .55 * g) for n in (('A3', 'C4', 'E4') if bar_ % 2 == 0 else ('G#3', 'B3', 'E4'))]; s.d('clap', t, .6 * g)
            if k in (2, 5, 8, 11): s.d('ta', t, .42 * g)
            if k % 3 == 0: s.d('cow', t, .22 * g)
            if b - t < 3.2 * s.step: s.d('wood' if k % 2 else 'wood2', t, .7 * g); s.d('ta', t, .4 * g)
    def light(s, a, b, i=0):
        for bar_, k, t in s.grid(a, b, 12):
            n = [{0: 'A2', 3: 'C3', 6: 'E3', 9: 'D#3'}, {0: 'E3', 3: 'D#3', 6: 'D3', 9: 'C#3'}][i % 2].get(k)
            if n: s.put('low', bassoon(n, .16), t, .95); s.d('wood2', t, .20)
            if k in (5, 11): s.put('mid', pluck('E4' if k == 5 else 'A4', .2, 1.8), t, .55); s.d('wood', t, .16)
    def full(s, a, b, i=0, g=1., fight=False):
        (s.beat if fight else s.oompah)(a, b, g); s.bassline(a, b, g=.8 * g) if fight else None
        for bar_ in range(int((b - a) / (12 * s.step)) + 1): o = a + bar_ * 12 * s.step; tune = s.TUNE[(i + bar_) % 4]; s.line(brass if fight else wah, tune, o, b, g); [s.put('tune', xylo(n), o + x * s.step, .5 * g) for x, l, n in tune if o + x * s.step < b - .03]
    def hero(s, a, b, g=1., start=0):
        s.beat(a, b, .9 * g); s.oompah(a, b, .6 * g)
        for bar_ in range(int((b - a) / (12 * s.step)) + 1): o = a + bar_ * 12 * s.step; tune = s.TUNE[s.HERO[(start + bar_) % 5]]; s.line(brass, tune, o, b, .8 * g); s.line(wah, tune, o, b, .6 * g); [s.put('tune', xylo(n), o + x * s.step, .5 * g) for x, l, n in tune if o + x * s.step < b - .03]
    def build(s, a, b): s.rise(a, b, ('wood', 'ta'), .7); s.put('tune', slide(420, 1500, b - a, 1.5), a, .55); m = max(3, int((b - a) / .09)); [s.put('mid', pluck(n, .14, 1.8), a + (b - a) * j / m, .7) for j, n in enumerate(('A3 A#3 B3 C4 C#4 D4 D#4 E4 F4 F#4 G4 G#4 A4 A#4 B4 C5'.split())[-m:])]
    def hit(s, t, g=1.): s.put('tune', wah('A4', .3), t, .7 * g); s.put('tune', brass('E5', .28, 1.4, 4.), t, .6 * g); s.put('low', tuba('A2', .45), t, 1.1 * g); s.d('dhum', t, g); s.d('crash', t, .5 * g); s.d('cow', t, .5 * g)
    def slow(s, a, b): s.put('tune', slide(1500, 330, b - a - .05, .8), a, .6); [s.put('low', tuba('A2', .35), t, .8) for t in (a + .12, a + .6, a + 1.1)]
    def quarrel(s, ts):
        for i, t in enumerate(ts): s.put('tune', wah(('A4', 'E5', 'G4', 'D#5')[i], .2), t, .9); s.put('low', bassoon(('A2', 'E3', 'G2', 'D#3')[i], .14), t, .9); s.d('wood' if i % 2 else 'wood2', t, .7); s.d('ta', t + .14, .5)
    def chaos(s, a, b): s.beat(a, b, 1.); s.rise(a + .5, b, g=.8); s.bassline(a, b); s.line(wah, [(k, 1, n) for k, n in enumerate('A4 A#4 B4 C5 C#5 D5 D#5 E5 F5 F#5 G5 G#5'.split())], a, b, .9); s.put('tune', slide(300, 1900, b - a, 1.3), a, .45)
    def drop(s, a, b): [s.put('tune', xylo(n), a + i * .09, .8) for i, n in enumerate(('E6', 'D#6', 'D6', 'C#6', 'C6', 'B5', 'A#5', 'A5'))]; s.put('drums', rattle(), a + .05, .25)
    def sad(s, a, b): s.put('mid', soft('A3', b - a), a, .5); s.line(soft, [(0, 7, 'E4'), (6, 5, 'D#4'), (10, 9, 'D4')], a + .15, b, .75)
    def sneak(s, a, b): s.light(a, b, 1); s.line(wah, [(6, 3, 'G#4'), (9, 5, 'G4')], a, b, .6)
    def entry(s, t): s.put('tune', boing(), t, .5)
    def wink(s, t): s.put('tune', xylo('A6'), t, .6); s.put('tune', slide(900, 1800, .22), t + .05, .35)

def score(name):
    global rng; import band; band.rng = np.random.default_rng(zlib.crc32(name.encode())); rng = band.rng; s = dict(A=Masala, B=Anime, C=Funny)[name]()
    quiet, UP = s.light, dict(A=1.9, B=2.4, C=1.6)[name]
    def light(*a): s.up = UP; quiet(*a); s.up = 1.
    s.light = light
    s.light(.02, .84, 0); s.build(.90, 2.12); s.hit(2.12, 1.); s.hit(2.97, .55); s.rise(3.30, 3.70, ('ta', 'dhum'), .5)                       # 1 the first plane, the glare
    s.light(3.72, 5.05, 1); s.hit(5.30, .9); s.full(5.90, 7.58, 0)                                                                         # 2 the first stop
    s.light(7.62, 8.92, 0); s.build(8.96, 9.32); s.hit(9.32, .8); s.full(9.42, 10.78, 1)                                                   # 3 behind her ear
    s.light(10.82, 11.90, 1); s.slow(12.02, 13.64); s.hit(13.70, .9); s.full(13.80, 14.88, 2); s.cut.append((11.96, 12.02))                 # 4 the lean
    s.light(14.92, 16.12, 0); s.build(16.20, 17.0); s.hit(17.0, 1.15); s.full(17.12, 17.98, 3)                                              # 5 the headbutt
    s.light(18.02, 19.24, 1); s.full(19.28, 20.94, 0, 1.1, True); s.hit(20.94, 1.); s.full(21.06, 22.38, 1)                                  # 6 the flying kick
    s.quarrel((22.45, 22.75, 23.08, 23.38)); s.build(23.86, 24.30); [s.hit(t, .6) for t in (24.30, 24.52, 24.74)]; s.hit(25.10, 1.05)         # 7 four at once
    s.chaos(25.72, 27.20); s.stop(27.21, 28.30); s.drop(28.38, 29.2)                                                                       # 8 everyone; her palm stops the music too
    s.sad(29.15, 31.66); s.stop(31.70, 33.86)                                                                                             # 9 the friend. Then nothing, until her hand closes on it
    s.hit(33.92, .7); s.build(34.14, 34.95); s.stop(34.97, 35.22); s.hit(35.55, .8); s.full(35.66, 37.33, 1, .75)
    s.light(37.37, 38.84, 0); s.hit(38.88, .8); s.stop(39.02, 39.98); s.sneak(40.0, 41.22)                                                  # 10 anything else? No music under it
    s.entry(41.26); s.hit(41.28, 1.); s.hero(41.36, 42.47); s.hit(42.49, 1.1); s.hero(42.60, 46.22, 1., 1); s.rise(46.25, 46.57, ('ta', 'dhum'), .6); s.hit(46.57, .9); s.wink(46.85); s.end(47.30)
    return s.out(s.GAINS)

if __name__ == '__main__':
    import soundfile as sf; x = score(sys.argv[2]); sf.write(sys.argv[1], x / np.abs(x).max() * .8, R)
    print(sys.argv[2], ' '.join(f'{t}:{20 * np.log10(np.sqrt(np.mean(x[int(t * R):int((t + 1) * R)] ** 2)) + 1e-9):.0f}' for t in range(47)))
