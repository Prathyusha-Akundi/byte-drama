"""Moves the standing lead. Two ways in, one solver:
  fbx(clip) reads a Mixamo clip; keys(list) blends poses written by hand. Both give a Pose, and Lead.put(pose) sets the paper parts.
World: floor at z = 0, she faces -Y."""
import os, sys, json, math
TEST = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{TEST}/../../everyday-kurukshetra/engine/papercut'); sys.dont_write_bytecode = True
import bpy
from math import radians as R, sin, cos, pi
from mathutils import Vector as V, Matrix as M, Quaternion as Q
from rig import Actor, FACES, ik
HIP, KNEE, ANKLE = .030, -.405, -.835; FLOOR = ANKLE - .075; THIGH, SHIN = HIP - KNEE, math.hypot(KNEE - ANKLE, .01)
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1)); T = M.Translation
rot = lambda d, ax: M.Rotation(R(d), 3, ax)
SIDE = dict(R=-1, L=1)


def cols(x, y, z): return M((x, y, z)).transposed()


class Pose:
    """P = between the hip joints. hips, waist, chest, neck, head = 3x3 turns. arm[s] = dict(S=shoulder move, up, fore, hand = turns, shape) or dict(at, aim, back, pole, shape).
    leg[s] = dict(at = ankle, front = way the knee points, foot, toe = turns)."""
    def __init__(s, **k): s.__dict__.update(k)


class Lead:
    clear = False                                        # True keeps the side curls off her face: they follow the head, never swing forward past the cheek, never fly above the shoulder line
    swap, face = Actor.swap, Actor.face

    def __init__(s, file='lead_standing'):
        with bpy.data.libraries.load(f'{TEST}/{file}.blend', link=False) as (a, b): b.objects = a.objects
        s.parts = list(b.objects); s.arm = next(o for o in s.parts if o.type == 'ARMATURE'); s.swaps = {}
        for o in s.parts:
            bpy.context.scene.collection.objects.link(o)
            if 'swap' in o: s.swaps.setdefault(o['swap'].split(':')[0], []).append((o['swap'].split(':')[1], o))
        s.rest = {b.name: b.matrix_local.copy() for b in s.arm.data.bones}; s.hair = {}; s.face('neutral'); [s.swap('hand' + t, 'rest') for t in 'RL']

    def solve(s, p):
        r = lambda b: s.rest[b].translation; D = {}
        def set_(b, turn, at): D[b] = T(at) @ turn.to_4x4() @ T(-r(b))
        set_('hips', p.hips, p.P)
        for b, up, t in (('waist', 'hips', p.waist), ('chest', 'waist', p.chest), ('neck', 'chest', p.neck), ('head', 'neck', p.head)): set_(b, t, D[up] @ r(b))
        for t, e in SIDE.items():
            a = p.arm[t]; S0, E0, W0 = r('up' + t), r('fore' + t), r('hand' + t); q0 = V((e * .046, .03, .536))
            S = D['chest'] @ q0 + (a['S'] if 'S' in a else p.chest) @ (S0 - q0)
            if 'up' in a: up, fore, hand = a['up'], a['fore'], a['hand']
            else:                                        # the hand goes to a place, the elbow follows
                c3 = p.chest; a = a | dict(at=D['chest'] @ V(a['at']), aim=c3 @ V(a['aim']), back=c3 @ V(a['back']), pole=c3 @ V(a['pole']))       # places for hands are given from her chest
                E, W = ik(S, V(a['at']), .265, .235, V(a['pole'])); u, f = (E - S).normalized(), (W - E).normalized(); x = -u.cross(f); x = x.normalized() if x.length > .02 else p.chest @ X
                x = -x if x.dot(p.chest @ X) < 0 else x; fr = lambda d: cols(x, (-d).cross(x).normalized(), -d); up, fore = fr(u), fr(f)
                d = V(a['aim']).normalized(); b = (V(a['back']) - d * d.dot(V(a['back']))).normalized(); hand = cols(-d.cross(b), -b, -d)
            E = S + up @ (E0 - S0); W = E + fore @ (W0 - E0); set_('up' + t, up, S); set_('fore' + t, fore, E); set_('hand' + t, hand, W)
            g = p.leg[t]; H = D['hips'] @ r('thigh' + t); A = V(g['at'])
            foot, toe = g['foot'], g['toe']; A0, T0 = r('foot' + t), r('toe' + t)
            under = min([(foot @ (V(q) - A0)).z for q in ((A0.x - .03, .06, FLOOR), (A0.x + .03, .06, FLOOR), (A0.x - .04, -.10, FLOOR), (A0.x + .04, -.10, FLOOR))] + [(foot @ (T0 - A0) + toe @ (V(q) - T0)).z for q in ((A0.x - .026, -.172, FLOOR), (A0.x + .026, -.172, FLOOR))])
            gap = A.z + under; A.z += (gap * min(1, max(0, gap) / .05) if gap < .05 else gap) - gap if gap > 0 else -gap      # no shoe goes through the floor, and one that nearly touches it, touches
            d = (A - H).normalized(); front = V(g['front']); front = (front - d * d.dot(front)).normalized(); K, A = ik(H, A, THIGH, SHIN, front)
            x = front.cross(d).normalized(); leg = lambda v: cols(x, (-v).cross(x).normalized(), -v)
            set_('thigh' + t, leg((K - H).normalized()), H); set_('shin' + t, leg((A - K).normalized()), K); set_('foot' + t, foot, A); set_('toe' + t, toe, D['foot' + t] @ T0)
        return D

    def swing(s, D, dt):
        """Hair: three bundles on springs. dt = None sets them hanging still."""
        c3, h3 = D['chest'].to_3x3(), D['head'].to_3x3()
        for b in 'RLB':
            p0 = s.rest['hair' + b].translation; at = D['head'] @ p0; L = .24; home = (c3 @ V((0, 0, -1)) * .35 + V((0, 0, -1)) * .65).normalized()
            if dt is None: s.hair[b] = [at + home * L, V(), at.copy()]; tip = s.hair[b][0]
            else:
                tip, vel, was = s.hair[b]; vel += ((at + home * L - tip) * 95 + V((0, 0, -3))) * dt; vel *= math.exp(-5.5 * dt); tip = tip + vel * dt
                d = (tip - at).normalized(); tip = at + d * L; vel -= d * vel.dot(d - d * 0) * .5; s.hair[b] = [tip, vel, at.copy()]
            v = c3.inverted() @ (tip - at).normalized(); out = dict(R=V((-1, 0, 0)), L=V((1, 0, 0)), B=V((0, 1, 0)))[b]       # not through her: limit the swing towards the body
            i = v.dot(out); v += out * (max(i, -.02) - i)
            if b != 'B': v.y = max(-.40, min(.06 + .8 * max(0, v.dot(out)), v.y))
            v.z = min(v.z, -.12); d = c3 @ v.normalized(); follow = .75
            if s.clear and b != 'B': q = h3.inverted() @ d; q.y = max(q.y, -.04); q.x = out.x * max(q.x * out.x, .0); q.z = min(q.z, -.5); d = h3 @ q.normalized(); follow = .2
            base = h3.to_quaternion().slerp(c3.to_quaternion(), follow).to_matrix(); sw = (base @ V((0, 0, -1))).rotation_difference(d).to_matrix()
            D['hair' + b] = T(at) @ (sw @ base).to_4x4() @ T(-p0)

    def put(s, D, shapes=('rest', 'rest')):
        for b in s.arm.data.bones:
            up = D[b.parent.name] if b.parent else M(); r = s.rest[b.name]; s.arm.pose.bones[b.name].matrix_basis = r.inverted() @ up.inverted() @ D[b.name] @ r
        for t, n in zip('RL', shapes): s.swap('hand' + t, n)
        s.D = D


# ---------- Mixamo
K = .865 / .888                                          # her leg over Mixamo's leg
ARM = {t: rot(-e * 90, 'Y') for t, e in SIDE.items()}; HAND = {t: rot(-90, 'X') @ ARM[t] for t in SIDE}     # her arms are built hanging, Mixamo's stretched out
LONG = dict(R='Right', L='Left')

class Clip:
    def __init__(s, name): d = json.load(open(f'{TEST}/clips/{name}.json')); s.f, s.n = d['frames'], len(d['frames'])

    def at(s, f, move=V()):
        """The pose at frame f (from 1, may be between frames)."""
        i = min(max(f - 1, 0), s.n - 1); a = int(i); b = min(a + 1, s.n - 1); u = i - a; A, B = s.f[a], s.f[b]
        pos = lambda k: V(A[k][:3]).lerp(V(B[k][:3]), u); turn = lambda k: Q(A[k][3:]).slerp(Q(B[k][3:]), u).to_matrix()
        place = lambda v: V((v.x * K, v.y * K, .075 + (v.z - .087) * K)) + move
        arm, leg = {}, {}
        for t, n in LONG.items():
            h, m1, m2, m3 = (pos(n + j) for j in ('Hand', 'HandMiddle1', 'HandMiddle2', 'HandMiddle3')); bend = math.degrees((m1 - h).angle(m3 - m2))
            arm[t] = dict(S=turn(n + 'Shoulder'), up=turn(n + 'Arm') @ ARM[t], fore=turn(n + 'ForeArm') @ ARM[t], hand=turn(n + 'Hand') @ HAND[t], shape='open' if bend < 22 else 'rest' if bend < 50 else 'hold' if bend < 75 else 'fist')
            th = turn(n + 'UpLeg'); leg[t] = dict(at=place(pos(n + 'Foot')), front=-(th @ Y), foot=turn(n + 'Foot'), toe=turn(n + 'ToeBase'))
        hips = turn('Hips'); mid = (pos('LeftUpLeg') + pos('RightUpLeg')) / 2
        return Pose(P=place(mid), hips=hips, waist=turn('Spine1'), chest=turn('Spine2'), neck=turn('Neck'), head=turn('Head'), arm=arm, leg=leg)


def blend(a, b, u):
    """One Mixamo pose into another."""
    m = lambda x, y: x.to_quaternion().slerp(y.to_quaternion(), u).to_matrix(); o = Pose(P=a.P.lerp(b.P, u), arm={}, leg={}, **{k: m(getattr(a, k), getattr(b, k)) for k in ('hips', 'waist', 'chest', 'neck', 'head')})
    for t in 'RL':
        o.arm[t] = {k: m(a.arm[t][k], b.arm[t][k]) for k in ('S', 'up', 'fore', 'hand')} | dict(shape=(a if u < .5 else b).arm[t]['shape'])
        o.leg[t] = dict(at=a.leg[t]['at'].lerp(b.leg[t]['at'], u), front=a.leg[t]['front'].lerp(b.leg[t]['front'], u), foot=m(a.leg[t]['foot'], b.leg[t]['foot']), toe=m(a.leg[t]['toe'], b.leg[t]['toe']))
    return o


# ---------- the two FBX clips. Each takes seconds and gives a pose
def dodge_fbx():
    c = Clip('dodging'); end = c.n; a, b = c.at(1), c.at(end); step = (b.P - a.P); step.z = 0
    def pose(t):
        f = t * 30; k = int(f // (end - 1)); f = f % (end - 1); p = c.at(1 + f, step * k)
        if k and f < 5: p = blend(c.at(end, step * (k - 1)), p, (f + 1) / 6)      # hide the join
        return p
    return pose

def kick_fbx():
    i, c = Clip('mma_idle'), Clip('mma_kick')
    def pose(t):                                         # stance, kick at real speed, the same kick slowed down
        if t < .5: return i.at(1 + t * 30)
        if t < .5 + 50 / 30: p = c.at(1 + (t - .5) * 30); u = (t - .5) * 30 / 5; return blend(i.at(16 + (t - .5) * 30), p, u) if u < 1 else p
        return c.at(1 + (t - .5 - 50 / 30) * 30 * .6)
    return pose
