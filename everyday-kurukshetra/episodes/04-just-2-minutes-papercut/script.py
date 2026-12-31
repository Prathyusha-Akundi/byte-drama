# Episode 4 again, in papercut. Words, voices, timing and captions come from the first version, so change them there.
# Only the opening is new: she is working, and the phone rings.
# Approved exceptions: rule 7 (the hook caption comes at 1.3s, after the phone rings), 60 seconds, verse at 28 seconds.
import runpy
from pathlib import Path
FIRST = "04-just-2-minutes"
globals().update({k: v for k, v in runpy.run_path(Path(__file__).parent.parent / FIRST / "script.py").items() if not k.startswith("__")})
STYLE = "papercut"
THUMB = [("SHE'S", 390, 520, "#ffffff"), ("BUSY.", 880, 590, "#ffd628")]  # words, top, size, colour
LINES = [(*l[:3], l[3] and (f"../{FIRST}/{l[3][0]}", *l[3][1:]), *l[4:]) for l in LINES]
LINES.insert(0, ("hook", "ring", "", None, 1.15, []))
first_beats = beats


def beats(t): return {**first_beats(t), "ring1": .5}
