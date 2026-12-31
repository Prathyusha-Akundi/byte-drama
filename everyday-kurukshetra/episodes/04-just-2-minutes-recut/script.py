# Episode 4 rebuilt: Just 2 Minutes. Bhagavad Gita 3.35. Style: papercut. The plan is in plan.md.
# The recordings are the first version's, except friend4 (the new opening line) and her3 ("Done.").
STYLE = "papercut"
REF = "3.35"
SANSKRIT = ["स्वधर्मः"]  # one word on screen; the full verse goes in youtube.md
ROMAN = "Svadharmah"  # the same word in English letters
GLOSS = "your own duty"
GLOSS_SIZE = 72
VERSE_X = 304  # the verse words stand to her left
THUMB = [("JUST", 380, 340, "#ffffff"), ("2 MINUTES?", 714, 430, "#ffd628")]  # words, top, size, colour
THOUGHTS = dict(busy=1, team=1)  # inside her head: echo strength
EVEN = 1
LEAD = 0  # the colleague is already speaking in frame 1
END = 48.25
CREDIT = 45.75  # the credit line comes in with the last shot
RAISE = dict(done=165)  # "Done." stands between her face and the report
WAIVED = ("shorts 5.2: caption too long in 'ask",)  # the opening line, 7 words on two lines: approved wording
F = "../04-just-2-minutes/"

# start, shot, name, spoken words, clip (file, from, to), caption (* marks the highlight)
ROWS = [
    (0.00, "open", "ask", "Help me fix this? Just 2 minutes!", ("friend4", .15, 2.60), "Help me fix this?\n*Just 2 minutes!*"),
    (3.28, "doubt", "busy", "If I say I'm busy...", ("her", .10, 1.72), "If I say I'm *busy...*"),
    (5.02, "team", "team", "I'm not a team player.", ("her", 2.11, 3.41), "I'm not a\n*team player.*"),
    (6.42, "yes", "course", "Of course!", ("her", 4.39, 5.29), "*Of course!*"),
    (7.38, "life", "life", "You're a lifesaver!", ("friend", 4.04, 5.67), "You're a *lifesaver!*"),
    (9.62, "more", "more", "One more thing?", ("friend", 6.53, 7.42), "One *more* thing?"),
    (11.60, "last", "last", "Last one, promise!", ("friend", 8.40, 10.00), "*Last one,* promise!"),
    (13.35, "update", "update", "So, updates from both of you?", ("manager2", .11, 1.99), ["So, updates", "from *both* of you?"]),
    (15.38, "meet", "fixed", "I fixed it!", ("friend", 10.97, 12.01), "*I* fixed it!"),
    (16.75, "boss", "report", "And your report?", ("manager", .07, 1.33), "And *your* report?"),
    (18.95, "fall", "still", "...Still working on it.", ("her2", 3.90, 4.85), "...Still working on it."),
    (20.05, "reveal", "gita", "The Gita says:", ("narrator", .07, 1.20), "The Gita says"),
    (21.40, "verse", "own", "your own duty,", ("narrator", 1.86, 3.00), "*your own* duty,"),
    (22.56, "verse", "imperfect", "done imperfectly,", ("narrator", 3.26, 4.54), "done imperfectly,"),
    (23.86, "verse", "better", "is better than another's,", ("narrator", 5.02, 6.52), "is better than\n*another's,*"),
    (25.38, "verse", "perfect", "done perfectly.", ("narrator", 6.72, 7.70), "done perfectly."),
    (28.60, "again", "ask2", "Just 2 minutes!", ("friend4", 1.37, 2.60), "*Just 2 minutes!*"),
    (31.42, "answer", "middle", "I'm in the middle of something.", ("her", 12.10, 13.50), ["I'm in the *middle*", "of something."]),
    (32.95, "answer2", "send", "Send me what you've tried.", ("her", 14.00, 15.10), ["Send me what", "*you've* tried."]),
    (34.22, "answer3", "four", "I'll call you at 4.", ("her", 15.54, 16.53), "I'll call you *at 4.*"),
    (35.50, "hush", "oh", "Oh... okay.", ("friend2", .81, 2.32), "Oh... okay."),
    (39.95, "four", "good", "Is now good?", ("friend", 15.28, 16.44), "Is *now* good?"),
    (41.36, "four", "yes", "Now is good.", ("her", 18.12, 18.84), "*Now* is good."),
    (42.62, "meet2", "fixed2", "I fixed it!", ("friend", 10.97, 12.01), "I *fixed* it!"),
    (44.00, "boss2", "report2", "And your report?", ("manager", .07, 1.33), "And *your* report?"),
    (46.20, "end", "done", "Done.", ("her3", 0.285, 0.82), "*Done.*"),
]
NEXT = [r[0] for r in ROWS[1:]] + [END]
LINES = [(shot, name, words, clip and (clip[0] if clip[0] in ("friend4", "her3") else F + clip[0], *clip[1:]), round(after - at - (clip[2] - clip[1]), 3), cap) for (at, shot, name, words, clip, cap), after in zip(ROWS, NEXT)]

# the rewind: frames on screen, then the earlier seconds it runs back over. The cards spring up over her report again and drop off one by one
# (red, gold, morning); the last entry is the clock spinning back, drawn for this moment, so it runs forwards.
REWIND = [(12, 21.5, 20.1), (5, 12.0, 11.42), (5, 9.9, 9.15), (4, 8.4, 7.5), (12, 664 / 24, 676 / 24)]


def beats(t):  # on whole frames, so a caption never stays over the next shot
    return {k: round(x * 24) / 24 for k, x in dict(doubt=3.17, team=4.92, yes=6.33, life=7.33, noon=9.08, tired=10.83, last=11.42, update=13.25, meet=15.33, boss=16.67, fall=18.08, reveal=20.0, verse=21.58, back=638 / 24, spin=664 / 24, again=28.167, stop=29.917, answer=31.42, answer2=32.92, answer3=34.17, hush=35.25, done=37.083, four=39.75, meet2=42.5, boss2=43.917, end=45.417).items()}


def silences(t, b): return []  # her silences keep a faint room sound: see sound.py
