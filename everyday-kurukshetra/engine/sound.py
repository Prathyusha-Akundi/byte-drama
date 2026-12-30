"""Instruments and the final mix. Everything is synthesised. Used by each episode's sound.py."""
import numpy as np, soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

R = 48000
SA = 138.59  # the tonic every episode is tuned to
rng = np.random.default_rng(2)

secs = lambda d: np.arange(int(d * R)) / R
noise = lambda d: rng.normal(size=int(d * R))


def band(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], "band", fs=R, output="sos"), x)


def add(track, sound, at, gain=1.):
    i = int(at * R)
    if 0 <= i < len(track): track[i:i + len(sound)] += sound[:len(track) - i] * gain


# ---------- instruments
def swell(x, d, rise): return np.minimum(1, x / min(rise, d / 3)) * np.clip((d - x) / min(1, d / 3), 0, 1)


def pad(ratios, d):  # soft held chord; ratios to SA
    x = secs(d)
    return sum(np.sin(2 * np.pi * SA * r * w * x + i) for i, r in enumerate(ratios) for w in (.998, 1.002)) * swell(x, d, 1.2) / len(ratios)


def glass(freq, d):  # a finger circling the rim of a glass
    x = secs(d)
    return np.sin(2 * np.pi * freq * x + .6 * np.sin(2 * np.pi * .7 * x)) * (1 + .25 * np.sin(2 * np.pi * 4.3 * x)) * swell(x, d, .9)


def cup(freq):  # a spoon on a cup
    x = secs(.9)
    return sum(np.sin(2 * np.pi * freq * r * x) * np.exp(-x * k) * g for r, k, g in ((1, 6, 1), (2.32, 11, .5), (4.25, 20, .3))) * np.minimum(1, x / .001)


def bell(freq, d, decay):
    x = secs(d)
    return (np.sin(2 * np.pi * freq * x) * np.exp(-x * decay) + .35 * np.sin(2 * np.pi * freq * 2.76 * x) * np.exp(-x * decay * 2)) * np.minimum(1, x / .003)


def thump(freq, d, click):
    x = secs(d)
    return np.sin(2 * np.pi * (freq * x + freq * .05 * (1 - np.exp(-x * 30)))) * np.exp(-x * 7 / d) + click * band(noise(d), 150, 1500) * np.exp(-x * 35)


def whoosh(d, lo, hi): return band(noise(d), lo, hi) * np.sin(np.pi * secs(d) / d) ** 2


def tension(d):  # two low notes rubbing against each other
    x = secs(d)
    return (np.sin(2 * np.pi * 55 * x) + .6 * np.sin(2 * np.pi * 58.3 * x)) * np.minimum(1, x / 1.2)


def ping(mine): return np.concatenate([bell(1175 if mine else 880, .09, 9), bell(880 if mine else 1175, .35, 8)])


def tick(): return band(noise(.05), 1500, 5000) * np.exp(-secs(.05) * 140)


def echo(v, d):
    """Lines named in the script's THOUGHTS (name: strength, 1 is normal) repeat softly, as if inside the head. Each echo ends before the next spoken line."""
    out, lines = np.zeros(len(v)), sorted((x["a"], x["b"]) for x in d["lines"].values() if x["b"] > x["a"])
    for name, strength in d.get("thoughts", {}).items():
        a, b = d["lines"][name]["a"], d["lines"][name]["b"]
        end = min([x[0] for x in lines if x[0] >= b] + [d["dur"]]); end = min(end, b + 1.4)
        said, tail = band(v[int(a * R):int(b * R)], 250, 3800), np.zeros(int((end - a) * R))
        for delay, gain in ((.16, .5), (.32, .32), (.48, .2), (.64, .12)): add(tail, said, delay, gain * strength)
        add(out, tail * np.clip((end - a - secs(end - a)[:len(tail)]) / .12, 0, 1), a)
    return out


# ---------- final mix
def mix(ep, d, score, tracks=None):
    """Runs the episode's score(music, fx, t, beats), then ducks it under the voice and cuts it at the planned silences.
    tracks = a folder for voice, music and effects as separate files; together they add up to mix.wav."""
    from types import SimpleNamespace
    n, dur = int(d["dur"] * R), d["dur"]
    tt = np.arange(n) / R
    music, fx = np.zeros(n), np.zeros(n)
    score(music, fx, {k: SimpleNamespace(**v) for k, v in d["lines"].items()}, d["beats"], dur)
    gate = np.ones(n)
    for a, b in d["silences"]: gate = np.minimum(gate, np.interp(tt, [a - .03, a, b, b + .05], [1, 0, 0, 1]))
    v = sf.read(ep / "vo.wav")[0][:n]
    v = np.pad(v, (0, n - len(v))); v = sosfilt(butter(2, 75, "high", fs=R, output="sos"), v); v /= np.abs(v).max()
    level = np.sqrt(np.maximum(0, sosfilt(butter(1, 3, fs=R, output="sos"), v ** 2)))
    duck = 1 - .5 * np.clip(level / .08, 0, 1)
    inside = echo(v, d)
    room = band(noise(2.2) * np.exp(-secs(2.2) * 2.8), 200, 5000); room /= np.sqrt((room ** 2).sum())
    out, parts = [], dict(voice=[], music=[], effects=[])
    for side in (0, 331):  # slightly different room for each ear
        ir = np.roll(room, side); far = np.roll(inside, side * 3)
        said = v * .85 + far * .85 + fftconvolve(v * .07, ir)[:n] * .5 + fftconvolve(far * .25, ir)[:n] * gate * .5
        if tracks:
            under = duck * gate * .62; parts["voice"].append(said)
            parts["music"].append((music * .8 + fftconvolve(music, ir)[:n] * .35) * under); parts["effects"].append((fx + fftconvolve(.4 * fx, ir)[:n] * .35) * under)
        bed = music * .8 + fx + fftconvolve(music + .4 * fx, ir)[:n] * .35
        out.append(bed * duck * gate * .62 + said)
    end = np.clip((dur - tt) / 1.2, 0, 1)[:, None]; out = np.stack(out, 1) * end; k = max(1, np.abs(out).max() / .95)
    sf.write(ep / "mix.wav", out / k, R)
    for name, sides in parts.items() if tracks else (): sf.write(tracks / f"{name}.wav", np.stack(sides, 1) * end / k, R)
