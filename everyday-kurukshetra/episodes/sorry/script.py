# "Sorry". Valmiki Ramayana 4.30.71: never the Gita. Style: papercut. The story is in screenplay.md.
STYLE = "papercut"
SANSKRIT = ["आशां संश्रुत्य यो हन्ति स लोके पुरुषाधमः"]  # the second half of the verse. Shown small while Dadi tells the story; nobody recites it
THUMB = [("SORRY...", 370, 620, "#ffffff"), ("MY ₹5,000?", 1010, 350, "#ffd628")]
GLOSS = "his promise"
EVEN = .7  # quiet lines come up, but keep some of their own loudness
LEAD = 0
END = 1109 / 12
WAIVED = ("shorts 2.1", "shorts 4.1")  # by the owner, 2 January 2027: any length; trims A to C made after the rough cut, and the whole Sanskrit line on screen
THOUGHTS = dict(what=1)

# start, shot, name, spoken words, clip (file, from, to), caption (* marks the highlight), seconds into the line when the 2nd, 3rd... caption starts
ROWS = [
    (0.00, "ask1", "ask", "Sorry to ask...", ("asks", .07, 1.44), ["Sorry to ask...\n*my ₹5,000?*"], ()),
    (1.37, "ask1", "know", "just wanted to know when you can pay back the five thousand?", ("asks", 1.44, 4.95), ["just wanted\nto know", "when you can\n*pay back*", "the\n*five thousand?*"], (1.24, 2.46)),
    (4.95, "shop", "tomorrow", "Oh yes! I'll send it tomorrow, pakka!", ("riya", 0, 2.72), ["Oh yes!", "I'll send it\n*tomorrow,*", "*pakka!*"], (.98, 2.20)),
    (8.10, "ask2", "check", "Hey, just checking if you can pay now... sorry to bother you.", ("asks", 5.86, 9.50), ["Hey, just checking", "if you can\npay now...", "*sorry*\nto bother you."], (1.22, 2.62)),
    (12.00, "auto", "week", "Arre, I forgot! Next week, pakka.", ("riya", 3.95, 7.25), ["Arre, I forgot!", "*Next week,*", "pakka."], (2.03, 2.90)),
    (15.80, "ask3", "mind", "Sorry, don't mind me asking again... it's not easy for me to ask. Any update on the money?", ("asks", 10.42, 16.05), ["Sorry,", "don't mind me\nasking again...", "it's *not easy*", "for me to ask.", "Any update\non *the money?*"], (.84, 2.62, 3.22, 4.46)),
    (23.667, "ask4", "what", "What if she gets angry with me?", ("her", 19.74, 21.45), ["What if she gets", "*angry* with me?"], (.66,)),
    (25.85, "ask4", "month", "Hey, sorry... it's been a month now. Can you please check?", ("asks", 17.12, 21.28), ["Hey, *sorry...*", "it's been\n*a month* now.", "Can you\n*please* check?"], (1.48, 3.14)),
    (31.75, "snap", "why", "Why are you torturing me like this? It's just five thousand! I didn't know you were such a miser. I'll give it when I can, okay?", ("riya", 8.22, 16.00), ["Why are you\n*torturing me*", "like this?", "It's *just*\nfive thousand!", "I didn't know you", "were such\n*a miser.*", "I'll give it", "when I can, okay?"], (1.38, 2.22, 4.14, 4.72, 6.18, 6.70)),
    (43.35, "read", "story", "Rama helped Sugriva win back his kingdom. Sugriva promised to help him... and forgot.", ("rama_dadi", .05, 7.50), ["Rama helped Sugriva", "win back *his kingdom.*", "Sugriva promised", "to *help him...*", "*and forgot.*"], (1.85, 3.62, 4.98, 6.28)),
    (51.20, "boy", "asked", "Did Rama say sorry for asking in return?", ("rama_chintu", .20, 2.98), ["Did Rama\nsay *sorry*", "for asking\nin return?"], (1.46,)),
    (54.35, "dadi", "laughs", "(she laughs)", ("rama_dadi", 8.42, 9.30), [], ()),
    (55.50, "reach", "answer", "Sorry? No! He reminded him of his promise.", ("rama_dadi", 9.30, 13.88), ["*Sorry?*", "No!", "He reminded him", "of *his promise.*"], (.98, 2.18, 3.48)),
    (62.00, "answer", "promise", "You made a promise. I only reminded you.", ("promise", .12, 3.50), ["You made\na *promise.*", "I only\n*reminded you.*"], (1.90,)),
    (68.967, "sweet", "hi", "Hi! Long time, yaar! Listen, can you send me fifteen thousand? It's really urgent. I'll return everything together, pakka!", ("riya", 16.85, 25.25), ["Hi! Long time, yaar!", "Listen, can you\nsend me", "*fifteen thousand?*", "It's really urgent.", "I'll return everything\n*together,*", "*pakka!*"], (2.44, 3.58, 4.84, 6.36, 7.98)),
    (78.067, "cant", "cant", "I can't.", ("cant", 7.42, 8.35), ["*I can't.*"], ()),
    (79.367, "drop", "serious", "Seriously? You're still stuck on that five thousand? So money is more important than our friendship?", ("riya", 25.95, 31.85), ["*Seriously?*", "You're still stuck", "on that\nfive thousand?", "So *money*\nis more important", "than our\n*friendship?*"], (1.28, 2.12, 3.56, 4.90)),
    (85.90, "are", "are", "Promises are.", ("are", 6.72, 7.86), ["*Promises are.*"], ()),
]
NEXT = [r[0] for r in ROWS[1:]] + [END]
LINES = [(shot, name, words, clip, round(after - at - (clip[2] - clip[1]), 3), cap) for (at, shot, name, words, clip, cap, _), after in zip(ROWS, NEXT)]
CAPTION_AT = {name: tuple(at + x for x in more) for at, _, name, *_, more in ROWS if more}
RAISE = {k: 712 for k in ("ask", "know", "tomorrow", "check", "week", "mind", "what", "month", "why", "asked", "answer", "promise", "hi", "cant", "serious", "are")} | dict(story=528)  # above the head in close shots
LABELS = [("ask2", 1.4, "Two days later"), ("ask3", 1.1, "Ten days later"), ("ask4", .98, "One month later"), ("sweet", 1.1, "Three months later")]
WIPES = ("ask4", "sweet")  # a paper sheet sweeps across these two cuts


def beats(t):
    f = lambda n: n / 12  # shots change on a pose
    on = lambda x: f(round(x * 12))
    return dict(ask1=0, falter=on(1.25), on=on(1.55), amount=on(3.80), send=on(4.70), shop=f(59), ask2=f(94), auto=f(142), ask3=f(185), up1=f(259), ask4=f(272), freeze=f(282), undo=f(306), sent4=f(359),
                dinner=f(363), snap=f(380), frozen=f(475), sorry=f(499), read=f(518), tell=f(563), boy=f(612), dadi=f(650), reach=f(666), fold=f(726), answer=f(742), sent5=f(785), card=f(793), press=f(803), sweet=f(826), cant=f(930), drop=f(951), are=f(1024), up2=f(1051), join=f(1068), end=END)


def silences(t, b): return []  # the quiet moment is beats()["frozen"]: the music drops out there, and only Dadi's murmur and a page stay, see sound.py


def TEXTS(t, b):
    """Our own verse and credit: this film is not from the Gita."""
    gold = ("ffd592", "ffb04a"); a, z = t["story"].a, b.boy
    return [(a, z, (["आशां संश्रुत्य यो हन्ति", "स लोके पुरुषाधमः"], "tiro.ttf", 48, 342, 60), dict(colours=gold, lang="sa", outline=5)),
            (a, z, (["Valmiki Ramayana 4.30.71"], "cg700.ttf", 38, 462, 0), dict(outline=5)),
            (b.end - 1.9, b.end, (["A modern reflection, inspired by", "the Valmiki Ramayana"], "cg700.ttf", 54, 346, 64), dict(outline=5))]
