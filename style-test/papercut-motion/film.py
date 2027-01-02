"""The whole film in the real paper look (Cycles): the same moves as previs2.py, the materials, light and back row of still.py.
blender -b --factory-startup -P film.py -- OUT samples count               writes OUT/plan.json: how many pictures each frame needs
blender -b --factory-startup -P film.py -- OUT samples draw 0-99 300-340   draws those frames. A picture that is already there is skipped, so it can be stopped and started again
Each frame is NNNN.jpg; fast frames also have NNNN_1.jpg ... which finish_film.py mixes into a blur."""
import os, sys, json, math, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT, SAMPLES, MODE, *SPANS = sys.argv[sys.argv.index('--') + 1:]; SAMPLES = int(SAMPLES); sys.argv = ['film', '--', OUT, '1', str(SAMPLES)]; began = time.time()
import still, bpy, rig; from still import G, P, V, R; from timeline import START, TOTAL, BLUR, CUTS
FPS = 24; LAST = round(TOTAL * FPS); SC = G.SC; her = P.her; CROWD = G.CROWD; ends = START[1:] + [TOTAL]; keep = set(bpy.data.objects); up = V((0, 0, 1))
SC.render.image_settings.file_format = 'JPEG'; SC.render.image_settings.quality = 96
span = lambda i: range(math.ceil(START[i] * FPS - 1e-6), min(LAST, math.ceil(ends[i] * FPS - 1e-6)))
want = set(range(LAST)) if MODE == 'count' else {n for s in SPANS for n in range(int(s.split('-')[0]), int(s.split('-')[-1]) + 1)}; plan = {}; made = 0

def seen(cam, p):                                        # where a point is in the picture: across (-1 to 1 is inside), up, and how far
    f = (V(cam[1]) - V(cam[0])).normalized(); r = f.cross(up).normalized(); v = p - V(cam[0]); d = v.dot(f); k = cam[2] / max(d, 1e-3); return v.dot(r) * k / 10.125, v.dot(r.cross(f)) * k / 18, d
def sharp(cam, eye):                                     # how far to focus: her eyes, or whoever is nearest the middle when she is not in the picture
    x, y, d = seen(cam, eye)
    if abs(x) < 1 and abs(y) < 1 and d > .1: return d
    q = [(abs(x), d) for x, y, d in (seen(cam, e.root @ V((0, -.10, 1.50))) for e in CROWD.values() if e.shown) if abs(x) < 1 and .1 < d < 4]; return min(q)[1] if q else (V(cam[1]) - V(cam[0])).length
def aim(cam, d):
    c0, c1 = V(cam[0]), V(cam[1]); f = (c1 - c0).normalized(); k = min(1, max(0, (d - 1.4) / 1.6)); rig.camera(cam[0], cam[1], cam[2], fstop=2.4 + 2.6 * k, focus=c0 + f * d, roll=cam[3]); SC.camera.data.clip_start = .02

for i in range(len(START)):
    mine = [n for n in span(i) if n in want]
    if not mine: continue
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in keep and o.type != 'CAMERA']; G.now.t = P.now.t = 0; at, flights = G.SHOTS[i][1](); first = span(i)[0]; lastc = before = None; cuts = CUTS.get(i + 1, ())
    for n in range(first, max(mine) + 1):                # her hair swings from frame to frame, so the earlier frames of the shot are always worked out, even when not drawn
        t = n / FPS - START[i]; fast = any(a <= t < b for a, b in BLUR[i]); tp = t if fast else int(t * 12 + 1e-6) / 12; draw = n in want and MODE != 'count'
        G.now.t = P.now.t = tp
        if draw: [f.draw(tp) for f in flights]
        p, (face, kw), cam, *u = at(tp)
        if u and draw: [f.draw(u[0]) for f in flights]; at(tp)
        p = P.bake(p); D = her.solve(p)
        if n == first: her.swing(D, None)
        elif tp > last: [her.swing(D, (tp - last) / 4) for _ in range(4)]
        else: D = her.D
        last = tp; her.put(D, [p.arm[s]['shape'] for s in 'RL']); k12 = int(t * 12 + 1e-6); eye = D['head'] @ V((0, -.10, .745))
        if draw:
            her.face(face, **{k: v for k, v in kw.items() if v is not None})
            if k12 != lastc: [e.draw(k12 / 12) for e in CROWD.values() if e.shown]; lastc = k12
        wall = min((x for x in cuts if x > t + 1e-6), default=99) - 1e-4; many = 1
        if fast:
            c2 = at(min(t + .62 / FPS, wall))[2]; a_, b_ = (V(cam[1]) - V(cam[0])).normalized(), (V(c2[1]) - V(c2[0])).normalized(); px = (a_.angle(b_, 0) + (V(c2[0]) - V(cam[0])).length / max(.5, (V(cam[1]) - V(cam[0])).length) + abs(R(c2[3] - cam[3])) * .4) * cam[2] / 36 * 1280 + abs(c2[2] / cam[2] - 1) * 400; many = min(8, max(3, int(px / 16))); at(tp)
        if tp != t: cam = at(t)[2]; at(tp)
        d = sharp(cam, eye); d = d if n == first or any(t - 1 / FPS < x <= t + 1e-6 for x in cuts) else foc * (d / foc) ** .45; foc = d                # focus glides, and only jumps on a cut
        now_ = [*V(cam[0]), *V(cam[1]), cam[2], cam[3], d]; twin = not fast and before is not None and not before[1] and before[0] == tp and max(abs(a - b) for a, b in zip(now_, before[2])) < 4e-4; before = (tp, fast, now_)
        plan[n] = 0 if twin else many
        if not draw or twin: continue
        SC.cycles.samples = SAMPLES if many == 1 else max(36, round(SAMPLES * 1.1 / many))
        for k in range(many):
            path = f'{OUT}/{n:04d}' + (f'_{k}' if k else '') + '.jpg'
            if os.path.exists(path) and os.path.getsize(path) > 5000: continue
            tk = min(t + k * .62 / FPS / many, wall); ck = cam
            if k or tp != t:
                if fast: [f.draw(tk) for f in flights]
                r = at(tk); ck = r[2]
                if len(r) > 3: [f.draw(r[3]) for f in flights]; at(tk)
                if not fast: [f.draw(tp) for f in flights]; at(tp)
            aim(ck, d); SC.cycles.seed = k; SC.render.filepath = path[:-4] + '.part.jpg'; z = time.time(); bpy.ops.render.render(write_still=True); os.replace(path[:-4] + '.part.jpg', path); made += 1; print('TOOK', n, k, round(time.time() - z, 2), round(time.time() - began, 1), flush=True)
if MODE == 'count': os.makedirs(OUT, exist_ok=True); json.dump(plan, open(f'{OUT}/plan.json', 'w')); print('PLAN', len(plan), 'frames', sum(plan.values()), 'pictures', sum(v == 0 for v in plan.values()), 'held', sum(v > 1 for v in plan.values()), 'fast', round(time.time() - began, 1), 's')
print('DONE', made, round(time.time() - began, 1), flush=True)
