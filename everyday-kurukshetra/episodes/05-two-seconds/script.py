# Episode 5: Two Seconds. Bhagavad Gita 17.16. Style: papercut.
STYLE = "papercut"
REF = "17.16"
SANSKRIT = ["मौनम्"]  # one word on screen; the full verse goes in youtube.md
ROMAN = "Maunam"  # the same word in English letters
GLOSS = "silence"
VERSE_X = 288  # the verse words stand to her left, so her face and the caption stay clear
THUMB = [("LEND ME", 380, 390, "#ffffff"), ("₹10,000?", 770, 520, "#ffd628")]
THOUGHTS = dict(upset=1, say=1, say2=1, answered=.6, that=.7)  # inside her head: echo strength
EVEN = 1
LEAD = 0  # the friend is already speaking in frame 1
END = 43.0

# start, shot, name, spoken words, clip (file, from, to), caption (* marks the highlight)
ROWS = [
    (0.00, "ask", "ask", "Can you lend me ten thousand?", ("friend", .03, 1.38), "Can you lend me\n*₹10,000?*"),
    (1.75, "ask", "um", "Um...", ("her3", .18, .82), "Um..."),
    (2.40, "ask", "no", "I can't this time!", ("her3", 1.57, 2.76), "I *can't* this time."),
    (4.70, "quiet", "upset", "She's upset!", ("her3", 3.63, 4.53), "She's upset!"),
    (5.66, "quiet", "say", "Say something!", ("her3", 4.99, 5.90), "*Say something!*"),
    (6.70, "one", "upi", "My UPI isn't working!", ("her3", 6.72, 8.68), "My *UPI* isn't working!"),
    (8.75, "one", "cash", "Cash is fine!", ("friend", 2.64, 3.56), "*Cash* is fine!"),
    (10.00, "two", "actually", "Actually...", ("her3", 9.45, 10.07), "Actually..."),
    (10.90, "two", "rent", "this is for my rent,", ("her3", 10.07, 11.28), "this is for\n*my rent,*"),
    (12.30, "two", "sunday", "due this Sunday!", ("her3", 11.28, 12.28), "due this *Sunday!*"),
    (13.42, "two", "friday", "I'll return it Friday!", ("friend2", 0, 1.09), "I'll return it\n*Friday!*"),
    (14.85, "three", "salary", "And my salary is late!", ("her3", 12.95, 14.38), "And my *salary*\nis late!"),
    (16.50, "three", "need", "I need this!", ("her3", 14.38, 15.41), "I *need* this!"),
    (17.60, "three", "five", "Five thousand, then?", ("friend2", 2.06, 3.04), "*₹5,000,* then?"),
    (19.20, "give", "okay", "...Okay.", ("her3", 16.10, 16.67), "...Okay."),
    (22.70, "verse", "gita", "The Gita calls silence", ("narrator", .07, 1.80), "The Gita calls *silence*"),
    (24.64, "verse", "mind", "a discipline of the mind.", ("narrator", 2.01, 3.72), ["a *discipline*", "of the *mind.*"]),
    (28.60, "again", "sorry", "Sorry, I can't this time.", ("her3", 17.85, 19.76), "Sorry, I *can't*\nthis time."),
    (31.65, "still", "say2", "Say something!", ("her3", 20.32, 21.39), "*Say something!*"),
    (33.55, "still", "answered", "I already answered.", ("her3", 22.10, 23.23), "I *already* answered."),
    (35.38, "fine", "oh", "...Oh. Okay.", ("friend2", 3.86, 4.88), "...Oh. Okay."),
    (36.42, "fine", "problem", "No problem!", ("friend2", 5.10, 5.82), "*No problem!*"),
    (37.26, "fine", "else", "I will ask someone else.", ("friend2", 5.96, 7.35), "I will ask\nsomeone else."),
    (39.60, "end", "that", "That's it?", ("her3", 23.80, 24.66), "That's it?"),
]
NEXT = [r[0] for r in ROWS[1:]] + [END]
LINES = [(shot, name, words, clip, round(after - at - (clip[2] - clip[1]), 3), cap) for (at, shot, name, words, clip, cap), after in zip(ROWS, NEXT)]


# the rewind: frames on screen, the earlier seconds it runs back over, and a zoom (size, x, y) that keeps the notes above the sign
REWIND = [(9, 20.84, 20.09, 1.25, 40, 480), (7, 18.6, 17.6), (7, 12.0, 11.0), (7, 8.5, 7.2), (6, 3.5, 1.4)]


def beats(t): return dict(quiet=3.75, one=6.67, two=9.83, three=14.67, give=19.0, money=19.92, falls=21.25, verse=22.42, back=638 / 24, hold=674 / 24, again=28.58, still=30.75, breath=32.75, fine=35.25, end=39.0)


def silences(t, b): return [(b["hold"], t["sorry"].a - .05)]  # the scrub stops dead
