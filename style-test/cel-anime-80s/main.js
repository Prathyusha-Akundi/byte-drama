// The shot as an 80s cel: airbrushed painting behind, flat cels in front, light through the back, played off tape.
import {canvas, cel, path, line, airbrush, vgrad, rgba, mix as tone, rng, LWK} from './engine/cel.js';
import {head, backHair, sway, POLITE, FALL} from '../character/head.js';
import {kurta} from '../character/clothes.js';
import {makePost} from './engine/post.js';
import {perf, mix, ss} from '../shot.js';
const W = 1080, H = 1920;
const RIM = '#ff9a55';
const oval = (x, y, a, b, r = 0) => { const p = new Path2D(); p.ellipse(x, y, a, b, r, 0, 7); return p; };
const quad = (...p) => path(p.map(([x, y]) => [x, y, 1]));

const DAY = {   // the same view at three times: sky top to bottom, sun, clouds and their lit edge, city far and near, window frame and its lit edge, sill, wall
  dusk: {sky: ['#251d5c', '#5a3286', '#b9478c', '#f4735f', '#ffc56b', '#ffe09a'], sun: '#ffd27a', glow: '#a0491c', clouds: ['#8b4a9c', '#7a439a', '#e2677f', '#ee7f70', '#ffa56a'], edge: ['#e07aa8', '#ffd9a0'], far: ['#7b3f7c', '#c05f7c'], near: ['#33205c', '#57306f'], frame: '#241a3c', lit: ['#ff9b66', '#c4668a'], sill: ['#a4566e', '#4b2b52'], wall: ['#2c1e45', '#1a1230']},
  morning: {sky: ['#9fb4e6', '#c3bfe8', '#f0c8d8', '#ffd3c0', '#ffe2b4', '#fff2d2'], sun: '#fff3c8', glow: '#5a4428', clouds: ['#d9d6f2', '#e2d3ee', '#ffe3dc', '#ffdccb', '#fff0dc'], edge: ['#fff0f4', '#fffaf0'], far: ['#b9aed6', '#efc8cc'], near: ['#8f86bd', '#cfa6bc'], frame: '#7d5a78', lit: ['#fff0cc', '#f9cdbb'], sill: ['#ecc0ac', '#a97c90'], wall: ['#96708c', '#6f5478']},
  afternoon: {sky: ['#4a97d8', '#6fb2e4', '#a2d0ea', '#d6e6e2', '#fbe9ba', '#ffe29a'], sun: '#ffefb0', glow: '#6a4c18', clouds: ['#f1f7fd', '#e6f1fb', '#ffffff', '#fffaf0', '#fff4d6'], edge: ['#ffffff', '#fff3cf'], far: ['#8fb0d6', '#d8d6c8'], near: ['#6683b4', '#b0aebc'], frame: '#6e4e68', lit: ['#ffe39a', '#f2c690'], sill: ['#f0bd80', '#a87672'], wall: ['#8f687e', '#684c6a']},
};
export function room(light = 'dusk') {   // painted once: colour plate g and the light plate e behind it
  const D = DAY[light], night = light === 'dusk';
  const [c, g] = canvas(W + 80, H), [k, e] = canvas(W + 80, H), R = rng(5); e.fillStyle = '#000'; e.fillRect(0, 0, W + 80, H);
  vgrad(g, 0, 0, W + 80, 1160, [0, .25, .5, .72, .92, 1].map((o, i) => [o, D.sky[i]]));
  airbrush(g, 850, 1010, 520, 330, D.sun, .75); airbrush(e, 850, 1010, 330, 200, D.glow, .5);
  for (let i = 0; i < 34; i++) { g.fillStyle = `rgba(255,240,255,${(.25 + R() * .5) * night})`; g.beginPath(); g.arc(R() * W, R() * 330, .8 + R() * 1.6, 0, 7); g.fill(); }
  [[250, 235, 300, D.clouds[0]], [900, 180, 300, D.clouds[1]], [880, 520, 330, D.clouds[2]], [230, 610, 300, D.clouds[3]], [960, 700, 280, D.clouds[4]]].forEach(([x, y, w, col], i) => {   // clouds, lit from below
    for (let j = 0; j < 16; j++) { const u = j / 15 * 2 - 1, r = (1 - u * u) * 58 + 16; airbrush(g, x + u * w, y + R() * 16, r * 1.7, r * .55, col, .5); airbrush(g, x + u * w, y + 16 + R() * 10, r * 1.6, r * .22, D.edge[i < 2 ? 0 : 1], .5); }
  });
  for (const [far, col, low] of [[1, ...D.far], [0, ...D.near]]) for (let x = -20; x < W + 80;) {   // the city
    const w = 60 + R() * 90, y = (far ? 830 : 920) + R() * 130; vgrad(g, x, y, w, 1160 - y, [[0, col], [1, low]]);
    for (let a = x + 12; a < x + w - 14; a += 22) for (let b = y + 18; b < 1100; b += 30) if (R() < (far ? .16 : .3)) { const q = R() < .75 ? '#ffd98a' : '#8fe6ff'; g.fillStyle = night ? q : 'rgba(255,255,255,.4)'; g.fillRect(a, b, 9, 13); if (night) { e.fillStyle = tone('#000000', q, .75); e.fillRect(a, b, 9, 13); } }
    x += w + R() * 16;
  }
  const frame = (x, y, w, h) => { for (const q of [g, e]) { q.fillStyle = q === g ? D.frame : '#000'; q.fillRect(x, y, w, h); } };
  frame(0, 0, 96, H); frame(640, 0, 34, 1130); frame(0, 360, W + 80, 30); frame(0, 1110, W + 80, 480);
  g.fillStyle = D.lit[0]; g.fillRect(96, 0, 5, 1110); g.fillRect(674, 0, 5, 1110); g.fillStyle = D.lit[1]; g.fillRect(96, 356, W, 5);
  vgrad(g, 0, 1104, W + 80, 40, [[0, D.sill[0]], [1, D.sill[1]]]); vgrad(g, 0, 1144, W + 80, 420, [[0, D.wall[0]], [1, D.wall[1]]]);
  return [c, k];
}
function table() {
  const [c, g] = canvas(W, H); vgrad(g, 0, 1510, W, 410, [[0, '#a85f55'], [.3, '#7c4156'], [1, '#3b2145']]);
  g.save(); g.beginPath(); g.rect(0, 1510, W, 410); g.clip(); const R = rng(8);
  for (let i = 0; i < 60; i++) { g.strokeStyle = i % 3 ? 'rgba(40,14,44,.16)' : 'rgba(255,180,130,.13)'; g.lineWidth = 1 + R() * 4; const y = 1520 + R() * 400, x = R() * W - 300; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 300, y + 8 * (R() - .5), x + 500 + R() * 500, y); g.stroke(); }
  airbrush(g, 120, 1790, 480, 130, '#7f8cf0', .62); airbrush(g, 90, 1780, 280, 66, '#c9d4ff', .55); airbrush(g, 960, 1530, 420, 70, '#ffa765', .5); airbrush(g, 690, 1712, 210, 42, '#25102f', .6); g.restore();
  g.fillStyle = '#ffb27a'; g.fillRect(0, 1508, W, 5);
  return c;
}

// ---------- her: drawn once per drawing, then moved with the camera
const HS = 1.7, HX = 8, HY = 282, BODY = 1.32, LOOK = {bindi: true, jhumka: true}, Q = 1.08;
// ---------- her acting, drawing by drawing (10 a second)
// 0-0.5 the polite smile, quite still. 0.5 eyes drop into a slow blink. 1.0 near corner of the mouth goes, 1.2 the far one. 1.2-2.0 shoulders sink on a breath out. Then she stays sad.
const pick = new URLSearchParams(location.search).get('smile'), SMILE = POLITE[(pick || 3) - 1];   // ?smile=1..4 holds one of the four smiles
const LIDS = [.72, .52, .24, 0, 0, .2, .46, .62, .7], SAD = {open: .84 * .88, worry: 1.15 * .75, look: [.8, 1.1]};
function acting(n) {
  if (pick) n = 0;
  const t = n / 10, i = n - 5, k = n - 10, sink = ss(1.2, 2, t), eyes = ss(.4, .8, t);
  return {
    sink, breath: -.9 * ss(.8, 1.2, t) + 1.5 * ss(1.2, 1.9, t) + (Math.sin(2.8 * 2.1) - .6) * ss(1.9, 2.5, t),   // a small breath in, then out
    face: {
      open: i < 0 ? .8 : LIDS[i] ?? SAD.open, worry: mix(.8, SAD.worry, ss(1, 1.6, t)), look: [mix(.75, SAD.look[0], eyes), mix(.85, SAD.look[1], eyes)],
      ...(k < 0 ? {polite: SMILE} : k < FALL.length ? {polite: FALL[k]} : {sad: .5}), screen: 1,
    },
  };
}
function drawHer(n) {
  const [c, g] = canvas(W * Q, H * Q), {sink, breath, face} = acting(n), by = 2.5 * breath + 14 * sink;
  sway.ph = n * .34; sway.a = 3;
  const at = (f, tilt, dy = 0) => { g.save(); g.scale(Q, Q); g.translate(HX, HY + by + dy); g.scale(HS, HS); if (tilt) { g.translate(331, 400 + 6 * sink); g.rotate(mix(-.025, .04, sink)); g.translate(-331, -400); } f(); g.restore(); };
  at(() => backHair(g), 1); at(() => { g.translate(328, 404); g.scale(BODY, BODY); g.translate(-328, -404); kurta(g); }, 0, -5 * (1 - sink));   // shoulders held a little high until she lets go
  at(() => head(g, LOOK, face), 1);
  return c;
}
function props(g, e, p) {
  cel(g, quad([-20, 1352], [398, 1322], [384, 1662], [-20, 1710]), {f: '#7480ab', s: '#444a7c', h: '#aab6de', l: '#1b1a3a', lw: 4, sh: [quad([-20, 1490], [390, 1590], [384, 1662], [-20, 1710])], hi: [quad([60, 1340], [150, 1330], [20, 1560], [-20, 1560], [-20, 1470])]});
  cel(g, quad([-20, 1710], [384, 1662], [400, 1676], [-20, 1732]), {f: '#2c2850', l: '#141128', lw: 3}); cel(g, oval(172, 1512, 22, 23), {f: '#e9efff', l: '#4a5288', lw: 2.5}); e.fillStyle = '#6f7fb0'; e.fill(oval(172, 1512, 20, 21));
  for (const [c, w] of [[g, 7], [e, 6]]) { c.strokeStyle = c === g ? '#f2f6ff' : '#7f93dd'; c.lineWidth = w; c.beginPath(); c.moveTo(-20, 1349); c.lineTo(399, 1319); c.lineTo(385, 1660); c.stroke(); }
  // cold tea, a skin on top, no steam
  const cl = {l: '#40264a', lw: 3.6};
  cel(g, oval(676, 1690, 160, 42), {f: '#e8dbe2', s: '#9d83a8', so: [-10, -12], ...cl}); cel(g, oval(672, 1684, 100, 24), {f: '#a98db0'});
  cel(g, [[768, 1545], [820, 1534], [842, 1580], [812, 1628], [754, 1636], [758, 1614], [798, 1606], [816, 1578], [802, 1556], [768, 1566]], {f: '#e0ccd6', s: '#9d83a8', so: [-5, -7], ...cl});
  cel(g, [[556, 1512, 1], [560, 1590], [588, 1662], [630, 1692], [708, 1692], [748, 1662], [776, 1590], [780, 1512, 1]], {f: '#f4eaee', s: '#ab90b4', h: '#fff', sh: [[[708, 1500], [790, 1500], [780, 1600], [740, 1700], [640, 1700], [700, 1650], [722, 1580]]], rim: {c: RIM, d: [-6, 0]}, ...cl});
  line(g, [[561, 1560], [600, 1574], [668, 1580], [736, 1574], [776, 1560]], '#c8405a', 6);
  cel(g, oval(668, 1512, 112, 29), {f: '#fff8f6', ...cl}); cel(g, oval(668, 1515, 98, 22), {f: '#9a5c3a', s: '#6a3a34', so: [0, 9], h: '#c08a5c', hi: [[[600, 1514], [650, 1503], [720, 1508], [738, 1517], [680, 1528], [620, 1526]]], l: '#5a2c34', lw: 2.4}); line(g, [[612, 1518], [650, 1512], [690, 1520], [728, 1514]], '#dcae82', 2.6);
  // phone, backlit while it rings
  g.save(); e.save(); for (const c of [g, e]) c.translate(3 * p.buzz, 1.2 * p.buzz); const lit = p.pulse;
  cel(g, path([[828, 1852], [857, 1692], [862, 1684], [871, 1681], [1024, 1691], [1032, 1695], [1034, 1705], [1010, 1866], [1006, 1874], [996, 1876], [838, 1864], [830, 1860]], true, .5), {f: '#2b2744', s: '#15122a', h: '#8b8fc6', ho: [3, 4], l: '#0c0918', lw: 4});
  const scr = quad([878, 1697], [1018, 1706], [996, 1856], [846, 1844]); g.fillStyle = tone('#263463', '#3f7be0', lit); g.fill(scr); e.fillStyle = tone('#000000', '#12305e', lit); e.fill(scr);
  const sh = (o, a, b) => { g.fillStyle = tone(a, b, lit); g.fill(o); e.fillStyle = tone('#000000', b, lit * .22); e.fill(o); };
  sh(oval(944, 1745, 32, 23), '#6378b0', '#eaf6ff'); g.fillStyle = '#24407e'; g.fill(oval(943, 1739, 11, 9)); g.fill(oval(943, 1757, 19, 7)); sh(oval(893, 1812, 23, 16), '#8c3048', '#ff4a50'); sh(oval(969, 1818, 23, 16), '#2c7462', '#2fdc74');
  if (lit > .1) for (const [i, r] of [[0, 34], [1, 58]]) for (const c of [g, e]) { c.strokeStyle = c === g ? `rgba(160,225,255,${lit * (1 - i * .35)})` : `rgba(60,130,200,${lit * .7})`; c.lineWidth = 7; c.lineCap = 'round'; c.beginPath(); c.ellipse(950, 1668, r * 1.25, r, 0, -2.5, -.64); c.stroke(); }
  g.restore(); e.restore();
}

export async function setup(cv) {
  cv.width = W; cv.height = H; const post = makePost(cv), [sc, g] = canvas(W, H), [gc, e] = canvas(W, H), [A, Ae] = room(), D = table(), [mask, m] = canvas(W, H);
  const raw = new URLSearchParams(location.search).get('raw');
  let her, lastN = -1;
  return t => {
    const n = Math.floor(t * 10 + 1e-6), c = perf(t), z = 1.02 + .05 * c.push;   // drawings on threes (10 a second); camera and phone light on ones
    for (const q of [g, e]) { q.setTransform(1, 0, 0, 1, 0, 0); q.fillStyle = '#000'; q.fillRect(0, 0, W, H); }
    const cam = k => [z * k, 0, 0, z * k, 540 - (540 + 6 * c.push) * z * k, 960 - (960 + 24 * c.push) * z * k];
    g.setTransform(...cam(.99)); e.setTransform(...cam(.99)); g.drawImage(A, -8 - 14 * c.push, 0); e.drawImage(Ae, -8 - 14 * c.push, 0);
    const M = cam(1); if (n !== lastN) { her = drawHer(n); lastN = n; }
    m.setTransform(1, 0, 0, 1, 0, 0); m.clearRect(0, 0, W, H); m.setTransform(...M); m.drawImage(her, 0, 0, W, H);
    m.drawImage(D, 0, 0);
    g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(mask, 0, 0); e.setTransform(1, 0, 0, 1, 0, 0);   // her silhouette blocks the light behind
    m.setTransform(1, 0, 0, 1, 0, 0); m.globalCompositeOperation = 'source-in'; m.fillStyle = '#000'; m.fillRect(0, 0, W, H); m.globalCompositeOperation = 'source-over'; e.drawImage(mask, 0, 0);
    g.setTransform(...M); e.setTransform(...M); props(g, e, c);
    post.render(sc, gc, Math.round(t * 30), null, raw ? {bloom: 0, halo: 0, scan: 0, grille: 0, glow: 0, corner: 0, noiseA: 0} : {bloom: .7, scan: .06, grille: .02, glow: .25, corner: .22});
  };
}
