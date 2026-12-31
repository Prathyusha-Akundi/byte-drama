# Episode 6: Again. Bhagavad Gita 6.35. Style: papercut. The Short; the full story is in master-script.md.
STYLE = "papercut"
REF = "6.35"
SANSKRIT = ["अभ्यासेन"]
ROMAN = "Abhyasena"
GLOSS = "by practice"
GLOSS_SIZE = 72
BIG = 1.2  # a full highlighted line is a little smaller than usual, so "your presentation!" fits the safe area
THUMB = [("EVERYONE", 380, 430, "#ffffff"), ("IS WATCHING", 830, 425, "#ffd628")]
EVEN = 1
RAW = ("friday1", "home", "evening", "friday2", "thanks", "calm")  # Meera's nervous takes keep their own loudness, so breaths stay quiet
LEAD = 0  # Chintu is already speaking in frame 1
END = 56.0
CREDIT_SIZE = 58
CREDIT = 646 / 12  # the end credit, over the watching faces
THOUGHTS = dict(watching=1, what=1, what2=1, again=.6)

# start, shot, name, spoken words, clip (file, from, to), caption (* marks the highlight)
ROWS = [
    (0.00, "door", "ask", "Didi, show us your presentation!", ("ask", 0, 1.765), "Didi, show us\n*your presentation!*"),
    (1.80, "door", "no", "No!", ("her", .03, .50), "*No!*"),
    (2.36, "family", "you", "You'll", ("her", .83, 1.42), "You'll *all*"),
    (2.97, "shut", "stare", "all stare at me.", ("her", 1.66, 2.90), "*stare at me.*"),
    (4.90, "alone", "present", "Every summer, our street runs out of water.", ("her2", .08, 3.04), ["Every summer,", "our street", "runs *out of water.*"]),
    (8.917, "hall", "in1", "", ("friday1", 0, .44), []),  # a breath
    (9.357, "hall", "every", "Every...", ("friday1", .44, 1.50), "Every..."),
    (10.417, "hall", "gulp1", "", ("friday1", 1.50, 2.30), []),
    (11.217, "hall", "broke", "every summer, our...", ("friday1", 2.30, 4.07), "every summer, *our...*"),
    (13.25, "eyes", "watching", "Everyone is watching.", ("her2", 22.96, 23.90), "Everyone\n*is watching.*"),
    (14.30, "eyes", "what", "What do I do?", ("her2", 24.24, 25.02), "What do I *do?*"),
    (15.50, "flee", "thanks", "Thank you.", ("thanks", .82, 1.62), "*Thank you.*"),
    (18.55, "steps", "twenty", "I practised twenty times!", ("her2", 4.64, 6.92), "I practised\n*twenty times!*"),
    (20.95, "steps", "who", "In front of who?", ("farah", 3.04, 4.08), "In front of *who?*"),
    (22.87, "verse", "mind", "The mind is hard to control.", ("narrator", .02, 1.84), ["The mind", "is *hard to control.*"]),
    (24.80, "verse", "practise", "Practise the right way, and it can be held.", ("narrator", 2.30, 4.74), ["Practise", "*the right way,*", "and it can be *held.*"]),
    (28.584, "open", "ask2", "Didi, show us your presentation!", ("ask", 0, 1.765), "Didi, show us\n*your presentation!*"),
    (30.883, "open", "okay", "Okay.", ("her2", 8.16, 8.60), "Okay."),
    (31.433, "open", "first", "Only the first line.", ("her2", 9.12, 10.14), "Only the *first line.*"),
    (32.75, "try", "broke2", "Every summer, our...", ("home", 0, 1.78), "Every summer, *our...*"),
    (34.80, "block", "again1", "Again!", ("chintu2", .08, 1.04), "*Again!*"),
    (36.17, "dusk", "broke3", "Every summer, our...", ("evening", 0, 1.77), "Every summer, *our...*"),
    (38.02, "dusk", "sigh", "", ("evening", 1.77, 2.29), []),
    (38.60, "dusk", "whole", "Every summer, our street runs out of water.", ("evening", 2.29, 5.10), ["Every summer,", "our street", "runs *out of water.*"]),
    (42.25, "hall2", "in2", "", ("friday2", 0, .42), []),
    (42.67, "hall2", "every2", "Every...", ("friday2", .42, 1.08), "Every..."),
    (43.33, "hall2", "gulp2", "", ("friday2", 1.08, 1.82), []),
    (44.07, "hall2", "broke4", "every summer, our...", ("friday2", 1.82, 3.45), "every summer, *our...*"),
    (45.85, "eyes2", "what2", "What do I do?", ("her2", 24.24, 25.02), "What do I *do?*"),
    (46.85, "eyes2", "breathe", "", ("calm", 0, 2.25), []),  # one deep breath: in, held, out
    (49.95, "still", "again", "Again.", ("her2", 26.54, 26.92), "*Again.*"),
    (50.70, "whole2", "whole2", "Every summer, our street runs out of water.", ("calm", 2.40, 5.50), ["Every summer,", "our street", "runs *out of water.*"]),
]
CAPTION_AT = dict(whole2=(52.0, 52.65))  # her pause after "summer," is long: when the second and third captions start
NEXT = [r[0] for r in ROWS[1:]] + [END]
LINES = [(shot, name, words, clip, round(after - at - (clip[2] - clip[1]), 3), cap) for (at, shot, name, words, clip, cap), after in zip(ROWS, NEXT)]
RAISE = dict(ask=712, no=712, you=712, stare=712, ask2=712, okay=712, first=712, mind=248, practise=248)  # at the door every caption stands where frame 1 has it; at the verse, clear of her face

# the rewind: frames on screen, then the earlier seconds it runs back over
REWIND = [(7, 21.9, 20.5), (6, 16.9, 15.9), (6, 12.8, 11.4), (5, 7.2, 5.6), (6, 4.3, 2.4)]
LABELS = [("hall", 1.0, "Presentation day"), ("dusk", 1.5, "That evening"), ("crowd", 1.4, "Presentation day")]  # from which beat, how long, words
WIPES = ("steps", "dusk")  # a paper sheet sweeps across these two cuts


def beats(t):
    f = lambda n: n / 12  # shots change on a pose
    return dict(tug=.08, look=f(9), push=f(21), family=f(28), shut=f(35), slam=3.72, closed=4.12, alone=f(55), hall=f(95), stage=f(107), eyes=f(158), flee=f(183), run=f(194), gone=16.5, turn=f(206), steps=f(220), realise=f(265), verse=f(272), way=t["practise"].a + .12,
                back=f(328), open=f(343), stop=f(365), look2=f(390), broke=f(401), block=f(416), dusk=f(431), breath=f(456), family2=f(479), crowd=f(498), hall2=f(507), eyes2=f(549), out=48.1, still=f(597), whole=f(607), faces=f(646), click=f(653), click2=55.08, end=END)


def silences(t, b): return []  # the breath is the quiet moment: only faint room and her breathing, see sound.py


def FINE(t, b):  # 24 poses a second wherever her notes tremble
    return [(b[x], b[y]) for x, y in (("stage", "eyes"), ("flee", "turn"), ("broke", "block"), ("dusk", "family2"), ("hall2", "eyes2"), ("still", "faces"), ("click", "end"))]
