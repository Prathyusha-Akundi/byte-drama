# The same music and effects as the first version, plus her typing before the phone rings.
import runpy
from pathlib import Path
first = runpy.run_path(Path(__file__).parent.parent / "04-just-2-minutes" / "sound.py")


def score(music, fx, t, b, dur):
    first["score"](music, fx, t, b, dur); first["typing"](fx, 0, b["ring1"] - .05, .3)
