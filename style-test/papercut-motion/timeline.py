"""How long each shot of previs 2 lasts, and when things move fast. Seconds; the windows count from the start of their shot."""
LENGTH = [3.7, 3.9, 3.2, 4.1, 3.1, 4.4, 3.3, 3.7, 7.95, 10.5]
START = [round(sum(LENGTH[:i]), 3) for i in range(len(LENGTH))]; TOTAL = round(sum(LENGTH), 3)
BLUR = [[(1.10, 2.4), (2.95, 3.1)], [(.42, .74), (1.38, 2.34), (2.54, 2.74)], [(1.22, 2.45)], [(1.1, 1.66), (2.72, 3.1)], [(1.08, 1.34), (1.68, 2.65)], [(1.2, 3.1), (3.2, 3.5)], [(1.48, 2.95)], [(.5, 1.54), (2.6, 3.0)], [(1.60, 1.76), (1.98, 2.325), (2.41, 2.80), (4.30, 4.86), (5.23, 5.91), (6.13, 6.47)], [(0, .75), (1.46, 1.6), (2.48, 2.66), (2.9, 3.3), (5.1, 5.24), (8.90, 9.30)]]
CUTS = {3: (1.25,), 5: (1.70, 1.90), 6: (1.28, 1.92, 2.26, 2.66), 8: (.98, 1.75), 9: (1.70, 3.15, 5.20), 10: (3.93, 5.20)}      # hard cuts inside a shot: a blurred picture must not reach over one
