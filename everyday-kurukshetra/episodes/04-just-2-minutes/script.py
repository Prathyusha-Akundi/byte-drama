# Episode 4: Just 2 Minutes. Bhagavad Gita 3.35. Style: indian_anime.
STYLE = "indian_anime"
REF = "3.35"
SANSKRIT = ["स्वधर्मः"]  # one word on screen; the full verse is in youtube.md
ROMAN = "Svadharmah"  # the same word in English letters
GLOSS = "your own duty"
THUMB = [("SHE'S BUSY.", 3130, 453, "#ffd628")]  # words, top, size, colour
THOUGHTS = dict(busy=1, team=1, help=.6, drop=.5)  # inside her head: echo strength. Her firm thoughts need less
EVEN = .7
WAIVED = ("rule 1:", "rule 4: the verse starts")  # approved: 59 seconds, verse at 27 seconds

# shot, name, spoken words, clip (file, from, to), pause after, caption (* marks the highlight; a list shows in turn)
# No clip = an acted moment that lasts for the pause.
LINES = [
    ("hook", "stuck", "I'm stuck on this task!", ("friend3", .06, 1.86), .15, "I'm *stuck* on this task!"),
    ("plea", "please", "Can you please help me fix it?", ("friend3", 2.02, 3.9), .15, "Can you please\nhelp me *fix it?*"),
    ("ask", "ask", "Just 2 minutes?", ("friend3", 4.44, 5.92), .3, "Just *2 minutes?*"),
    ("doubt", "busy", "If I say I'm busy...", ("her", .1, 1.7), .2, "If I say I'm *busy...*"),
    ("doubt", "team", "I'm not a team player.", ("her", 2.14, 3.4), .35, "I'm not a\n*team player.*"),
    ("yes", "course", "Of course!", ("her", 4.39, 5.27), .45, "*Of course!*"),
    ("life", "life", "You're a lifesaver!", ("friend", 4.04, 5.7), .2, "You're a *lifesaver!*"),
    ("noon", "noon", "", None, 1.45, []),
    ("more", "more", "One more thing?", ("friend", 6.52, 7.4), .4, "One *more* thing?"),
    ("late", "late", "", None, 1.5, []),
    ("last", "last", "Last one, promise!", ("friend", 8.4, 10.02), .6, "*Last one,* promise!"),
    ("update", "update", "So, updates from both of you?", ("manager2", .14, 2.12), .2, "So, updates\nfrom *both* of you?"),
    ("meet", "fixed", "I fixed it!", ("friend", 10.96, 12.05), .5, "*I* fixed it!"),
    ("boss", "report", "And your report?", ("manager", .1, 1.5), .3, "And *your* report?"),
    ("fall", "fall", "", None, .9, []),
    ("fall", "still", "...Still working on it.", ("her2", 3.88, 4.86), .5, "...Still working on it."),
    ("verse", "gita", "The Gita says:", ("narrator", .06, 1.22), .15, "The Gita says"),
    ("verse", "duty", "your own duty, done imperfectly,", ("narrator", 1.84, 4.57), .3, ["*your own* duty,", "done imperfectly,"]),
    ("verse", "better", "is better than another's, done perfectly.", ("narrator", 5.0, 7.72), .55, ["is better than\nanother's,", "done perfectly."]),
    ("hot", "hot", "", None, 1.3, []),
    ("reach", "help", "I can help...", ("her", 8.6, 9.46), .35, "I can *help...*"),
    ("choose", "drop", "without dropping everything.", ("her", 9.67, 11.05), .5, "without dropping\n*everything.*"),
    ("answer", "middle", "I'm in the middle of something.", ("her", 12.09, 13.54), .25, "I'm in the *middle*\nof something."),
    ("answer", "send", "Send me what you've tried.", ("her", 13.99, 15.13), .25, "Send me what\n*you've* tried."),
    ("answer", "four", "I'll call you at 4.", ("her", 15.53, 16.54), .1, "I'll call you *at 4.*"),
    ("hush", "hush", "", None, 1.0, []),
    ("hush", "oh", "Oh... okay.", ("friend2", .78, 2.32), .45, "Oh... okay."),
    ("work", "work", "", None, 1.25, []),
    ("sip", "sip", "", None, 1.7, []),
    ("done", "done", "", None, 2.15, []),
    ("breathe", "breathe", "", None, 1.4, []),
    ("clock", "clock", "", None, 1.3, []),
    ("now", "now", "Is now a good time?", ("friend", 15.28, 16.5), .4, "Is *now* a good time?"),
    ("good", "yes", "Yes.", ("her", 17.36, 17.93), .2, "Yes."),
    ("good", "good", "Now is good.", ("her", 18.12, 18.85), 2.3, "*Now* is good."),
]


def beats(t):
    """Moments that both the picture and the sound need."""
    return dict(
        ring1=0, pick1=t["please"].a - .1,
        ring2=t["noon"].a + .8, ring3=t["late"].a + .7,
        shut1=t["duty"].a + .25, shut2=t["duty"].b - .9, shut3=t["better"].a + .5,   # the call windows close, one by one
        clear=t["better"].b - .2,                                                    # only her report is left
        ring4=t["hot"].a + .8, pick4=t["drop"].b + .2,
        full=t["done"].a + 1.5, close=t["done"].a + 1.95,                            # 100%, then she closes the report
        ring5=t["clock"].a + .7,
    )


def silences(t, b):
    return [(t["four"].b + .05, t["oh"].a - .02)]
