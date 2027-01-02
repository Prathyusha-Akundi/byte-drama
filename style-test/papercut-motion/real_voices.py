"""The recorded voices of The Hand (ElevenLabs v4), cut line by line.  take(name, longest) gives one line: evened out, and a little faster only when it has to fit.
Her: Manisha. Friend: Sarvy. Both aunties: Dimple M, the older one a little lower. Both men: Puneet, the second a little lower. Blue and yellow: Alisha, yellow a little lower."""
import os, subprocess, numpy as np; from sound import R
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../everyday-kurukshetra/episodes/the-hand')
# name: file, pieces to keep (seconds), silence between the pieces, pitch
CLIPS = dict(
    weight=('aunties', ((.02, 1.14),), 0, 1), still_not=('aunties', ((2.44, 3.07),), 0, .93), married=('aunties', ((3.07, 3.60),), 0, .93), weight2=('aunties', ((4.82, 6.02),), 0, 1),
    home=('women', ((.04, 1.26),), 0, 1), quiet=('women', ((2.90, 3.72),), 0, 1), healthy=('women', ((4.55, 5.26),), 0, 1), salary=('women', ((6.10, 6.78), (6.98, 7.84)), .02, .93),
    sensitive=('men', ((.07, 1.32),), 0, 1), understand=('men', ((2.80, 3.86),), 0, .92), loud=('men', ((4.66, 5.32),), 0, 1), thin=('men', ((6.33, 6.94),), 0, 1),
    not_free=('her', ((.10, .62), (.94, 1.84)), .16, 1), very=('her', ((3.00, 3.62),), 0, 1), happy=('her', ((4.58, 5.44),), 0, 1), try_me=('her', ((6.38, 7.05),), 0, 1), money=('her', ((7.85, 9.08),), 0, 1), pick=('her', ((9.98, 10.70),), 0, 1), too=('her', ((11.58, 12.40),), 0, 1), anything=('her', ((13.82, 14.74),), 0, 1),
    changed=('friend', ((.18, 1.16), (1.64, 2.98)), .20, 1),
    crowd_aunty=('aunties', ((7.12, 10.02),), 0, 1), crowd_aunty2=('aunties', ((10.93, 13.86),), 0, .93), crowd_man=('men', ((7.70, 10.36),), 0, 1), crowd_man2=('men', ((10.98, 14.12),), 0, .92), crowd_women=('women', ((8.49, 11.50),), 0, .96),
    hush_aunty=('aunties', ((14.80, 19.39),), 0, 1), hush_aunty2=('aunties', ((20.43, 24.06),), 0, .93), hush_man=('men', ((14.76, 18.08),), 0, 1), hush_man2=('men', ((18.82, 21.83),), 0, .92), hush_women=('women', ((12.22, 16.38),), 0, .96))
raw = {}
def sh(x, chain): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-i', '-', '-af', chain, '-f', 'f32le', '-ar', str(R), '-ac', '1', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
def take(name, longest=None):
    f, cuts, gap, pitch = CLIPS[name]
    if f not in raw: raw[f] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{DIR}/{f}.mp3', '-af', 'highpass=f=80', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
    o = []
    for i, (a, b) in enumerate(cuts): x = raw[f][int(a * R):int(b * R)].copy(); n, m = int(.008 * R), int(.05 * R); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m) ** 1.5; o += ([np.zeros(int(gap * R))] if i else []) + [x]
    x = np.concatenate(o); pace = max(1, len(x) / R / longest) if longest else 1
    if pitch != 1 or pace > 1.005: x = sh(x, (f'asetrate={int(R * pitch)},aresample={R},atempo={pace / pitch:.4f}' if pitch != 1 else f'atempo={pace:.4f}'))
    e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')); x = x * np.minimum((.16 / np.maximum(e, 1e-4)) ** .45, 3.5) * (e > 1e-4); e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')); x = np.tanh(x * .26 / np.sqrt(np.mean(e[e > e.max() * .25] ** 2)) * 1.1)      # quiet and loud words brought together
    return x, pace
