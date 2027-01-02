"""The same two moves made by hand: key poses, and curves between them. No Mixamo data is read here.
A key: t, seconds | P hips place | hips, chest, head = (turn to her left, lean forward, tip to her left) in degrees | R, L = hand pose by name | fR, fL = ankle place | yR, yL = foot turn, heel lift | kR, kL = knee direction | stop 0..1: 1 = settles here, 0 = passes through"""
from move import *
U = .075                                                  # ankle height when the foot is flat
# hands, from her chest: place, aim, back of hand, elbow, shape (for the right hand; the left is mirrored)
HANDS = dict(
    guard=((-.085, -.285, .500), (.25, -.15, 1), (-.6, -1, .1), (-.6, .2, -1), 'fist'), high=((-.060, -.250, .590), (.3, 0, 1), (-.4, -1, .1), (-.7, .1, -1), 'fist'), low=((-.16, -.25, .30), (.3, -.6, .6), (-.8, -.6, .2), (-1, .4, -.3), 'fist'),
    swing=((-.46, .10, .36), (-.6, .3, -.6), (-.5, -.7, .2), (-.5, 1, 0), 'open'), across=((.06, -.34, .50), (1, -.3, .3), (0, -1, .4), (-.8, -.3, -.7), 'open'), out=((-.44, -.16, .62), (-.9, -.2, .4), (-.2, -.6, .8), (-.3, .6, -1), 'open'), tuck=((-.12, -.27, .40), (.5, -.3, .9), (-.6, -1, 0), (-.9, .3, -.7), 'fist'))


def curve(keys, get, t):
    """A smooth path through the keys' values; stop = 1 rests at a key."""
    T_ = [k['t'] for k in keys]; i = max(0, min(len(keys) - 2, next((j for j in range(len(keys) - 1) if t < T_[j + 1]), len(keys) - 2))); v = lambda j: V(get(keys[j]))
    def slope(j): return V([0] * len(v(j))) if j in (0, len(keys) - 1) else (v(j + 1) - v(j - 1)) / (T_[j + 1] - T_[j - 1]) * (1 - keys[j].get('stop', .3))
    h = T_[i + 1] - T_[i]; u = min(1, max(0, (t - T_[i]) / h)); u2, u3 = u * u, u ** 3
    return v(i) * (2 * u3 - 3 * u2 + 1) + slope(i) * h * (u3 - 2 * u2 + u) + v(i + 1) * (3 * u2 - 2 * u3) + slope(i + 1) * h * (u3 - u2)


def turn(a): return rot(a[0], 'Z') @ rot(a[1], 'X') @ rot(a[2], 'Y')


def play(keys, t):
    c = lambda name, d=0: curve(keys, lambda k: k[name], t - d); hips, chest, head = c('hips'), c('chest', .03), c('head', -.03); arm, leg = {}, {}      # the head goes first, the arms arrive last
    for s, e in SIDE.items():
        m = V((1, 1, 1)) if s == 'R' else V((-1, 1, 1)); q = lambda i: V([x * y for x, y in zip(curve(keys, lambda k: HANDS[k[s]][i], t - .05), m)]); near = min(keys, key=lambda k: abs(k['t'] - t))
        arm[s] = dict(at=q(0), aim=q(1), back=q(2), pole=q(3), shape=HANDS[near[s]][4])
        yaw, heel = c('y' + s); f = rot(yaw, 'Z') @ rot(heel, 'X'); toe = rot(yaw, 'Z') @ rot(heel if c('f' + s).z > .2 else 0, 'X'); leg[s] = dict(at=c('f' + s), front=c('k' + s), foot=f, toe=toe)
    H, C = turn(hips), turn(chest); mid = H.to_quaternion().slerp(C.to_quaternion(), .5).to_matrix(); h = turn(head)
    return Pose(P=c('P'), hips=H, waist=mid, chest=C, neck=C.to_quaternion().slerp(h.to_quaternion(), .4).to_matrix(), head=h, arm=arm, leg=leg)


def dodge():
    L, R_ = dict(fL=(.18, -.10, U), yL=(12, 0), kL=(.25, -1, 0)), dict(fR=(-.24, .08, U), yR=(-22, 0), kR=(-.45, -1, 0))
    def k(t, x, y, z, turn_, lean, tip, head, R='guard', L_='guard', stop=.3, heelR=0, heelL=0): return dict(t=t, P=(x, y, z), hips=(turn_ * .5, lean * .45, tip * .3), chest=(turn_, lean, tip), head=head, R=R, L=L_, stop=stop, **(L | dict(yL=(12, heelL))), **(R_ | dict(yR=(-22, heelR))))
    a = [k(0, -.02, .00, .86, -14, 8, 0, (-4, 4, 0)), k(.14, 0, 0, .88, -12, 4, 2, (-2, 2, 0), stop=.6),
         k(.38, -.03, .12, .62, -6, 46, -6, (0, 14, -4), 'high', 'high', stop=.5), k(.60, -.15, .09, .74, -26, 26, -20, (-8, 6, -12), 'guard', 'high', .0, heelL=8), k(.86, -.20, .02, .90, -34, -6, -16, (-4, -4, -12), 'guard', 'low', .9, heelL=14),
         k(1.22, -.19, .01, .895, -33, -5, -15, (2, -3, -10), 'guard', 'low', .9, heelL=14), k(1.46, -.02, .13, .62, 2, 47, 2, (4, 14, 2), 'high', 'high', .4), k(1.66, .10, .08, .75, 24, 24, 18, (8, 6, 12), 'high', 'guard', .0, heelR=12), k(1.92, .15, .02, .90, 30, -5, 15, (4, -4, 12), 'low', 'guard', .9, heelR=20)]
    b = [k(2.26, .145, .02, .895, 29, -4, 14, (0, -3, 9), 'low', 'guard', .9, heelR=20)]
    keys = a + b + [x | dict(t=x['t'] + 2.10) for x in a[2:]] + [k(4.40, .10, .02, .89, 18, 0, 8, (0, 0, 6), 'guard', 'guard', .5), k(4.75, .0, .0, .87, -10, 5, 0, (-4, 3, 4), stop=.9), k(5.2, 0, 0, .865, -10, 6, 0, (-4, 3, 5))]
    return lambda t: play(keys, t)


def kick():
    k = lambda t, P, hips, chest, head, R, L, fR, fL, yR, yL, kR, kL, stop=.2: dict(t=t, P=P, hips=hips, chest=chest, head=head, R=R, L=L, fR=fR, fL=fL, yR=yR, yL=yL, kR=kR, kL=kL, stop=stop)
    A, B = (-.14, .33, U), (.12, -.30, U)
    keys = [k(0, (0, -.01, .87), (-34, 4, 0), (-30, 10, 0), (-6, 5, 0), 'guard', 'guard', A, B, (-50, 12), (-8, 0), (-.6, -1, 0), (0, -1, 0), .6),
            k(.20, (.02, .04, .84), (-44, 6, 0), (-50, 12, -4), (-10, 5, 0), 'tuck', 'guard', A, B, (-50, 8), (-8, 0), (-.6, -1, 0), (0, -1, 0), .7),               # winds up
            k(.40, (.01, -.14, .88), (0, 4, 4), (10, 4, 6), (4, 3, 4), 'across', 'swing', (-.16, .30, .11), (.0, -.42, U), (-20, 42), (55, 0), (-.4, -1, 0), (.5, -.8, 0), .0),      # steps across, front foot turned out
            k(.53, (.03, -.30, .95), (48, 2, 18), (38, 0, 22), (10, 2, 10), 'out', 'swing', (-.36, -.02, .50), (.0, -.42, U), (10, 50), (80, 0), (-.9, -.6, .2), (.8, -.6, 0), .0),
            k(.64, (.06, -.36, .96), (84, 0, 40), (66, 0, 46), (26, 0, 30), 'swing', 'guard', (-.50, -.52, 1.02), (.0, -.42, U), (60, 60), (110, 0), (-.6, -.9, .6), (1, -.1, 0), .0),      # knee high and to the side
            k(.74, (.05, -.38, .95), (104, 0, 56), (82, 0, 62), (36, 0, 44), 'swing', 'guard', (-.14, -1.16, 1.48), (.0, -.42, U), (85, 30), (125, 0), (-.3, -.6, 1), (1, .2, 0), .5),      # full stretch
            k(.84, (.04, -.40, .94), (132, 6, 48), (104, 8, 56), (60, 6, 40), 'out', 'guard', (.52, -1.08, 1.22), (.0, -.42, U), (120, 30), (140, 0), (.4, -.5, 1), (.9, .5, 0), .0),
            k(.95, (.06, -.42, .90), (150, 14, 26), (126, 22, 30), (84, 14, 18), 'across', 'tuck', (.68, -.74, .52), (.0, -.42, U), (150, 24), (150, 0), (.8, -.1, .4), (.7, .8, 0), .0),
            k(1.06, (.13, -.42, .82), (146, 22, 8), (128, 36, 8), (88, 22, 4), 'tuck', 'tuck', (.40, -.36, U), (.02, -.42, U), (150, 6), (140, 6), (.7, .5, 0), (.5, .9, 0), .6),       # lands
            k(1.20, (.12, -.34, .82), (100, 16, 2), (76, 26, 2), (40, 14, 0), 'guard', 'tuck', (.34, -.28, U), (.06, -.40, U), (100, 20), (80, 4), (.8, -.3, 0), (.9, -.1, 0), .2),       # turns back
            k(1.38, (.06, -.14, .87), (20, 8, 0), (8, 14, 0), (4, 8, 0), 'guard', 'guard', (.04, .10, .16), (.12, -.32, U), (10, 26), (20, 0), (.0, -1, 0), (.2, -1, 0), .1),
            k(1.52, (.0, -.02, .855), (-34, 5, 0), (-30, 12, 0), (-8, 6, 0), 'guard', 'guard', A, B, (-50, 14), (-8, 0), (-.6, -1, 0), (0, -1, 0), .7), k(1.667, (0, -.01, .87), (-34, 4, 0), (-30, 10, 0), (-6, 5, 0), 'guard', 'guard', A, B, (-50, 12), (-8, 0), (-.6, -1, 0), (0, -1, 0), .9)]
    def pose(t):
        if t < .5: p = play(keys, 0); d = .006 * sin(t * 9); p.P = p.P + V((0, 0, d)); return p
        return play(keys, t - .5 if t < .5 + 50 / 30 else (t - .5 - 50 / 30) * .6)
    return pose
