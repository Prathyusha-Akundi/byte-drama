// Her face, built to proportions measured from the user's two bindi references: about 3/4 as wide as it is tall, soft cheeks
// tapering to a defined jaw and a small, slightly pointed chin, low hairline, large calm eyes 2/5 of the way down. Facing left; one unit is one pixel of the first reference.
import {path, line, ribbon, airbrush, rgba, mix as tone, hash} from '../cel-anime-80s/engine/cel.js';
import {jhumka} from '../cel-anime-80s/her.js';
const mix = (a, b, k) => a + (b - a) * k;
export const oval = (x, y, a, b, r = 0) => { const p = new Path2D(); p.ellipse(x, y, a, b, r, 0, 7); return p; };
export const C = {skin: '#eeb98c', warm: '#e39a6c', shade: '#c67a58', deep: '#a65f4a', light: '#fbdcb6', line: '#5a2a22', hair: '#17131a', hair2: '#0b090d', gloss: '#5b525c', rim: '#ffcf98', lash: '#160c10', lip: '#d47566', lip2: '#b4524c', brow: '#1d1416'};
export const inside = (g, P, f) => { g.save(); g.clip(P); f(); g.restore(); };
export const BLUR = {k: 1};   // canvas blur ignores the drawing's scale: set this when drawing her larger
export const soft = (g, shape, col, blur) => { g.save(); g.filter = `blur(${blur * BLUR.k}px)`; g.fillStyle = col; g.fill(shape instanceof Path2D ? shape : path(shape)); g.restore(); };

let FACE = path([[212, 128], [206, 165], [205, 198], [207, 222], [205, 250], [208, 277], [216, 303], [231, 328], [252, 352], [274, 371], [290, 380], [302, 382.5], [315, 379], [338, 365], [366, 344], [390, 317], [405, 287], [412, 260], [414, 232], [410, 188], [398, 140], [368, 106], [300, 94], [238, 102]]);

// ---------- hair: each half is woven between an outer and an inner edge, so strands, shine and shade follow one fall
const NEAR = {o: [[312, 19], [352, 15], [404, 30], [452, 70], [481, 128], [492, 190], [496, 245], [514, 295], [528, 350], [519, 405], [507, 460], [517, 515], [514, 572], [484, 632]], i: [[312, 19], [304, 52], [311, 86], [326, 119], [343, 155], [368, 194], [396, 236], [430, 280], [428, 330], [413, 380], [402, 432], [410, 488], [430, 548], [474, 630]]};
const FAR = {o: [[312, 19], [272, 26], [224, 54], [185, 98], [163, 150], [152, 205], [139, 255], [121, 300], [116, 345], [131, 395], [139, 450], [128, 510], [134, 572], [164, 632]], i: [[312, 19], [288, 48], [261, 80], [236, 106], [220, 134], [211, 168], [206, 205], [209, 255], [218, 310], [226, 370], [220, 430], [214, 490], [202, 550], [172, 630]]};
export const sway = {ph: 0, a: 0};   // slow drift of the falling hair
let cut = 1;   // hair length below the ear: 1 is hers
const drift = p => { p[1] = p[1] > 250 ? 250 + (p[1] - 250) * cut : p[1]; p[0] += sway.a * Math.sin(p[1] / 80 - sway.ph) * Math.max(0, Math.min(1, (p[1] - 260) / 220)); return p; };
const cr = (a, b, c, d, t) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
const at = (L, u) => { const n = L.length - 1, x = Math.max(0, Math.min(n - 1e-6, u * n)), i = Math.floor(x), q = k => L[Math.max(0, Math.min(n, k))]; return [0, 1].map(k => cr(q(i - 1)[k], q(i)[k], q(i + 1)[k], q(i + 2)[k], x - i)); };
const strand = (H, v, a, b, n = 14, dv = 0) => [...Array(n)].map((_, k) => { const q = k / (n - 1), u = mix(a, b, q), w = v + dv * Math.sin(q * 5), o = at(H.o, u), i = at(H.i, u); return drift([mix(o[0], i[0], w), mix(o[1], i[1], w)]); });
function hair(g, H, near) {
  const sg = near ? 1 : -1, S = path([...strand(H, 0, 0, 1, 34).map((p, i) => i ? p : [...p, 1]), ...strand(H, 1, 0, 1, 34).reverse()]);
  // ends: a few big waves, each tapering to its own soft point
  const ends = near ? [[[496, 400], [500, 460], [514, 520], [528, 580], [516, 632], [526, 676]], [[428, 420], [424, 480], [432, 540], [428, 592], [408, 634], [412, 668]], [[462, 420], [460, 500], [476, 572], [470, 636], [484, 700]], [[448, 440], [440, 510], [456, 580], [444, 640], [452, 684]]]
    : [[[152, 400], [146, 460], [134, 520], [120, 580], [132, 632], [122, 676]], [[204, 420], [208, 480], [200, 540], [204, 592], [222, 634], [218, 668]], [[176, 420], [180, 500], [164, 572], [170, 636], [156, 700]], [[190, 440], [196, 510], [180, 580], [192, 640], [184, 684]]];
  const E = ends.map((q, k) => path(ribbon([...Array(22)].map((_, i) => drift(at(q, i / 21))), u => [40, 40, 50, 36][k] * Math.min(1, u * 2.4) * (1 - u ** 2.2) + .3)));
  const slip = (v, a, b, w, dv = 0) => path(ribbon(strand(H, v, a, b, 14, dv), u => w * Math.sin(Math.PI * u) ** .8 + .1));
  g.fillStyle = C.hair; g.fill(S);
  inside(g, S, () => {
    for (const [v, a, b, w] of [[.9, .2, 1, 34], [.55, .35, 1, 22], [.3, .5, 1, 18]]) soft(g, slip(v, a, b, w, .03), C.hair2, 5);
    // shine: a soft sheen over the crown and on each wave, with a few fine bright strands in it
    const sheen = near ? [[.42, .2, .44, 84, .62], [.3, .5, .64, 34, .34], [.45, .72, .86, 34, .3]] : [[.35, .2, .4, 30, .38], [.35, .55, .7, 28, .28], [.4, .78, .92, 26, .24]];
    for (const [v, a, b, w, al] of sheen) soft(g, slip(v, a, b, w), rgba(C.gloss, al), 16);
    for (let k = 0; k < (near ? 30 : 16); k++) { const v = .06 + .88 * hash(k * 1.7 + (near ? 1 : 90)), a = .06 + .78 * hash(k * 2.3 + 5), L = .06 + .14 * hash(k * 3.1); const Q = slip(v, a, Math.min(1, a + L), 1.5 + 3.5 * hash(k + 8), .02); if (k % 4) soft(g, Q, rgba(C.gloss, .6), 1.6); else { g.fillStyle = rgba('#a5939a', .5); g.fill(slip(v, a, a + L * .5, 1.5)); } }
    for (let k = 0; k < (near ? 11 : 6); k++) line(g, strand(H, .06 + .9 * hash(k * 5.1 + 2), .08 + .3 * hash(k), .75 + .25 * hash(k + 4), 22, .03), rgba(C.hair2, .45), 1.3);
    if (near) { soft(g, [...strand(H, -.03, .1, 1, 30), ...strand(H, .06, .1, 1, 30).reverse()], rgba('#d98a58', .75), 5); g.fillStyle = C.rim; g.fill(path([...strand(H, -.02, .12, 1, 40), ...strand(H, .016, .12, 1, 40).reverse()])); }
    else { g.fillStyle = rgba(C.rim, .55); g.fill(path([...strand(H, -.02, .14, .9, 40), ...strand(H, .02, .14, .9, 40).reverse()])); }
  });
  E.forEach((Q, k) => { g.fillStyle = C.hair; g.fill(Q); inside(g, Q, () => { const c = [...Array(12)].map((_, i) => drift(at(ends[k], .35 + i / 11 * .5))); soft(g, path(ribbon(c, u => 13 * Math.sin(Math.PI * u) + .2)), rgba(C.gloss, .5), 5); g.fillStyle = rgba('#a5939a', .4); g.fill(path(ribbon(c.map(([x, y]) => [x + 5, y]), u => 1.8 * Math.sin(Math.PI * u) + .1))); }); line(g, [...Array(16)].map((_, i) => { const [x, y] = drift(at(ends[k], .25 + i / 15 * .65)); return [x - 9 * (1 - i / 15), y]; }), rgba(C.hair2, .8), 1.4); });
  // stray strands leaving the edge
  for (let k = 0; k < (near ? 8 : 6); k++) { const a = .12 + .8 * hash(k + (near ? 21 : 70)), p = strand(H, 0, a, Math.min(1, a + .07 + .07 * hash(k + 31)), 8), d = sg * (3 + 4 * hash(k + 5)); line(g, p.map(([x, y], i) => [x + d * Math.sin(i / 7 * 2.7), y - (a < .3 ? 4 * Math.sin(i / 7 * 2.7) : 0)]), k % 2 ? C.rim : C.hair, 1.1); }
}
export function backHair(g, look = {}) { const p = path([[312, 22], [230, 60], [180, 130], [160, 230], [140, 330], [156, 470], [180, 560], [320, cut < 1 ? 420 : 580], [470, 560], [496, 470], [505, 330], [480, 200], [440, 80]].map(([x, y]) => [x, y > 250 ? 250 + (y - 250) * cut : y])); g.fillStyle = C.hair2; g.fill(p); }

// ---------- eyes
function eye(g, cx, cy, w, h, d, o) {   // d: which way the outer corner points
  const X = u => cx + d * u * w / 2, k = o.open, low = Math.max(0, Math.min(1, (.6 - k) / .3)), v = 1 - 1.05 * low,   // low: lid nearly down, so it flattens instead of bending
     top = cy - h * .5 * k + (1 - k) * h * .32, inn = cy + h * .16, out = cy - h * (.05 + (o.lift || 0)) + h * .13 * low, bot = cy + h * .5 - o.smile * h * .1;
  soft(g, [[X(-1), inn - h * .2, 1], [X(-.5), top - h * .26], [X(.2), top - h * .42], [X(1), out - h * .42], [X(1.2), out - h * .1, 1], [X(.3), top + h * .1], [X(-.5), top + h * .25]], rgba(C.shade, .75), 3);   // warm lid
  if (k < .15) {
    g.fillStyle = C.lash; g.fill(path([[X(-1), inn, 1], [X(-.3), cy + h * .4], [X(.45), cy + h * .38], [X(1.16), cy - h * .02, 1], [X(.5), cy + h * .52], [X(-.3), cy + h * .5]])); return;
  }
  const E = path([[X(-1), inn, 1], [X(-.55), top + h * .2 * v], [X(.08), top], [X(.6), top + h * .16 * v], [X(1), out, 1], [X(.62), bot - h * .13], [X(.05), bot], [X(-.55), bot - h * .1]]);
  inside(g, E, () => {
    g.fillStyle = '#fbf1e8'; g.fill(E);
    const r = h * .51, a = r * o.squash, ix = cx + o.look[0] * w * .16, iy = cy - h * .06 + o.look[1] * h * .14, I = oval(ix, iy, a, r);
    g.fillStyle = '#6b3524'; g.fill(I);
    inside(g, I, () => { soft(g, oval(ix, iy + r * .75, a * .95, r * .6), '#b06a42', 4); soft(g, oval(ix, iy - r * .75, a * 1.2, r * .85), '#231010', 4); g.fillStyle = '#170a0b'; g.fill(oval(ix, iy - r * .04, a * .42, r * .44)); });
    g.strokeStyle = '#25100f'; g.lineWidth = 1.8; g.stroke(I);
    soft(g, [[X(-1.1), top - 8, 1], [X(1.1), top - 8, 1], [X(1.1), out + h * .1], [X(.1), top + h * .22], [X(-.6), top + h * .34], [X(-1.1), inn, 1]], rgba('#5a2c34', .55), 2.5);
    g.fillStyle = '#fff'; g.fill(oval(ix - a * .3, iy - r * .34, a * .2, r * .18, -.4)); g.fillStyle = 'rgba(255,240,220,.85)'; g.fill(oval(ix + a * .4, iy + r * .42, a * .12, r * .11));
  });
  const t = h * .18;   // one tapered lash stroke with a soft wing
  g.fillStyle = C.lash; g.fill(path([[X(-1.05), inn + 1.5, 1], [X(-.58), top + h * .15 * v - t * .3], [X(.08), top - t * .8], [X(.62), top + h * .1 * v - t * .8], [X(1), out - t * .9], [X(1.24), out - h * .16, 1], [X(1.04), out + t * .7], [X(.6), top + h * (.12 + .1 * v)], [X(.08), top + t * .5], [X(-.55), top + h * (.1 + .15 * v)]]));
  for (const [u, l] of [[.6, .16], [.82, .2], [1, .2]]) { const by = mix(top, out, Math.max(0, (u - .1) / .9)) - t * .6; g.fill(path([[X(u - .06), by, 1], [X(u + .15), by - h * l * (1 - .8 * low), 1], [X(u + .07), by + 2, 1]])); }
  line(g, [[X(-.72), top - h * .02], [X(.1), top - h * .3], [X(.98), out - h * .34]], '#7a4030', 1.7);
  line(g, [[X(1), out + h * .06], [X(.62), bot - h * .1], [X(.1), bot + 1]], rgba(C.lash, .85), 1.7); line(g, [[X(.1), bot + 1], [X(-.5), bot - h * .07]], rgba(C.line, .55), 1.3);
  for (const [u, n] of [[.28, .8], [.4, 1], [.56, 1.1], [.68, .9]]) { const by = bot - h * .15 * u * u + 1; g.fillStyle = C.lash; g.fill(path([[X(u - .035), by, 1], [X(u + .05), by + h * .11 * n, 1], [X(u + .035), by, 1]])); }
}
const brow = (g, p, w) => { const n = p.length - 1; g.fillStyle = C.brow; g.fill(path(ribbon([...Array(12)].map((_, k) => { const x = k / 11 * n, i = Math.min(n - 1, Math.floor(x)), q = j => p[Math.max(0, Math.min(n, j))]; return [0, 1].map(m => cr(q(i - 1)[m], q(i)[m], q(i + 1)[m], q(i + 2)[m], x - i)); }), u => w * (.55 + .45 * Math.min(1, u * 4)) * Math.max(.06, 1 - u ** 2.6)))); };

// e: {open 0-1, smile 0-1 (closed, gentle), grin 0-1 (forced: stretched, teeth clenched), sad 0-1, look [x, y], worry 0-1, shake, screen 0-1 (laptop light)}
// Polite closed smiles: how far the far (left) and near (right) corners reach and lift. She is turned left, so the far side is shorter.
export const POLITE = [
  {far: 21, near: 31, liftF: .4, liftN: 2.2, dip: .3},    // 1 barely there
  {far: 22, near: 32, liftF: 1.4, liftN: 4, dip: .7},     // 2
  {far: 22.5, near: 33, liftF: 3, liftN: 5.4, dip: 1.4},  // 3
  {far: 23, near: 34, liftF: 4.8, liftN: 7, dip: 2.2},    // 4 clearly polite
];
// The smile letting go, one drawn mouth per drawing (a tenth of a second each). The near corner drops first, the far one two drawings later.
// up / low: how much upper and lower lip shows; chin: the small shade under the lip; w: weight of the line. The sad mouth in head() follows the last one.
export const FALL = [
  {far: 22.5, near: 32, liftF: 3, liftN: 3.8, dip: 1.3},
  {far: 22.5, near: 30.2, liftF: 2.9, liftN: 1.2, dip: 1, low: 9.4},
  {far: 22.2, near: 28.6, liftF: 2, liftN: -1, dip: .6, up: 4.1, low: 10, w: .1},
  {far: 21.8, near: 27.6, liftF: .6, liftN: -2.2, dip: .2, up: 4.6, low: 10.8, chin: .2, w: .2},
  {far: 21.4, near: 27.2, liftF: -1, liftN: -2.7, dip: -.2, up: 5.2, low: 11.6, chin: .5, w: .3},
  {far: 21.1, near: 27, liftF: -2.4, liftN: -2.4, dip: -.5, up: 5.8, low: 12.2, chin: .8, w: .35},
];
function politeMouth(g, P) {
  const m = 293, y = 321, {up = 3.7, low = 9, chin = 0, w = 0} = P, a = [m - P.far, y - P.liftF], b = [m + P.near, y - P.liftN];
  const c = [a, [m - P.far * .55, y - P.liftF * .28 + P.dip * .5], [m, y + P.dip], [m + P.near * .5, y - P.liftN * .2 + P.dip * .5], [m + P.near * .82, y - P.liftN * .66], b];
  // lips pressed together: just a little colour above and below the one line
  soft(g, path([[a[0] + 5, a[1], 1], [m - 8, y - up + .1], [m + 1, y - up + 1.1], [m + 8, y - up - .1], [b[0] - 8, b[1] + 2 * Math.max(0, P.liftN) / 5.4, 1], c[3], c[2], c[1]]), '#c96f60', 1.1);
  const lo = path([[a[0] + 6, a[1] + 1.5, 1], c[1], c[2], c[3], [b[0] - 9, b[1] + 1 + 3 * Math.max(0, P.liftN) / 5.4, 1], [m + 13, y + low - 2.4], [m + 1, y + low + P.dip * .4], [m - 10, y + low - 2.2]]);
  soft(g, lo, C.lip, 1.2); inside(g, lo, () => airbrush(g, m + 1, y + low - 3.6, 11, 3, '#ffc3ac', .7));
  g.fillStyle = '#7a2f2a'; g.fill(path(ribbon(c, u => .55 + w + .65 * Math.sin(Math.PI * u))));
  if (chin) line(g, [[m - 9, y + low + 8], [m + 1, y + low + 9], [m + 11, y + low + 8]], rgba(C.shade, .9 * chin), 2.2);
}
function talkMouth(g, o, s) {   // speaking: o how far open, s how much it smiles; one plain white shape for the upper teeth
  const m = 292, y = 319, w = 17 + 9 * s - 2 * o, d = 5 + 15 * o, c = 5 * s, M = path([[m - w, y - c, 1], [m - w * .4, y - 2.4], [m + 1, y - 1.2], [m + w * .5, y - 2.4], [m + w * 1.15, y - c, 1], [m + w * .75, y + d * .66], [m + 1, y + d], [m - w * .68, y + d * .66]]);
  soft(g, path([[m - w - 1, y - c, 1], [m - w * .4, y - 6.4], [m + 1, y - 4.8], [m + w * .5, y - 6.4], [m + w * 1.15 + 1, y - c, 1], [m + 1, y + 3]]), '#bf6054', .9); soft(g, path([[m - w * .8, y + d * .45], [m + 1, y + d - 1], [m + w * .9, y + d * .45], [m + w * .5, y + d + 5], [m + 1, y + d + 7.4], [m - w * .45, y + d + 5]]), C.lip, 1);
  g.fillStyle = '#5b1c24'; g.fill(M); inside(g, M, () => { soft(g, oval(m + 1, y + d + 1, w * .7, d * .42), '#c8646a', 1.5); g.fillStyle = '#fffaf4'; g.fill(path([[m - w, y - c - 3, 1], [m + w * 1.2, y - c - 3, 1], [m + w * .8, y + 1.5 + 3 * o], [m + 1, y + 2.6 + 3.6 * o], [m - w * .7, y + 1.5 + 3 * o]])); });
  g.strokeStyle = '#7a2f2a'; g.lineWidth = 1.6; g.stroke(M); line(g, [[m - 8, y + d + 14], [m + 1, y + d + 15], [m + 10, y + d + 14]], rgba(C.shade, .8), 2);
}
// ---------- other people: same drawing, their own colours, face and hair. cast(look, f) draws f as that person, then puts hers back
const ROUND = path([[212, 128], [205, 165], [203, 198], [203, 224], [201, 252], [203, 281], [211, 309], [226, 334], [248, 354], [274, 367], [296, 371], [319, 368], [347, 355], [376, 333], [398, 304], [410, 275], [415, 248], [415, 226], [410, 188], [398, 140], [368, 106], [300, 94], [238, 102]]);
export function cast(look, f) {
  const was = {...C}, face = FACE; Object.assign(C, look.colours); cut = look.cut || 1; if (look.round) FACE = ROUND;
  try { f(); } finally { Object.assign(C, was); FACE = face; cut = 1; }
}
function fringe(g) {   // curtain fringe, parted in the middle
  for (const [c, w] of [[[[322, 40], [352, 84], [386, 134], [412, 190], [424, 236]], 40], [[[318, 48], [338, 98], [362, 146], [384, 186], [392, 214]], 30], [[[304, 40], [272, 78], [240, 118], [214, 164], [203, 208]], 36], [[[308, 50], [288, 92], [262, 130], [236, 160], [220, 176]], 26]]) {
    const P = path(ribbon([...Array(16)].map((_, i) => { const x = i / 15 * 4, k = Math.min(3, Math.floor(x)), q = j => c[Math.max(0, Math.min(4, j))]; return [0, 1].map(m => cr(q(k - 1)[m], q(k)[m], q(k + 1)[m], q(k + 2)[m], x - k)); }), u => w * Math.min(1, .5 + u) * (1 - u ** 2.4) + .3));
    g.fillStyle = C.hair; g.fill(P); inside(g, P, () => { soft(g, path(ribbon(c.map(([x, y]) => [x + 3, y]), u => w * .3 * Math.sin(Math.PI * u) + .1)), rgba(C.gloss, .6), 4); for (const d of [-.24, .06, .3]) line(g, c.map(([x, y]) => [x + w * d, y]), rgba(C.hair2, .5), 1.2); }); line(g, P, rgba(C.hair2, .55), 1);
  }
}
export function head(g, look, e) {
  const s = e.smile || 0, w = e.worry || 0, q = Math.max(0, e.grin || 0), sad = e.sad || 0, L = C.line;
  hair(g, FAR, false);
  if (look.jhumka) jhumka(g, 217, 308, 1.45, 0);
  // ---- skin: soft light from the front, warm shade toward the hair and under the fringe
  g.fillStyle = C.skin; g.fill(FACE);
  inside(g, FACE, () => {
    soft(g, [[330, 90], [440, 90], [440, 300], [404, 350], [340, 380], [382, 320], [396, 270], [390, 226], [358, 184], [336, 150]], rgba(C.shade, .62), 13);
    soft(g, [[190, 80], [420, 80], [350, 160], [326, 126], [300, 112], [245, 116], [226, 134], [218, 190], [190, 200]], rgba(C.shade, .7), 9);
    soft(g, [[250, 360], [302, 374], [372, 334], [360, 396], [250, 396]], rgba(C.warm, .6), 9);
    airbrush(g, 262, 165, 62, 42, C.light, .5); airbrush(g, 298, 358, 30, 15, C.light, .5); airbrush(g, 250, 318, 30, 24, C.light, .28);
    const bl = (.42 + .14 * s); airbrush(g, 226, 272, 36, 25, '#ea6a4e', bl); airbrush(g, 356, 274, 52, 28, '#ea6a4e', bl); airbrush(g, 281, 280, 34, 16, '#ea6a4e', .22);
    if (e.screen) { soft(g, [[196, 200], [207, 222], [208, 250], [212, 278], [221, 303], [237, 327], [258, 350], [280, 368], [280, 390], [200, 350]], rgba('#dfe4ff', .75 * e.screen), 6); airbrush(g, 236, 300, 40, 50, '#e6e2ff', .2 * e.screen); }
  });
  g.strokeStyle = L; g.lineWidth = 2; g.stroke(FACE);
  // ---- features
  const E = {open: e.open, smile: s, look: e.look, lift: look.round ? .2 : 0}, eh = look.round ? .8 : 1; eye(g, 236, 227, 51, 34 * eh, -1, {...E, squash: .9}); eye(g, 350, 224, 66, 37 * eh, 1, {...E, squash: 1});
  brow(g, [[258, 188 - 8 * w], [241, 187 - 3 * w], [223, 190], [207, 198 + 3 * w]], 8); const ar = e.arch || 0; brow(g, [[300, 184 - 8 * w - ar * .3], [326, 181 - 3 * w - ar], [352, 183 - ar * 1.1], [382, 196 + 3 * w - ar * .5]], 8.4);
  // nose: soft plane, short bridge line, rounded tip
  soft(g, [[274, 232], [282, 236], [289, 262], [294, 281], [281, 287], [274, 276], [279, 256]], rgba(C.warm, .8), 6); soft(g, [[269, 286], [283, 283], [296, 284], [289, 292], [275, 293]], rgba(C.shade, .7), 2.5);
  line(g, [[266, 272], [264, 279], [265.5, 284.5], [270, 287.5]], L, 1.6); line(g, [[283, 288], [288.5, 285.6], [294.5, 286.6]], L, 1.6); soft(g, [[271, 240], [273, 252], [271, 266], [269, 266], [270, 252]], rgba(C.shade, .7), 1.4); airbrush(g, 273, 274, 7, 6, '#fff0d8', .8);
  if (e.talk) talkMouth(g, e.talk, s); else if (e.polite) politeMouth(g, e.polite); else {
  // mouth: small full lips; a smile widens it and lifts the corners
  // forced smile (q): pulled sideways more than up, teeth together, corners trembling by e.shake
  const j = e.shake || 0, m = mix(293, 290, q), y = mix(mix(321, 323.5, s) - 1.5 * sad, 317.5, q), gap = 17 * q ** 1.15, B = y + gap;
  const a = [mix(mix(272, 261, s), 246, q), mix(mix(322, 316, s) + 3.5 * sad, 314, q) + j], b = [mix(mix(320, 331, s), 338, q), mix(mix(321.5, 314.5, s) + 3.5 * sad, 312.5, q) - j], lb = B + mix(13.2 - 2.2 * s, 9, q);
  const toA = (k, v) => [mix(a[0], m, k), v], toB = (k, v) => [mix(b[0], m, k), v], ya = k => mix(a[1], y, k), yb = k => mix(b[1], y, k);
  const up = path([[...a, 1], toA(.5, ya(.5) - mix(3, 4, q)), [m - 6, y - mix(6.4, 5.6, q)], [m + 1, y - mix(5, 4.6, q)], [m + 6.5, y - mix(6.4, 5.6, q)], toB(.5, yb(.5) - mix(3, 4, q)), [...b, 1], toB(.5, yb(.8)), [m, y], toA(.5, ya(.8))]);
  const wide = mix(.5, .3, q), lo = path([[a[0] + 5, a[1] + 1 + 3 * q, 1], toA(mix(.5, .2, q), mix(ya(.8), B - 5, q)), toA(.55, mix(ya(.85), B - .6, q)), [m, B], toB(.55, mix(yb(.85), B - .6, q)), toB(mix(.5, .2, q), mix(yb(.8), B - 5, q)), [b[0] - 5, b[1] + 1 + 3 * q, 1], toB(wide, lb - mix(3.4, 4.6, q)), [m + 1, lb], toA(wide, lb - mix(3.4, 4.6, q))]);
  if (gap > 1.5) {
    const M = path([[...a, 1], toA(.5, ya(.8)), [m, y], toB(.5, yb(.8)), [...b, 1], toB(.2, B - 4.4), toB(.6, B), [m, B + .4], toA(.6, B), toA(.2, B - 4.4)]);
    inside(g, M, () => { g.fillStyle = '#fffaf4'; g.fill(M); soft(g, [[a[0] - 5, a[1] - 9], [m, y - 9], [b[0] + 5, b[1] - 9], [b[0] + 2, b[1] + 3], [m, y + 3.5], [a[0] - 2, a[1] + 3]], rgba('#9a6a78', .6), 2); airbrush(g, a[0] + 3, a[1] + 5, 12, 11, '#8a4a50', .6); airbrush(g, b[0] - 3, b[1] + 5, 12, 11, '#8a4a50', .6);
      line(g, [[a[0] + 4, a[1] + 4], toA(.5, y + gap * .5), [m, y + gap * .56], toB(.5, y + gap * .5), [b[0] - 4, b[1] + 4]], rgba('#8a5560', .8), 1.2); for (const u of [-34, -24, -13, -1, 11, 22, 32]) line(g, [[m + u, y - 4], [m + u * .98, B + 3]], rgba('#b08a90', .5), .9); });
    g.strokeStyle = '#7a2f2a'; g.lineWidth = 1.3; g.stroke(M);
  }
  soft(g, lo, C.lip, .9); soft(g, up, '#bf6054', .9); inside(g, lo, () => airbrush(g, m + 1, B + mix(7.5, 5, q), 13, 4, '#ffc3ac', .75));
  line(g, [a, toA(.5, ya(.85)), [m, y + .4], toB(.5, yb(.85)), b], '#7a2f2a', 1.8); line(g, [[m - 9, lb + 8 - 2 * q], [m + 1, lb + 9 - 2 * q], [m + 11, lb + 8 - 2 * q]], rgba(C.shade, .9), 2.2);
  const cr2 = Math.max(s, q); if (cr2 > .3) { airbrush(g, a[0] - 3, a[1], 7, 7, C.shade, .5 * cr2); airbrush(g, b[0] + 4, b[1], 7, 7, C.shade, .5 * cr2); }
  if (q > .15) { soft(g, path(ribbon([[318, 288], [334, 296], [345, 307], [348, 320]], u => 3 * Math.sin(Math.PI * u) + .2)), rgba(C.shade, .7 * q), 1.8); soft(g, path(ribbon([[254, 290], [243, 299], [237, 310], [238, 320]], u => 2.6 * Math.sin(Math.PI * u) + .2)), rgba(C.shade, .6 * q), 1.8); }   // cheeks pushed aside
  }
  if (w > .5) for (const c of [[[269, 176], [272, 183]], [[285, 175], [283, 182]]]) line(g, c, rgba(C.shade, (w - .5) * 1.8), 1.8);
  if (look.bindi) { g.fillStyle = '#8e1220'; g.fill(oval(276, 166, 5, 5.2)); g.fillStyle = 'rgba(255,170,150,.6)'; g.fill(oval(274.6, 164.4, 1.3, 1.2)); }
  // ---- ear, then the hair that falls over it
  const ear = path([[404, 240, 1], [424, 244], [437, 258], [436, 272], [429, 282], [419, 285], [411, 280], [406, 270, 1]]); g.fillStyle = C.skin; g.fill(ear); inside(g, ear, () => soft(g, [[414, 232], [445, 242], [431, 270], [419, 266]], rgba(C.shade, .9), 4)); g.strokeStyle = L; g.lineWidth = 1.8; g.stroke(ear);
  g.save(); g.beginPath(); g.rect(0, 0, 330, 206); g.clip(); hair(g, FAR, false); g.restore();
  hair(g, NEAR, true);
  if (look.fringe) fringe(g);
  for (const [c, t] of [[[[324, 108], [333, 140], [352, 176], [384, 216], [404, 262], [402, 300]], 3.2], [[[322, 104], [329, 142], [342, 178], [362, 206]], 2], [[[226, 112], [216, 150], [212, 196], [203, 240], [208, 278]], 2.8]]) { g.fillStyle = C.hair; g.fill(path(ribbon(c, u => t * Math.sin(Math.PI * Math.min(1, .15 + u * .85)) + .4))); }
  if (!look.fringe) line(g, [[311, 22], [300, 42], [291, 66], [287, 92]], rgba('#c9a48a', .55), 1.7);   // the parting
  if (look.jhumka) jhumka(g, 422, 281, 1.75, 0);
  if (look.pearl) { g.fillStyle = '#6a4a4c'; g.fill(oval(418.5, 273, 8, 8)); const P = oval(418.5, 273, 7, 7); g.fillStyle = '#fbf3ea'; g.fill(P); inside(g, P, () => { soft(g, oval(421, 277.5, 6, 4), '#c9a9b4', 2); airbrush(g, 416, 270, 3.2, 2.8, '#ffffff', 1); }); }
  if (look.stud) { const [f, d, h] = look.stud; g.fillStyle = '#5a2412'; g.fill(oval(418.5, 273, 7.4, 7.4)); g.fillStyle = '#f0b850'; g.fill(oval(418.5, 273, 6.4, 6.4)); g.fillStyle = d; g.fill(oval(418.5, 273, 4.7, 4.7)); g.fillStyle = f; g.fill(oval(417.8, 272.2, 3.5, 3.5)); g.fillStyle = h; g.fill(oval(416.7, 271, 1.4, 1.2)); }
}
