# "Sorry", the shorter cut, after feedback on 2 January 2027. It uses the pictures and voices of ../sorry, the full version, and only leaves parts out.
import runpy
from pathlib import Path
full = runpy.run_path(Path(__file__).parent / "../sorry/script.py")
globals().update({k: full[k] for k in ("STYLE", "SANSKRIT", "GLOSS", "EVEN", "LEAD", "WAIVED", "WIPES", "TEXTS", "silences")})
THUMB = [("SORRY...", 365, 500, "#ffffff"), ("WHEN WILL YOU", 878, 330, "#ffd628"), ("PAY ME BACK?", 1243, 360, "#ffd628")]

# the poses left out, 12 a second: first one out, first one back in
CUTS = [(94, 185),   # the whole "Two days later" exchange
        (272, 306),  # "What if she gets angry with me?" The paper sweep now lands on her worried face
        (889, 904)]  # "It's really urgent." Her head turn stays, as a breath
new = lambda p: p - sum(min(max(p - a, 0), b - a) for a, b in CUTS)  # a pose or moment of the full film -> here
def old(n):
    for a, b in CUTS: n += (b - a) * (n >= a)
    return n
at = lambda t: new(t * 12) / 12
END = at(full["END"])

ROWS = []
for start, shot, name, words, (file, a, z), caption, more in full["ROWS"]:
    if name in ("check", "week", "what"): continue
    f = "../sorry/" + file
    if name == "hi":  # two lines now, without the one between them
        ROWS += [(at(start), shot, "hi", "Hi! Long time, yaar! Listen, can you send me fifteen thousand?", (f, a, 21.60), caption[:3], more[:2]),
                 (at(start + 23.20 - a), shot, "together", "I'll return everything together, pakka!", (f, 23.20, z), caption[4:], (more[4] - 23.20 + a,))]
    else: ROWS.append((at(start), shot, name, words, (f, a, z), caption, more))
NEXT = [r[0] for r in ROWS[1:]] + [END]
LINES = [(shot, name, words, clip, round(after - start - (clip[2] - clip[1]), 3), cap) for (start, shot, name, words, clip, cap, _), after in zip(ROWS, NEXT)]
CAPTION_AT = {name: tuple(start + x for x in more) for start, _, name, *_, more in ROWS if more}
RAISE = full["RAISE"] | dict(together=712)
LABELS = [("ask3", 1.1, "Ten days later"), ("ask4", 1.6, "One month later"), ("sweet", 1.1, "Three months later")]  # "One month later" stays over "Hey, sorry..."


def beats(t): return {k: at(x) for k, x in full["beats"](t).items() if k not in ("ask2", "auto", "freeze", "undo")}
