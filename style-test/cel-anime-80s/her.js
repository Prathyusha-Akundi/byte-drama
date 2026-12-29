// Her head, in head coordinates: skull centre 0,0, radius 80, facing right (the shot mirrors her). Grown-up proportions:
// long face, almond eyes cut by the lid, straight full brows, small soft nose, real lips. Loose centre-parted waves.
import {cel, path, line, ribbon, airbrush, rgba, mix as tone, hash, LWK} from './engine/cel.js';
import {mix} from '../shot.js';
const oval = (x, y, a, b, r = 0) => { const p = new Path2D(); p.ellipse(x, y, a, b, r, 0, 7); return p; };
export const P = {
  skin: {f: '#cc8a63', s: '#914f5b', h: '#f2d3c8', l: '#4a1e28'}, hair: {f: '#2b1c30', s: '#150c1b', h: '#8c6c97', cool: '#8f97cf', l: '#0d0711'}, rim: '#ffab66', lash: '#1a0b14',
  iris: {f: '#74401f', s: '#331610', h: '#c67d3e'}, white: '#f5edee', lip: {f: '#b8505a', s: '#8a3245', h: '#ef9f98'}, gold: {f: '#f2b545', s: '#a5662a', h: '#fff0b4', l: '#54240f'},
};
const FACE = [[-60, -44], [-63, -4], [-59, 28], [-52, 56], [-38, 80], [-17, 99], [2, 109], [15, 110], [27, 102], [38, 86], [46, 67], [51, 47], [53, 31], [49, 15], [52, 0], [53, -40], [18, -76], [-36, -70]];

// ---------- hair: two halves, each woven between an outer and an inner edge, so every strand, shine and shadow follows the same fall
const NEAR = {o: [[17, -119], [-20, -124], [-66, -109], [-99, -68], [-113, -18], [-116, 32], [-129, 82], [-141, 132], [-136, 182], [-146, 232], [-158, 282], [-150, 326]], i: [[17, -119], [10, -90], [-6, -58], [-33, -34], [-52, -6], [-62, 28], [-61, 68], [-52, 110], [-56, 156], [-70, 204], [-62, 256], [-72, 312]]};
const FAR = {o: [[17, -119], [42, -114], [70, -92], [82, -54], [84, -16], [80, 24], [86, 66], [99, 110], [98, 158], [90, 206], [100, 256], [112, 306]], i: [[17, -119], [21, -88], [30, -58], [44, -36], [54, -12], [58, 20], [54, 56], [58, 98], [68, 144], [60, 194], [58, 246], [70, 300]]};
const cr = (a, b, c, d, t) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
const at = (L, u) => { const n = L.length - 1, x = Math.max(0, Math.min(n - 1e-6, u * n)), i = Math.floor(x), q = k => L[Math.max(0, Math.min(n, k))]; return [0, 1].map(k => cr(q(i - 1)[k], q(i)[k], q(i + 1)[k], q(i + 2)[k], x - i)); };
const fall = (H, ph, a) => (v, u) => { const o = at(H.o, u), i = at(H.i, u), y = mix(o[1], i[1], v); const k = Math.max(0, Math.min(1, (y - 30) / 110)); return [mix(o[0], i[0], v) + k * (a * Math.sin(y / 46 - ph + v) + 10 * Math.sin(y / 25 + v * 1.1)), y]; };
const strand = (f, v, a, b, n = 12, dv = 0) => [...Array(n)].map((_, k) => { const q = k / (n - 1); return f(v + dv * Math.sin(q * 5), mix(a, b, q)); });
function half(g, H, ph, a, near) {
  const f = fall(H, ph, a), h = P.hair, N = near ? 5 : 4, tips = [];
  for (let k = 0; k < N; k++) { const v = k / (N - 1), e = f(v, 1), up = f(Math.min(1, v + .6 / (N - 1)), .985); tips.push([e[0] - (near ? 14 : -11), e[1] + 6 + 22 * hash(k + (near ? 1 : 40)), 1]); if (k < N - 1) tips.push([up[0], up[1] + 4 - 10 * hash(k + 9)]); }
  const shape = path([...strand(f, 0, 0, .99, 20).map((p, i) => i ? p : [...p, 1]), ...tips, ...strand(f, 1, 0, .99, 20).reverse()]);
  const slip = (v, u0, u1, w, col, dv = 0) => { g.fillStyle = col; g.fill(path(ribbon(strand(f, v, u0, u1, 12, dv), u => w * Math.sin(Math.PI * u) ** .8 + .1))); };
  cel(g, shape, {f: h.f, l: h.l, lw: 1.5, clipFn: () => {
    for (const [v, u0, u1, w] of near ? [[.93, .12, 1, 17], [.62, .3, 1.02, 10], [.3, .42, 1.02, 13], [.46, .02, .3, 8], [.78, .55, 1.02, 9]] : [[.94, .1, 1, 12], [.5, .4, 1.02, 9], [.25, .02, .5, 6]]) slip(v, u0, u1, w, h.s, .03);
    // gloss: a band of long pointed streaks over the crown, and smaller ones where each wave turns
    const G = (n, u, len, v0, v1, w, seed, col) => { for (let k = 0; k < n; k++) { const v = mix(v0, v1, (k + .5) / n), r = hash(k * 3.1 + seed), c = u - .035 * Math.cos(v * 3) + .02 * (r - .5); slip(v, c - len * (.35 + .5 * r), c + len * (.4 + .6 * hash(k + seed * 2)), w * (.55 + .7 * r), col); } };
    if (near) { G(10, .315, .07, .12, .82, 5.4, 2, h.h); G(5, .32, .04, .22, .7, 2.8, 7, tone(h.h, '#ffffff', .4)); G(5, .6, .07, .12, .62, 4.5, 5, tone(h.h, h.f, .25)); G(5, .8, .06, .2, .85, 4, 8, tone(h.h, h.f, .4)); }
    else { G(5, .33, .06, .14, .8, 3.8, 3, h.cool); G(4, .62, .07, .1, .6, 4, 6, tone(h.cool, h.f, .3)); G(3, .82, .05, .2, .8, 3.5, 4, tone(h.cool, h.f, .45)); }
    if (near) { g.fillStyle = P.rim; g.fill(path([...strand(f, 0, .06, 1, 30), ...strand(f, .035, .06, 1, 30).reverse()])); }   // the sunset catches the outer edge
  }});
  for (const [v, u0, u1] of near ? [[.16, .1, .97], [.38, .16, .99], [.55, .05, .55], [.7, .14, .96], [.85, .3, .98]] : [[.3, .12, .97], [.6, .2, .98], [.8, .4, .9]]) line(g, strand(f, v, u0, u1, 16, .025), h.l, .95);
  // flyaways that leave the edge and curl back
  for (let k = 0; k < (near ? 7 : 3); k++) { const u = .1 + .82 * hash(k + (near ? 21 : 60)), L = .06 + .06 * hash(k + 31), s = strand(f, 0, u, Math.min(1, u + L), 7), d = (near ? -1 : 1) * (3 + 5 * hash(k + 5)); line(g, s.map(([x, y], i) => [x + d * Math.sin(i / 6 * 2.5) * (1 + .15 * Math.sin(ph + k)), y - (u < .3 ? 5 * Math.sin(i / 6 * 2.5) : 0)]), near && k % 3 ? P.rim : h.l, near && k % 3 ? .8 : .9); }
}
export function backHair(g, ph, a) { cel(g, [[17, -114], [-60, -100], [-104, -40], [-110, 40], [-118, 110], [-126, 220], [-120, 322, 1], [-80, 290], [-40, 316, 1], [0, 292], [44, 314, 1], [70, 286], [98, 306, 1], [94, 220], [90, 110], [76, 40], [76, -40], [52, -98]].map(p => p[1] > 60 ? [p[0] + a * Math.sin(p[1] / 46 - ph), ...p.slice(1)] : p), {f: P.hair.s, l: P.hair.l, lw: 1.4}); }
export function frontHair(g, ph, a) {
  half(g, FAR, ph + .6, a, false); half(g, NEAR, ph, a, true);
  const sw = .8 * Math.sin(ph); for (const [c, w] of [[[[14, -104], [2, -74], [-14, -44], [-30, -14], [-43, 22], [-47, 58], [-42, 84 + sw]], 3.4], [[[12, -100], [-8, -66], [-30, -34], [-46, 2], [-52, 40]], 2.4], [[[18, -104], [30, -72], [42, -38], [49, 0], [50, 34 + sw]], 2.8], [[[16, -100], [12, -70], [2, -44], [-6, -22 + sw]], 1.7], [[[18, -100], [25, -68], [30, -40]], 1.5]])
    { g.fillStyle = P.hair.l; g.fill(path(ribbon(c, u => w * Math.sin(Math.PI * Math.min(1, .12 + u * .88)) + .25))); }
}

// ---------- features
function eye(g, x, y, w, h, d, open, look, low, fs) {   // d: -1 near eye (outer corner to the left), 1 far eye
  const X = u => x + d * u * w / 2, top = y - h * .56 * open + (1 - open) * h * .3, bot = y + h * .42 - low, inn = y + h * .2, out = y - h * .06, sk = P.skin;
  if (open < .12) {
    g.fillStyle = P.lash; g.fill(path([[X(-1), inn, 1], [X(-.2), y + h * .46], [X(.6), y + h * .4], [X(1.2), y + h * .02, 1], [X(.66), y + h * .58], [X(-.2), y + h * .62], [X(-1), inn + 1, 1]]));
    for (const u of [.45, .75, 1]) line(g, [[X(u), y + h * (.52 - .2 * u * u)], [X(u + .16), y + h * (.76 - .24 * u * u)]], P.lash, .9);
    line(g, [[X(-.7), y - h * .08], [X(.1), y - h * .16], [X(.9), y - h * .2]], tone(sk.l, sk.f, .35), .9); return;
  }
  const lidP = path([[X(-.92), inn - 2, 1], [X(-.42), top - h * .12], [X(.18), top - h * .24], [X(.8), out - h * .4], [X(1.16), out - h * .3, 1], [X(.9), out], [X(.2), top + 1], [X(-.45), top + h * .2]]); g.fillStyle = rgba(sk.s, .5); g.fill(lidP);   // soft plum lid
  const E = path([[X(-1.02), inn, 1], [X(-.5), top + h * .15], [X(.12), top], [X(.62), top + h * .16], [X(1), out, 1], [X(.55), bot - h * .06], [X(0), bot], [X(-.55), bot - h * .05]]);
  g.save(); g.clip(E); g.fillStyle = P.white; g.fill(E);
  const r = h * .54, a = r * (fs < 1 ? .8 : .96), ix = x + d * w * .02 + look[0] * w * .17, iy = y - h * .04 + look[1] * h * .15, I = oval(ix, iy, a, r);
  g.fillStyle = P.iris.f; g.fill(I); g.save(); g.clip(I);
  g.fillStyle = P.iris.s; g.fill(path([[ix - r, iy - r * 1.2, 1], [ix + r, iy - r * 1.2, 1], [ix + r, iy + r * .05], [ix, iy - r * .12], [ix - r, iy + r * .05]])); g.fillStyle = P.iris.h; g.fill(oval(ix, iy + r * .82, a * .8, r * .42)); g.fillStyle = '#1b0a0b'; g.fill(oval(ix, iy, a * .44, r * .46)); g.restore();
  g.strokeStyle = '#1e0c0d'; g.lineWidth = 1.1 * LWK.k; g.stroke(I);
  g.fillStyle = rgba('#5b2f55', .42); g.fill(path([[X(-1.1), top - 4, 1], [X(1.1), top - 4, 1], [X(1.05), out + h * .16], [X(.12), top + h * .24], [X(-.6), top + h * .38], [X(-1.1), inn, 1]]));   // the lid's own shadow
  g.fillStyle = '#fff'; g.fill(oval(ix + a * .36, iy - r * .3, a * .27, r * .23, .4)); g.fill(oval(ix - a * .42, iy + r * .42, a * .13, r * .12)); g.restore();
  const t = h * .13;   // lashes: one tapered stroke with a small wing
  g.fillStyle = P.lash; g.fill(path([[X(-1.06), inn + .6, 1], [X(-.52), top + h * .1 - t * .4], [X(.12), top - t], [X(.66), top + h * .1 - t], [X(1.02), out - t * 1.1], [X(1.3), out - h * .24, 1], [X(1.06), out + t * .9], [X(.62), top + h * .22], [X(.12), top + t * .55], [X(-.5), top + h * .2]]));
  for (const [u, l] of [[.62, .2], [.84, .24]]) { const by = mix(top, out, (u - .1) / .9) - t * .6; g.fill(path([[X(u - .07), by, 1], [X(u + .17), by - h * l, 1], [X(u + .08), by + 1, 1]])); }
  line(g, [[X(-.55), top - h * .06], [X(.15), top - h * .25], [X(.95), out - h * .36]], sk.l, .9);
  line(g, [[X(1), out + h * .06], [X(.6), bot - h * .02], [X(.05), bot + .6]], P.lash, .95); line(g, [[X(.05), bot + .6], [X(-.55), bot - h * .03]], tone(sk.l, sk.f, .3), .8);   // kajal, fading inward
  for (const u of [.42, .66]) line(g, [[X(u), bot - h * .03 * u], [X(u + .1), bot + h * .12]], P.lash, .7);
}
const browShape = (g, i, o, arch, w) => { const m = [mix(i[0], o[0], .58), mix(i[1], o[1], .58) - arch]; g.fillStyle = '#23121c'; g.fill(path([[i[0], i[1] - w * .12, 1], [mix(i[0], m[0], .5), mix(i[1], m[1], .5) - w * .56], [m[0], m[1] - w * .45], [o[0], o[1], 1], [m[0], m[1] + w * .5], [mix(i[0], m[0], .5), mix(i[1], m[1], .5) + w * .5], [i[0] + (i[0] > o[0] ? 1 : -1), i[1] + w * .3, 1]])); };
export function jhumka(g, x, y, k, sway) {
  const G = P.gold, o = {f: G.f, s: G.s, h: G.h, l: G.l, lw: .9}; g.save(); g.translate(x, y); g.rotate(sway); g.scale(k, k);
  cel(g, oval(0, 0, 3.4, 3.4), {...o, so: [1.2, -1]}); line(g, [[0, 3.4], [0, 7]], G.l, 1.2);
  cel(g, [[0, 6, 1], [5, 9], [8.4, 16], [9.4, 20, 1], [0, 22.5], [-9.4, 20, 1], [-8.4, 16], [-5, 9]], {...o, so: [3, -1], hi: [[[3, 9], [6, 14], [6.4, 19], [4, 19.5], [3.6, 14]]]}); line(g, [[-8.4, 16.4], [0, 18.6], [8.4, 16.4]], G.l, .8);
  for (const q of [-7.6, -3.8, 0, 3.8, 7.6]) cel(g, oval(q, 24 - .028 * q * q, 1.8, 2), {f: G.h, l: G.l, lw: .6}); g.restore();
}
export function face(g, p, n) {
  const q = Math.max(0, p.smile), sk = P.skin, soft = tone(sk.l, sk.f, .3);
  cel(g, FACE, {f: sk.f, s: sk.s, h: sk.h, l: sk.l, lw: 1.2,
    sh: [[[-70, -90], [60, -90], [60, -26], [50, -34], [36, -58], [17, -82], [2, -70], [-18, -44], [-36, -16], [-46, 14], [-45, 44], [-33, 72], [-12, 95], [2, 106], [-20, 114], [-80, 70]]],
    clipFn: () => { airbrush(g, -22, 46, 25, 14, '#f0564a', .3 + .08 * q); airbrush(g, 45, 43, 13, 12, '#f0564a', .28); airbrush(g, 33, 48, 8, 6, '#f0564a', .16);
      g.fillStyle = sk.h; g.fill(path([[58, -30], [58, 30], [54, 50], [48, 70], [40, 88], [28, 105], [15, 114], [12, 109], [24, 100], [35, 85], [43, 66], [48, 46], [50, 31], [46.5, 15], [49.5, 0], [50, -30]])); }});
  const b = p.blink > .5 ? 0 : p.blink > .15 ? .5 : 1, op = b * mix(.8, 1.02, q) * (1 - .16 * p.gaze), look = [mix(.3, -.95, p.gaze), mix(.05, 1.15, p.gaze)];
  eye(g, -20, 18, 35, 23, -1, op, look, 1.5 * q, 1); eye(g, 35, 16.5, 23, 21.5, 1, op, look, 1.5 * q, .7);
  const w = p.worry; browShape(g, [1, -4 - 8.5 * w - 2 * q], [-44, -5 + 5 * w - 2 * q], 2.5 - 1.5 * w, 4.6); browShape(g, [24, -6 - 7.5 * w - 2 * q], [50, -6 + 5 * w - 2 * q], 2 - w, 4.1);
  if (q > .3) { line(g, [[7.5, -9], [9.5, -14]], soft, .9); line(g, [[18, -14], [19.5, -9]], soft, .9); }
  g.fillStyle = '#7d1424'; g.fill(oval(14.5, -27, 2.6, 2.8));
  // nose: a soft plane beside the bridge, a small rounded tip
  g.fillStyle = rgba(sk.s, .55); g.fill(path([[23, 24, 1], [27, 36], [31, 47], [28, 53, 1], [22.5, 50], [25, 42]])); line(g, [[23, 50], [25, 53], [28.5, 52.4]], sk.l, 1.1); line(g, [[31.5, 54], [35, 53], [37.5, 48.5]], sk.l, 1.1); g.fillStyle = rgba(sk.h, .85); g.fill(oval(33.5, 45.5, 1.8, 2.5, .3));
  // mouth: full lips; the smile shows a stiff row of teeth, then closes and turns down
  const j = p.strain > .2 ? (n % 2 ? .8 : -.8) : 0, L = [mix(8, -8, q), mix(76.4, 71.2, q) + j], R = [mix(35.5, 42, q), mix(75.8, 71, q) - j], m = mix(23.5, 20, q), T = mix(74, 72.2, q), B = mix(74.2, 82, q), c = P.lip, gap = B - T;
  const half1 = (a, b, k) => [mix(a[0], m, k), mix(a[1], b, k ** .55)];
  const upper = [[...L, 1], half1(L, T - 3.4, .5), [m - 3.4, T - 4.6 + .8 * q], [m + .6, T - 3.5 + .8 * q], [m + 4, T - 4.5 + .8 * q], half1(R, T - 3.2, .45), [...R, 1], half1(R, T, .5), [m, T + .6], half1(L, T, .5)];
  const lower = [[L[0] + 3, L[1] + .6, 1], half1(L, B, mix(.55, .24, q)), [m, B], half1(R, B, mix(.5, .3, q)), [R[0] - 2, R[1] + .6, 1], half1(R, B + mix(6, 4, q), mix(.42, .45, q)), [m + 1, B + mix(7.2, 4.8, q)], half1(L, B + mix(6, 4, q), mix(.46, .42, q))];
  if (gap > 1.6) { const M = path([[...L, 1], half1(L, T, .5), [m, T], half1(R, T, .5), [...R, 1], half1(R, B, .3), [mix(R[0], m, .55), B + .2], [m, B + .3], [mix(L[0], m, .55), B], half1(L, B, .22)]); g.save(); g.clip(M); g.fillStyle = '#fdf6f1'; g.fill(M); g.fillStyle = rgba('#8a6a92', .5); g.fillRect(-20, 60, 80, T - 60 + 1.6); line(g, [half1(L, T + gap * .5, .3), [m, T + gap * .56], half1(R, T + gap * .5, .3)], '#a07888', .7); for (const u of [-.55, -.27, 0, .25, .5]) line(g, [[m + u * 26, T - 2], [m + u * 25.5, B + 2]], rgba('#a07888', .45), .5); g.restore(); }
  g.fillStyle = c.f; g.fill(path(lower)); g.fillStyle = c.s; g.fill(path(upper)); g.fillStyle = rgba(c.h, .8); g.fill(oval(m + 3, B + mix(3.8, 2.7, q), mix(4.6, 7, q), 1.1, -.05));
  line(g, [L, half1(L, T, .5), [m, T + .6], half1(R, T, .5), R], '#4d1322', 1.25); if (gap > 1.6) line(g, [half1(L, B, .22), [mix(L[0], m, .55), B], [m, B + .3], [mix(R[0], m, .55), B + .2], half1(R, B, .3)], '#6b1c30', .7);
  line(g, [[m - 5, B + mix(9.6, 8, q)], [m + 5, B + mix(9.6, 8, q)]], soft, .9);
  if (q > .35) { line(g, [[L[0] - 3, L[1] - 5], [L[0] - 5.6, L[1] + .4], [L[0] - 4, L[1] + 5.5]], soft, 1); line(g, [[-7, 54], [-13, 61], [-15, 69]], rgba(sk.l, .4 * q), .9); }
}
export function ears(g, p, n, ph) {   // over the hair: near lobe and earring; the far earring peeks past her jaw
  cel(g, [[-53, 27, 1], [-60, 27], [-65, 31, 1], [-63, 39], [-58, 45], [-52.5, 41, 1]], {f: P.skin.f, s: P.skin.s, so: [5, 2], l: P.skin.l, lw: 1.1});
  g.fillStyle = P.hair.s; g.fill(path([[-62, -8, 1], [-55, 8], [-55, 20], [-60, 29], [-70, 35, 1], [-74, 16]])); line(g, [[-55, 13], [-55.5, 21], [-61, 29.5], [-69, 34.5]], P.hair.l, 1);
  jhumka(g, -59, 45, 1.12, .05 * Math.sin(ph) + .1 * p.sink);
}
export const farEar = (g, p, ph) => jhumka(g, 54, 50, .8, .05 * Math.sin(ph + .5) + .1 * p.sink);
