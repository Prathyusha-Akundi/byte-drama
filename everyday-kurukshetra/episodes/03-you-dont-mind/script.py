# Episode 3: You Don't Mind, No? Bhagavad Gita 17.21.
REF = "17.21"
SANSKRIT = ["परिक्लिष्टं"]  # one word on screen; the full verse is in youtube.md
THUMB = [("SHE", 200, 640, "#ffffff"), ("MINDS.", 860, 640, "#ffd628")]  # words, top, size, colour
WAIVED = ("rule 1:", "rule 4: the verse starts")  # approved: her thoughts matter more than the length here

# shot, name, spoken words, clip (file, from, to), pause after, caption (* marks the highlight; a list shows in turn)
# No clip = an acted moment that lasts for the pause.
LINES = [
    ("ask", "ask", "Can I wear this? You don't mind, no?", ("guest", .04, 2.36), .05, ["Can I wear *this?*", "You don't mind, *no?*"]),
    ("no", "no", "If I say no...", ("her4", .06, 1.6), .05, "If I say *no...*"),
    ("no", "selfish", "I'm selfish.", ("her3", 1.3, 2.63), .15, "I'm *selfish.*"),
    ("cold", "cold", "What if she stops talking to me?", ("her4", 3.44, 5.2), .15, "What if she stops\n*talking to me?*"),
    ("yes", "yes", "But if I say yes...", ("her4", 5.8, 7.4), .02, "But if I say *yes...*"),
    ("yes", "like", "she'll like me!", ("her4", 7.42, 8.42), .02, "she'll *like* me!"),
    ("praise", "adore", "She'll praise me!", ("her4", 8.42, 9.72), .02, "She'll *praise* me!"),
    ("praise", "heart", "Everyone will say, Such a good heart!", ("her4", 9.8, 12.1), .05, ["Everyone will say,", "“Such a *good heart!*”"]),
    ("give", "give", "Of course not! Take it!", ("her2", .04, 2.1), .6, ["Of course not!", "Take it!"]),
    ("party", "praise", "What a lovely dress!", ("friend", .12, 2.1), .12, "What a lovely\n*dress!*"),
    ("party", "thanks", "Thank you!", ("guest", 3.24, 4.42), .05, "Thank you!"),
    ("crush", "crush", "", None, 1.1, []),
    ("verse", "gita", "The Gita calls it pariklishtam.", ("narrator", .15, 2.22), .02, "The Gita calls it\n*pariklishtam.*"),
    ("verse", "giving", "Giving unwillingly.", ("narrator", 2.36, 3.64), .02, "Giving *unwillingly.*"),
    ("verse", "hoping", "And hoping for something back.", ("narrator", 3.72, 5.2), .1, "And hoping for\nsomething *back.*"),
    ("rewind", "rewind", "", None, 1.25, []),
    ("again", "again", "You don't mind, no?", ("guest", 5.24, 6.34), .05, "You don't mind, *no?*"),
    ("fear", "fear", "If I say no, she'll think I'm selfish.", ("her5", .04, 2.95), .1, ["If I say no,", "she'll think\nI'm *selfish.*"]),
    ("fake", "fake", "But if I say yes...", ("her5", 3.2, 4.85), .02, "But if I say *yes...*"),
    ("fake", "mean", "I won't mean it.", ("her5", 5.02, 6.15), .1, "I won't *mean* it."),
    ("mirror", "planned", "I planned to wear this.", ("her5", 6.4, 7.75), .1, "*I* planned to\nwear this."),
    ("mirror", "happy", "I won't be happy.", ("her5", 7.88, 9.0), .1, "I won't be *happy.*"),
    ("enough", "enough", "I can't keep hurting myself to please others.", ("her5", 9.18, 12.0), .05, ["I can't keep\n*hurting myself*", "to please others."]),
    ("breath", "breath", "", None, .7, []),
    ("stand", "stand", "No.", ("her5", 12.22, 12.95), .15, "*No.*"),
    ("stand", "fine", "That's not selfish.", ("her5", 12.98, 14.2), .3, "That's *not* selfish."),
    ("mind", "mind", "Sorry, I planned to wear this today.", ("her5", 14.9, 17.2), .15, ["*Sorry,*", "I planned to\nwear this today."]),
    ("okay", "okay", "Oh. Okay!", ("guest", 7.16, 8.39), 1.1, "Oh. *Okay!*"),
    ("end", "arrive", "", None, 1.3, []),
    ("end", "praised", "What a lovely dress!", ("friend", 3.08, 5.03), .15, "What a lovely\n*dress!*"),
    ("end", "thankyou", "Thank you.", ("her2", 7.4, 8.31), 1.7, "Thank you."),
]


def beats(t):
    """Moments that both the picture and the sound need."""
    return dict(
        hold=t["give"].a + 1.28,      # close-up: her fingers stay on the dress
        slip=t["give"].b + .2,        # the dress leaves them
        crumple=t["crush"].a + .45,
        leave=[t["gita"].a + .7 + i * .72 for i in range(5)],  # the clapping people go, one by one
        pop=t["stand"].b,             # her "No." bursts the imagined crowd
        pick=t["okay"].b + .1,        # the guest takes the teal dress
        aside=t["arrive"].a + .75,    # she steps aside, sure it is for the guest again
    )


def silences(t, b):
    return [(b["crumple"] + .3, t["gita"].a), (t["breath"].a, t["stand"].a)]
