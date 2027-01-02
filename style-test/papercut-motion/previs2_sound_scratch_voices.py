"""Rough sound for previs 2.  python previs2_sound.py out.wav"""
import sys; from fight_sounds import *; from timeline import START, TOTAL
at = lambda shot, t: START[shot - 1] + t
# ---------- voices: shot, seconds in, who, words, longest, pitch
V = [(1, .05, 'aunty', "You've put on weight.", 1.0, 1), (2, .05, 'colleague', "You're home anyway, no?", 1.12, 1.12), (2, 2.65, 'her', 'Home. Not free.', 1.1, 1), (3, .08, 'man', "You're too sensitive.", .92, 1), (3, 2.50, 'her', 'Very.', .5, 1), (4, .12, 'aunty2', 'Still not', .6, 1), (4, 3.15, 'her', 'Still happy.', .8, 1),
     (5, .05, 'man2', "You won't understand.", .95, .9), (5, 1.24, 'her', 'Try me.', .45, 1), (6, .05, 'colleague', 'Good salary! Lend me some.', 1.2, 1), (6, 3.35, 'her', "I don't lend money.", 1.15, 1), (7, .05, 'man', 'Too loud.', .36, 1), (7, .35, 'colleague', 'Too quiet.', .36, 1.12), (7, .65, 'man', 'Too thin.', .34, 1), (7, .95, 'colleague', 'Too healthy.', .44, 1.12),
     (8, 1.85, 'her', 'Pick one.', .6, 1), (9, .05, 'friend', "You've changed. You've become so rude.", 1.86, 1), (9, 2.54, 'her', 'You too!', .56, .96), (10, .50, 'aunty', "You've put on weight", .90, 1), (10, 1.62, 'her', 'Anything else?', .8, 1)]
V = [(at(s, t), *r) for s, t, *r in V]
for t, who, words, most, k in V: x = speak(who, words, 205); add(voice, fit(higher(x, k) if k != 1 else x, most), t, 1. if who == 'her' else 1.05 if who == 'man2' else .85)
m = speak('aunty2', 'married', 190)[:int(.24 * R)]; n = np.cumsum(np.linspace(.70, .16, int(1.25 * R))); n = n[n < len(m) - 1]; slow = np.interp(n, np.arange(len(m)), m); add(voice, slow * np.minimum(1, (len(slow) - np.arange(len(slow))) / 300), at(4, 1.50), .9)      # the word melts with the slow motion, and is cut off by her finger
talk = (('aunty', 'too simple, too modern'), ('man', 'too slow, too fast'), ('man2', 'so young, so old'), ('aunty2', 'talk more, talk less'), ('colleague', 'too shy, too proud')); said = {w: speak(w, k, 240) for w, k in talk}
for i, (w, x) in enumerate(said.items()): add(voice, x[:int((1.45 - i * .04) * R)], at(8, .04 + .04 * i), .36)
# a murmur under everything: the same voices, muffled, never words you can follow. It stops dead when she stops them
mur = np.zeros(N)
for i, x in enumerate(said.values()):
    y = low(x[::-1], 800); k = -i * .37
    while k < TOTAL: add(mur, y[max(0, int(-k * R)):], max(0, k), .5); k += len(y) / R + .11 * (i % 3)
gate = np.zeros(N); [gate.__setitem__(slice(int(a * R), int(b * R)), g) for a, b, g in ((0, at(8, 1.50), .20), (at(10, .2), at(10, 1.55), .22))]; mur *= np.convolve(gate, np.ones(800) / 800, 'same')

# the ending: pair by pair they start again, behind her back. Made-up syllables, so nobody can follow a word; each pair joins when it turns
wh = np.zeros(N)
for i, (who, words, t0, g) in enumerate((('colleague', 'suna kya, bira nada, sama ruko dena', 7.35, .9), ('man', 'hmm, goru baru tana, mela dura', 7.70, .8), ('aunty', 'arey, sona maya, kira bolo dila, chala', 7.55, 1.), ('aunty2', 'tcha, rama dilo, suna sala miru', 7.85, .8), ('man2', 'hm, tola bani, garu sima', 8.0, .7))):
    x = speak(who, words, 215); x = low(x, 1500) + band(noise(len(x) / R)[:len(x)] if len(noise(len(x) / R)) >= len(x) else np.pad(noise(len(x) / R), (0, len(x)))[:len(x)], 1800, 6000) * np.convolve(np.abs(x), np.ones(600) / 600, 'same') * .9; k = at(10, t0)
    while k < TOTAL: add(wh, x, k, g); k += len(x) / R + .09 * (1 + i % 3)
up = np.interp(np.arange(N) / R, [at(10, 7.2), at(10, 8.1), at(10, 8.95), at(10, 9.15), TOTAL - .25, TOTAL - .02], [.25, 1, 1, .22, .22, 0]); wh *= up * .42      # the camera rushes back to her and leaves the whispers behind

# ---------- fight
attack(at(1, .84), at(1, 1.60), at(1, 2.12)); add(fx, sweep(.45), at(1, 1.12), .8); add(fx, stab(98), at(1, 2.97), .7)
add(fx, sweep(.28), at(2, .42), 1.); add(fx, swish(.2), at(2, 1.42), .9); add(fx, dishoom(.9), at(2, 1.60)); add(fx, crunch(.4), at(2, 1.64), .7); [add(fx, stab(f), at(2, t), .75) for t, f in ((1.62, 110), (1.86, 131), (2.08, 165))]
attack(at(3, .96), at(3, 1.36), at(3, 1.72), .9); add(fx, swish(), at(3, 1.60), .6); add(fx, sweep(.5), at(3, 1.85), .7)
attack(at(4, .90), at(4, 1.20), at(4, 1.52), 0, None); x = secs(1.4); add(fx, low(noise(1.4), 260) * np.sin(np.pi * x / 1.4) * 2.2 + np.sin(2 * np.pi * (70 - 11 * x) * x) * np.sin(np.pi * x / 1.4) * .7, at(4, 1.50), .9); [add(fx, thump(52, .3, .1), at(4, t), .8) for t in (1.62, 2.0, 2.38)]; add(fx, swish(.1), at(4, 2.80), .9); add(fx, dishoom(.9), at(4, 2.90)); add(fx, crunch(), at(4, 2.92), .7)
add(fx, crunch(.2), at(5, .66), .35); attack(at(5, .85), at(5, 1.70), at(5, 2.10), 1.15); add(fx, sweep(.24), at(5, 1.10), .8); add(fx, sweep(.40), at(5, 2.18), 1.); add(fx, thump(60, .35, .3), at(5, 2.56), .9)
add(fx, whoosh(.42, 300, 4500), at(6, 1.28), 1.3); [(add(fx, dishoom(1.25), at(6, t)), add(fx, crunch(.16), at(6, t) + .04, .6)) for t in (1.70, 2.12, 2.46)]; add(fx, crunch(.3), at(6, 2.55), .5); add(fx, thump(58, .4, .4), at(6, 2.94), 1.); add(fx, sweep(.35), at(6, 3.12), .7); add(fx, swish(.1), at(6, 3.52), .7); add(fx, shing(), at(6, 3.58), .35)
for i in range(4): add(fx, snap(), at(7, 1.50 + .05 * i), .7)
for i, h in enumerate((1.90, 2.12, 2.34, 2.70)): add(fx, jet(.22), at(7, h - .22), .7); add(fx, dishoom(.85 + .1 * i), at(7, h), .9); add(fx, crunch(.16), at(7, h + .03), .5)
add(fx, sweep(.35), at(7, 1.52), .8); [add(fx, swish(.1), at(7, h - .14), .6) for h in (1.90, 2.12, 2.34, 2.70)]
for i in range(8): add(fx, snap(), at(8, .44 + i * .03), .6)
add(fx, shing(), at(8, .72), .6); [add(fx, jet(.56 - .03 * i), at(8, .96 + .03 * i), .5) for i in range(4)]; x = secs(.5); add(fx, np.sin(2 * np.pi * 43 * x) * np.exp(-x * 6) * 1.4, at(8, 1.52), 1.)
for i in range(8): add(fx, crunch(.3), at(8, 2.64 + .03 * i), .45)
for i in range(9): add(fx, thump(150 + 20 * (i % 3), .12, .8), at(8, 3.0 + .05 * i), .16)
add(fx, snap(), at(9, 1.46), .7); add(fx, shing(), at(9, 1.60), .5); add(fx, jet(.40), at(9, 1.96), 1.)
slap = band(noise(.16), 900, 9000) * np.exp(-secs(.16) * 38) * 2.2; add(fx, slap, at(9, 2.35), 1.1); add(fx, dishoom(1.25), at(9, 2.35)); add(fx, crunch(.14), at(9, 2.37), .5)      # the one that lands. Then nothing at all until her hand closes on it
add(fx, swish(.1), at(9, 4.45), .8); add(fx, stab(110), at(9, 4.51), .8); add(fx, thump(90, .2, .5), at(9, 4.51), .9); add(fx, crunch(.40), at(9, 4.67), 1.)
add(fx, sweep(.34), at(9, 5.17), 1.); [add(fx, stab(f), at(9, 5.21 + .06 * k), .45) for k, f in enumerate((110, 131, 165))]; add(fx, swish(.16), at(9, 5.49), .6); x = secs(.12); add(fx, (low(noise(.12), 700) * 1.6 + .5 * np.sin(2 * np.pi * 190 * x)) * np.exp(-x * 34), at(9, 5.85), .8)
add(fx, sweep(.26), at(9, 6.15), .8); add(fx, band(noise(.46), 1800, 5200) * np.sin(np.pi * secs(.46) / .46) ** 2, at(9, 6.63), .34); add(fx, stab(98), at(9, 7.17), .5)
add(fx, sweep(.6), at(10, .05), .7); add(fx, swish(.1), at(10, 1.48), .7); add(fx, stab(131), at(10, 1.53), .6); add(fx, swish(.1), at(10, 2.50), .6); add(fx, swish(.22), at(10, 3.02), .7); add(fx, gulp(), at(10, 3.32), 1.1); add(fx, stab(110), at(10, 5.14), .9); add(fx, dishoom(.8), at(10, 5.14)); add(fx, sweep(2.2), at(10, 5.95), .35); add(fx, thump(62, .8, .1), at(10, 8.33), 1.1); add(fx, stab(98), at(10, 8.33), .55)
# they back away: soft steps
for i, t_ in enumerate(np.arange(6.0, 7.5, .11)): add(fx, low(noise(.07), 500) * np.exp(-secs(.07) * 50), at(10, t_ + .03 * (i % 3)), .55 + .2 * (i % 2))

# the wink: the camera rushes in, a brass hit as it lands, then a bright ting on the closed eye and two drum taps
add(fx, sweep(.40), at(10, 8.88), .95); add(fx, stab(131), at(10, 9.22), .8); add(fx, thump(70, .5, .1), at(10, 9.22), .8); add(fx, shing() + np.pad(bell(3140, .7, 5), (0, 0)) * .6, at(10, 9.50), 1.5); add(fx, parai(1), at(10, 9.50), .7); add(fx, parai(1), at(10, 9.95), .55); add(fx, parai(0), at(10, 10.05), .8)

# ---------- drums: start on the first crunch, melt in the slow motion, stop dead on her own doubt
for a, b, g in (((2, 2.2), (3, .95), .8), ((3, 2.0), (4, 1.0), .9), ((4, 2.95), (5, 1.0), 1.), ((5, 2.56), (6, 1.28), 1.05), ((6, 2.94), (7, 1.5), 1.1), ((7, 2.7), (8, .9), 1.15), ((8, 2.7), (8, 3.65), .45), ((9, 4.70), (9, 5.19), .8), ((9, 6.41), (9, 7.85), .5), ((10, .6), (10, 1.5), .55), ((10, 3.93), (10, 5.12), .9), ((10, 5.90), (10, 8.30), .34)): groove(at(*a), at(*b), g)
roll(at(5, 1.3), at(5, 1.72), .6); roll(at(6, 2.60), at(6, 2.94), .5)
duck = 1 - .55 * np.minimum(1, np.convolve(np.abs(voice), np.ones(2400) / 2400, 'same') * 8); rest = (fx * .62 + drums * .55) * duck + mur + wh; mix = voice * .85 + rest; a, b = int(at(9, 3.10) * R), int(at(9, 4.44) * R); mix[a:b] = 0      # the one silence
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
for t, who, words, most, k in V: i, j = int(t * R), int((t + most) * R); print(f'{t:5.2f} {who:9s} {words:28s} voice over the rest: {db(voice[i:j] * .85) - db(rest[i:j]):5.1f} dB')
mix = np.tanh(mix * .95)[:int(TOTAL * R)]; sf.write(sys.argv[1], mix / np.abs(mix).max() * .74, R)
