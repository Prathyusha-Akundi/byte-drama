"""Sound for previs 2, with the recorded voices.  python previs2_sound.py out.wav [LIVE: the chosen masala score, from masala_live.py; or A, B, C: the first three, from scores.py]     (previs2_sound_scratch_voices.py is the version with stand-in voices, previs2_sound_before_eleven_fx.py the one with synthesised paper)"""
import os, sys; from fight_sounds import *; from paper_fx import *; import masala_live; from masala_live import stab; from timeline import START, TOTAL; from real_voices import take
at = lambda shot, t: START[shot - 1] + t
# ---------- voices: shot, seconds in, who, which recording, longest, loudness
V = [(1, .05, 'aunty', 'weight', 1.12, .9), (2, .05, 'blue', 'home', 1.24, .9), (2, 2.56, 'her', 'not_free', 1.32, 1), (3, .05, 'man', 'sensitive', 1.15, .9), (3, 2.50, 'her', 'very', .66, 1), (4, .12, 'aunty2', 'still_not', .8, .9), (4, 3.15, 'her', 'happy', .9, 1),
     (5, .05, 'man2', 'understand', 1.05, .95), (5, 1.16, 'her', 'try_me', .60, 1), (6, .05, 'yellow', 'salary', 1.34, .95), (6, 3.28, 'her', 'money', 1.10, 1), (7, .05, 'man', 'loud', .52, .9), (7, .35, 'blue', 'quiet', .60, .9), (7, .68, 'man', 'thin', .48, .85), (7, .98, 'blue', 'healthy', .58, .95),
     (8, 1.72, 'her', 'pick', .8, 1.25), (9, -.30, 'friend', 'changed', 2.40, 1), (9, 2.48, 'her', 'too', .74, 1), (10, .40, 'aunty', 'weight2', 1.10, .9), (10, 1.62, 'her', 'anything', .92, 1)]      # the friend's voice starts just before we see her
V = [(at(s, t), *r) for s, t, *r in V]; PACE = {}; LAST = {}
for t, who, clip, most, g in V: x, PACE[clip] = take(clip, most); LAST[clip] = len(x) / R; add(voice, x, t, g)
m = take('married')[0]; m = m[:int(.30 * R)]; n = np.cumsum(np.linspace(.70, .16, int(1.25 * R))); n = n[n < len(m) - 1]; slow = np.interp(n, np.arange(len(m)), m); add(voice, slow * np.minimum(1, (len(slow) - np.arange(len(slow))) / 300), at(4, 1.50), .9)      # the word melts with the slow motion, and is cut off by her finger
said = {w: take('crowd_' + w, 2.5)[0] for w in ('aunty', 'man', 'man2', 'aunty2', 'women')}
for i, (w, x) in enumerate(said.items()): add(voice, x[:int((1.45 - i * .04) * R)], at(8, .04 + .04 * i), .36)
# a murmur under everything: the same voices, muffled, never words you can follow. It stops dead when she stops them
mur = np.zeros(N)
for i, x in enumerate(said.values()):
    y = low(x[::-1], 800); k = -i * .37
    while k < TOTAL: add(mur, y[max(0, int(-k * R)):], max(0, k), .5); k += len(y) / R + .11 * (i % 3)
gate = np.zeros(N); [gate.__setitem__(slice(int(a * R), int(b * R)), g) for a, b, g in ((0, at(8, 1.50), .20), (at(10, .2), at(10, 1.55), .22))]; mur *= np.convolve(gate, np.ones(800) / 800, 'same')

# the ending: pair by pair they start again, behind her back. Made-up syllables, so nobody can follow a word; each pair joins when it turns
wh = np.zeros(N)
for i, (who, t0, g) in enumerate((('women', 7.35, .9), ('man', 7.70, .8), ('aunty', 7.55, 1.), ('aunty2', 7.85, .8), ('man2', 8.0, .7))):
    x = take('hush_' + who)[0]; hiss = noise(len(x) / R + .1)[:len(x)]; x = low(x, 1500) + band(hiss, 1800, 6000) * np.convolve(np.abs(x), np.ones(600) / 600, 'same') * .9; k = at(10, t0)
    while k < TOTAL: add(wh, x, k, g); k += len(x) / R + .09 * (1 + i % 3)
up = np.interp(np.arange(N) / R, [at(10, 7.2), at(10, 8.1), at(10, 8.95), at(10, 9.15), TOTAL - .25, TOTAL - .02], [.25, 1, 1, .22, .22, 0]); wh *= up * .42      # the camera rushes back to her and leaves the whispers behind

# ---------- fight
attack(at(1, .84), at(1, 1.60), at(1, 2.12)); add(fx, sweep(.45), at(1, 1.12), .8); add(fx, stab(98), at(1, 2.97), .7)
add(fx, sweep(.28), at(2, .42), 1.); add(fx, swish(.2), at(2, 1.42), .9); add(fx, dishoom(.9), at(2, 1.60)); add(fx, crunch(.4), at(2, 1.64), .7); [add(fx, stab(f), at(2, t), .75) for t, f in ((1.62, 110), (1.86, 131), (2.08, 165))]
attack(at(3, .96), at(3, 1.36), at(3, 1.72), .9); add(fx, swish(), at(3, 1.60), .6); add(fx, sweep(.5), at(3, 1.85), .7)
attack(at(4, .90), at(4, 1.20), at(4, 1.52), 0, None); x = secs(1.4); add(fx, low(noise(1.4), 260) * np.sin(np.pi * x / 1.4) * 2.2 + np.sin(2 * np.pi * (70 - 11 * x) * x) * np.sin(np.pi * x / 1.4) * .7, at(4, 1.50), .9); [add(fx, thump(52, .3, .1), at(4, t), .8) for t in (1.62, 2.0, 2.38)]; add(fx, swish(.1), at(4, 2.80), .9); add(fx, dishoom(.9), at(4, 2.90)); add(fx, crunch(), at(4, 2.92), .7)
add(fx, crunch(.2), at(5, .66), .35); attack(at(5, .85), at(5, 1.70), at(5, 2.10), 1.15); add(fx, sweep(.24), at(5, 1.10), .8); add(fx, sweep(.40), at(5, 2.18), 1.); add(fx, thump(60, .35, .3), at(5, 2.56), .9)
add(fx, sweep(.42), at(6, 1.28), 1.5); [(add(fx, dishoom(1.25), at(6, t)), add(fx, crunch(.16), at(6, t) + .04, .6)) for t in (1.70, 2.12, 2.46)]; add(fx, crunch(.3), at(6, 2.55), .5); add(fx, thump(58, .4, .4), at(6, 2.94), 1.); add(fx, sweep(.35), at(6, 3.12), .7); add(fx, swish(.1), at(6, 3.52), .7); add(fx, shing(), at(6, 3.58), .35)
for i in range(4): add(fx, snap(), at(7, 1.50 + .05 * i), .7)
for i, h in enumerate((1.90, 2.12, 2.34, 2.70)): add(fx, jet(.22), at(7, h - .22), .7); add(fx, dishoom(.85 + .1 * i), at(7, h), .9); add(fx, crunch(.16), at(7, h + .03), .5)
add(fx, sweep(.35), at(7, 1.52), .8); [add(fx, swish(.1), at(7, h - .14), .6) for h in (1.90, 2.12, 2.34, 2.70)]
for i in range(8): add(fx, snap(), at(8, .44 + i * .03), .6)
add(fx, shing(), at(8, .72), .6); [add(fx, jet(.56 - .03 * i), at(8, .96 + .03 * i), .5) for i in range(4)]; x = secs(.5); add(fx, np.sin(2 * np.pi * 43 * x) * np.exp(-x * 6) * 1.4, at(8, 1.52), 1.)
for i in range(8): add(fx, crunch(.3), at(8, 2.64 + .03 * i), .45)
for i in range(7): add(fx, drop(), at(8, 3.0 + .065 * i), 1.)      # the balls land
add(fx, snap(), at(9, 1.46), .7); add(fx, shing(), at(9, 1.60), .5); add(fx, jet(.40), at(9, 1.96), 1.)
add(fx, smack(), at(9, 2.33), 1.); add(fx, dishoom(1.25), at(9, 2.35)); add(fx, crunch(.14), at(9, 2.37), .5)      # the one that lands. Then nothing at all until her hand closes on it
add(fx, swish(.1), at(9, 4.45), .8); add(fx, stab(110), at(9, 4.51), .8); add(fx, grab(), at(9, 4.49), 1.); add(fx, thump(90, .2, .2), at(9, 4.51), .7); add(fx, crunch(.40), at(9, 4.67), 1.2)
add(fx, sweep(.34), at(9, 5.17), 1.); [add(fx, stab(f), at(9, 5.21 + .06 * k), .45) for k, f in enumerate((110, 131, 165))]; add(fx, swish(.16), at(9, 5.49), .6); x = secs(.12); add(fx, .5 * np.sin(2 * np.pi * 190 * x) * np.exp(-x * 34), at(9, 5.85), .8); add(fx, drop(), at(9, 5.84), 2.)
add(fx, sweep(.26), at(9, 6.15), .8); add(fx, wipe(.46), at(9, 6.63), 1.); add(fx, stab(98), at(9, 7.17), .5)
add(fx, sweep(.6), at(10, .05), .7); add(fx, swish(.1), at(10, 1.48), .7); add(fx, stab(131), at(10, 1.53), .6); add(fx, swish(.1), at(10, 2.50), .6); add(fx, swish(.22), at(10, 3.02), .7); add(fx, gulp(), at(10, 3.32), 1.1); add(fx, stab(110), at(10, 5.14), .9); add(fx, dishoom(.8), at(10, 5.14)); add(fx, sweep(2.2), at(10, 5.95), .35); add(fx, thump(62, .8, .1), at(10, 8.33), 1.1); add(fx, stab(98), at(10, 8.33), .55)
# they back away: soft steps
for i, t_ in enumerate(np.arange(6.0, 7.5, .11)): add(fx, low(noise(.07), 500) * np.exp(-secs(.07) * 50), at(10, t_ + .03 * (i % 3)), .55 + .2 * (i % 2))

# the wink: the camera rushes in, a brass hit as it lands, then a bright ting on the closed eye and two drum taps
add(fx, sweep(.40), at(10, 8.88), .95); add(fx, stab(131), at(10, 9.22), .8); add(fx, thump(70, .5, .1), at(10, 9.22), .8); add(fx, shing() + np.pad(bell(3140, .7, 5), (0, 0)) * .6, at(10, 9.50), 1.5); add(fx, parai(1), at(10, 9.50), .7); add(fx, parai(1), at(10, 9.95), .55); add(fx, parai(0), at(10, 10.05), .8)

# ---------- drums: start on the first crunch, melt in the slow motion, stop dead on her own doubt
for a, b, g in (((2, 2.2), (3, .95), .8), ((3, 2.0), (4, 1.0), .9), ((4, 2.95), (5, 1.0), 1.), ((5, 2.56), (6, 1.28), 1.05), ((6, 2.94), (7, 1.5), 1.1), ((7, 2.7), (8, .9), 1.15), ((8, 2.7), (8, 3.65), .45), ((9, 4.70), (9, 5.19), .8), ((9, 6.41), (9, 7.85), .5), ((10, .6), (10, 1.5), .55), ((10, 3.93), (10, 5.12), .9), ((10, 5.90), (10, 8.30), .34)): groove(at(*a), at(*b), g)
roll(at(5, 1.3), at(5, 1.72), .6); roll(at(6, 2.60), at(6, 2.94), .5)
near = lambda w: np.minimum(1, np.convolve(np.abs(voice), np.ones(w) / w, 'same') * 8); duck = 1 - .55 * near(2400); music = np.zeros(N); pick = sys.argv[2] if len(sys.argv) > 2 else None
if pick == 'LIVE':                                       # one continuous take that dips under every line, and half as far under the crowd
    spans = [(t, t + LAST[clip], 1) for t, who, clip, most, g in V] + [(at(4, 1.50), at(4, 2.75), .5), (at(8, .04), at(8, 1.45), .55)]; x = masala_live.score(spans); music[:len(x)] = x * .54; drums = drums * 0
elif pick:                                               # the first three scores take the place of the plain drums and step back under every voice
    import scores; x = scores.score(pick); music[:len(x)] = x; k = np.arange(N) / R; music *= np.interp(k, [0, 44.5, 44.9, 46.2, 46.4, 60], [1, 1, .62, .62, 1, 1]) * (1 - .80 * np.minimum(1, near(7200) * 1.15)) * .78; drums = drums * 0
rest = (fx * .62 + drums * .55) * duck + music + mur + wh; mix = voice * .85 + rest; a, b = int(at(9, 3.24) * R), int(at(9, 4.44) * R); q = int(.06 * R); mix[a - q:a] *= np.linspace(1, 0, q); mix[a:b] = 0      # the one silence
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
for t, who, clip, most, g in V: i, j = int(t * R), int((t + LAST[clip]) * R); print(f'{t:5.2f}-{t + LAST[clip]:5.2f} {who:7s} {clip:10s} {PACE[clip]:.2f}x  voice over the rest: {db(voice[i:j] * .85) - db(rest[i:j]):5.1f} dB')
if os.environ.get('STEMS'):                                # voice, effects and music apart, for checking and for the long film
    for n_, x_ in dict(voice=voice * .85, effects=fx * .62 * duck, music=music + drums * .55 * duck, crowd=mur + wh).items(): sf.write(f"{os.environ['STEMS']}_{n_}.wav", np.where((np.arange(N) >= a) & (np.arange(N) < b), 0, x_)[:int(TOTAL * R)], R, subtype='FLOAT')
mix = np.tanh(mix * .95)[:int(TOTAL * R)]; sf.write(sys.argv[1], mix / np.abs(mix).max() * .74, R)
