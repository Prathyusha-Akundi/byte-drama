# Episode 2: You Won the Argument. You Lost the Day. Bhagavad Gita 5.23.
REF = "5.23"
SANSKRIT = ["शक्नोतीहैव यः सोढुं", "प्राक्शरीरविमोक्षणात् ।", "कामक्रोधोद्भवं *वेगं*", "स युक्तः स सुखी नरः ॥"]
THUMB = [("DON'T", 200, 640, "#ffffff"), ("HIT SEND", 860, 540, "#ffd628")]  # words, top, size, colour

# shot, name, spoken words, clip (file, from, to), pause after, caption (* marks the highlight; a list shows in turn)
# No clip = an acted moment that lasts for the pause.
LINES = [
    ("hook", "good", "This is the perfect reply.", ("her4", .05, 2.25), .05, "This is the\n*perfect reply.*"),
    ("win", "win", "", None, .45, []),
    ("win", "won", "I win!", ("her5", .15, 1.2), .05, "I *win!*"),
    ("fight", "fight", "", None, 2.8, []),
    ("alone", "said", "I should've said that!", ("her3", .06, 1.48), .2, "I should've said *that!*"),
    ("alone", "why", "Why didn't I say that?", ("her3", 2.95, 4.45), .3, "Why didn't I\nsay *that?*"),
    ("cost", "day", "You lost the whole day.", ("narrator2", .08, 1.65), .15, "You lost\n*the whole day.*"),
    ("cost", "gone", "Eighty-six thousand seconds, gone.", ("narrator2", 2.38, 4.98), .4, "Eighty-six thousand\nseconds... *gone.*"),
    ("verse", "vega", "The Gita calls it vega.", ("narrator", 7.98, 9.88), .3, "The Gita calls it *vega.*"),
    ("verse", "rush", "The rush born of desire and anger.", ("narrator", 10.24, 12.84), .3, "The rush born of\n*desire and anger.*"),
    ("verse", "yogi", "Whoever can withstand it, in this life, is a yogi, and is happy.", ("narrator", 13.2, 18.05), .5,
     ["Whoever can\nwithstand it,", "in this life,", "is a yogi, and is happy."]),
    ("rewind", "same", "Same morning. Eighty-six thousand, still yours.", ("narrator", 18.64, 21.85), .2,
     ["Same morning.", "Eighty-six thousand,\n*still yours.*"]),
    ("again", "again", "", None, 1.1, []),
    ("send", "send", "", None, 2.4, []),
    ("mute", "mute", "", None, 2.9, []),
    ("walk", "walk", "", None, 1.6, []),
    ("walk", "should", "I should've...", ("her2", 2.5, 3.55), 1.0, "I should've..."),
    ("walk", "ginger", "added more ginger.", ("her", 6.6, 8.45), 2.2, "...added more *ginger.*"),
]


def beats(t):
    """Moments that both the picture and the sound need."""
    fight, mute = t["fight"].a, t["mute"].a
    return dict(
        sent=t["win"].a + .25,
        bubbles=[fight + 2.2 * (i / 12) ** .7 for i in range(12)],
        boil=fight + 1.4,                   # the milk goes over
        rewound=t["same"].a + 1.7,          # back at the morning
        insult=t["again"].a + .1,
        muted=mute + .75,
        low=mute + 1.75,                    # she turns the flame down
    )


def silences(t, b):
    return [(t["gone"].b + .02, t["vega"].a), (t["send"].a, t["mute"].a)]
