# Episode 4: Garam Garam. Bhagavad Gita 3.21.
REF = "3.21"
SANSKRIT = ["प्रमाणं"]  # one word on screen; the full verse is in youtube.md
GLOSS = "the standard"
THUMB = [("ONE MORE!", 390, 500, "#ffffff"), ("ALONE.", 2920, 600, "#ffd628")]  # words, top, size, colour
# inside her head: these lines get an echo of this strength, spoken lines don't. Her firm lines need less, or they sound doubled
THOUGHTS = dict(amma=1, alone=1, me=.7, fear=.8, his=.5, stop=.5)
EVEN = .75  # her softest lines carry the story, so bring them up
WAIVED = ("rule 1:",)  # approved: the story runs 55-75 seconds

# shot, name, spoken words, clip (file, from, to), pause after, caption (* marks the highlight; a list shows in turn)
# No clip = an acted moment that lasts for the pause.
LINES = [
    ("stove", "more", "One more! Garam garam!", ("aunty", .02, 2.12), .1, "One more!\n*Garam garam!*"),
    ("serve", "serve", "", None, .5, []),
    ("serve", "amma", "Amma always did this.", ("her", .14, 2.12), .3, "*Amma* always\ndid this."),
    ("bubble", "bubble", "", None, 1.0, []),
    ("then", "then", "", None, 1.5, []),
    ("girl", "girl", "", None, 1.6, []),
    ("match", "match", "", None, 1.0, []),
    ("dark", "alone", "Everyone is here... and I'm alone.", ("her", 3.46, 6.08), .55, ["Everyone is here...", "and I'm *alone.*"]),
    ("verse", "gita", "The Gita says", ("narrator", .02, 1.1), .2, "The Gita says"),
    ("verse", "follow", "people follow the standard set by those they look up to.", ("narrator", 1.34, 4.46), .4, ["people follow\nthe *standard*", "set by those they\n*look up to.*"]),
    ("notice", "notice", "", None, 1.3, []),
    ("me", "me", "That was me, watching Amma.", ("her", 7.4, 9.5), .1, ["That was *me,*", "watching Amma."]),
    ("drop", "drop", "", None, 1.0, []),
    ("back", "again", "Can I get one more?", ("aunty2", .08, 1.3), .5, "Can I get\n*one more?*"),
    ("fear", "fear", "If I ask him... what will they say?", ("her", 10.62, 13.1), .25, ["If I ask him...", "what will *they* say?"]),
    ("decide", "his", "But it's his responsibility too.", ("her2", .08, 2.32), .5, "But it's *his*\nresponsibility too."),
    ("resolve", "stop", "I will not do this alone anymore.", ("her2", 3.86, 6.1), .6, ["I will not do this", "*alone* anymore."]),
    ("turn", "dear", "Dear!", ("her3", .08, .8), .35, "*Dear!*"),
    ("turn", "come", "Come, roll the rotis.", ("her", 20.76, 22.3), .1, "Come, *roll* the rotis."),
    ("turn", "cook", "I'll cook them.", ("her", 22.54, 23.34), .1, "I'll cook them."),
    ("freeze", "freeze", "", None, 1.0, []),
    ("haan", "haan", "Haan... Coming.", ("him", .06, 1.68), .7, "...*Haan.* Coming."),
    ("roll", "roll", "", None, 2.6, []),
    ("map", "map", "", None, 3.0, []),
    ("wait", "wait", "We'll wait. Let's all eat together.", ("aunty", 6.0, 8.42), .4, ["We'll wait.", "Let's all eat\n*together.*"]),
    ("sit", "sit", "", None, 2.8, []),
    ("awe", "awe", "", None, 4.4, []),
]


def beats(t):
    """Moments that both the picture and the sound need."""
    return dict(
        dark=t["alone"].a + .3,       # the table starts to fade
        see=t["notice"].a + .35,      # her eyes find the girl
        flame=t["his"].b - .3,        # she lowers the flame
        stand=t["haan"].a + 1.0,      # he gets up
        show=t["map"].a + .35,        # he holds up his roti
        laugh=t["map"].a + .9,
    )


def silences(t, b):
    return [(t["cook"].b + .02, t["haan"].a - .02)]
