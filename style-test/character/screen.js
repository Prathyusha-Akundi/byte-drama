// Screens for episodes: people placed anywhere, call windows, her report, and a phone lying on the desk.
import {path, line, airbrush, vgrad, rgba, rng} from '../cel-anime-80s/engine/cel.js';
import {BLUR, oval, inside, soft} from './head.js';
import {LOOKS, person, backdrop} from './main.js';
const W = 1080, H = 1920;
export const box = (x, y, w, h, r) => { const p = new Path2D(); p.roundRect(x, y, w, h, r); return p; };
// one person: cx is the middle of the face, top the top of the hair, s the size (1.44 = the approved portraits). move: {tilt, dy}
export function figure(g, name, e, {cx, top, s, tilt = 0, dy = 0}) {
  const look = LOOKS[name], k = BLUR.k, f = look.flip ? -1 : 1, mid = look.front ? 327 : 310; BLUR.k = k * s / 1.6; g.save();
  g.translate(cx - f * mid * s, top - (look.front ? -8 : 19) * s + dy); g.scale(f * s, s); if (tilt) { g.translate(328, 420); g.rotate(tilt); g.translate(-328, -420); } person(g, look, e); g.restore(); BLUR.k = k;
}
const ROUND_BTN = (g, x, y, r, c, icon) => { soft(g, oval(x, y + 4, r, r), 'rgba(20,8,30,.4)', 6); g.fillStyle = c; g.fill(oval(x, y, r, r)); g.save(); g.translate(x, y); g.scale(r / 40, r / 40); icon(g); g.restore(); };
const handset = down => g => { g.rotate(down ? 0 : -2.2); g.fillStyle = '#fff'; g.fill(path([[-24, 6], [-22, -6], [0, -11], [22, -6], [24, 6], [12, 9, 1], [9, 0, 1], [-9, 0, 1], [-12, 9, 1]])); };
export function callWindow(g, {x, y, w, h, name, e, s = h * .00178, open = 1}) {   // open 0-1: it pops in and shrinks away
  if (open <= 0) return; g.save(); g.translate(x + w / 2, y + h / 2); g.scale(open, open); g.translate(-x - w / 2, -y - h / 2); g.globalAlpha = Math.min(1, open * 1.6);
  const P = box(x, y, w, h, 26); soft(g, box(x + 6, y + 18, w - 12, h, 26), 'rgba(20,8,40,.55)', 22);
  inside(g, P, () => { g.save(); g.translate(x, y); g.scale(w / W, w / W); g.fillStyle = LOOKS[name].wall[0]; g.fillRect(0, 0, W, H); backdrop(g, LOOKS[name].wall); g.restore(); figure(g, name, e, {cx: x + w * .5, top: y + h * .12, s}); vgrad(g, x, y + h - 110, w, 110, [[0, 'rgba(20,10,30,0)'], [1, 'rgba(20,10,30,.55)']]); });
  g.strokeStyle = '#fff6ea'; g.lineWidth = 7; g.stroke(P); ROUND_BTN(g, x + w - 50, y + 50, 26, '#f0525a', handset(1)); g.restore();   // the button sits high: captions run along the bottom
}
export function report(g, pct, {open = 1, glow = 0} = {}) {   // her work: x 80-1000, y 330-1560
  if (open <= 0) return; g.save(); g.translate(540, 945); g.scale(open, open); g.translate(-540, -945); g.globalAlpha = Math.min(1, open * 1.5);
  const x = 80, y = 330, P = box(x, y, 920, 1230, 30), R = rng(4), done = pct >= 1; if (glow) soft(g, box(x - 14, y - 14, 948, 1258, 40), rgba('#ffd592', .8 * glow), 40); soft(g, box(x + 8, y + 26, 904, 1220, 30), 'rgba(20,8,40,.5)', 28); const pg = g.createLinearGradient(0, y, 0, y + 1230); pg.addColorStop(0, '#3a3263'); pg.addColorStop(1, '#2a2349'); g.fillStyle = pg; g.fill(P);
  inside(g, P, () => { g.fillStyle = '#4d4380'; g.fillRect(x, y, 920, 62); ['#f0757a', '#f3c25c', '#7cc58a'].forEach((c, i) => { g.fillStyle = c; g.fill(oval(x + 42 + i * 36, y + 31, 11, 11)); }); });
  g.textBaseline = 'alphabetic'; g.fillStyle = '#fff4e0'; g.font = '78px cg'; g.fillText('My report', 136, 486); g.fillStyle = done ? '#7be0a4' : '#ff9d54'; g.font = '104px anton'; g.textAlign = 'right'; g.fillText(`${Math.round(pct * 100)}%`, 880, 496); g.textAlign = 'left';
  g.fillStyle = '#4d4478'; g.fill(box(136, 524, 744, 30, 15)); g.fillStyle = done ? '#66cf92' : '#ff9d54'; g.fill(box(136, 524, Math.max(30, 744 * pct), 30, 15));
  const row = (k, f) => { const on = Math.min(1, Math.max(0, pct * 14.4 - k)); f(0, '#433a6c', 1); if (on) f(1, null, on); };   // the page fills from the top as the work gets done
  for (let k = 0; k < 4; k++) row(k, (i, c, u) => { g.fillStyle = c || '#b9b0dc'; g.fill(box(136, 612 + k * 46, (760 - 190 * R() * (1 - i) - (i ? 60 : 0)) * u, 18, 9)); });
  for (let k = 0; k < 6; k++) row(4 + k, (i, c, u) => { const h = [120, 190, 150, 240, 200, 280][k]; g.fillStyle = c || ['#8dc0dd', '#f0934a', '#8dc0dd', '#f0934a', '#8dc0dd', '#58b581'][k]; g.fill(box(150 + k * 126, 1120 - h * u, 84, h * u, 10)); }); g.fillStyle = '#6a609a'; g.fillRect(136, 1120, 760, 5);
  for (let k = 0; k < 7; k++) row(10 + k * .55, (i, c, u) => { g.fillStyle = c || '#b9b0dc'; g.fill(box(136, 1176 + k * 46, (740 - 200 * R() * (1 - i) - (i ? 40 : 0)) * u, 18, 9)); });
  g.strokeStyle = '#8f84c4'; g.lineWidth = 3; g.stroke(P); g.restore();
}
const SKY = {morning: ['#c3cdf0', '#f3d3dc', '#ffe6c4'], afternoon: ['#8fc4ea', '#cfe6ee', '#fbe9c2'], dusk: ['#3a2a72', '#a2468c', '#f49a6a'], night: ['#14102c', '#251a48', '#3d2658']};
export function desktop(g, light) { const c = SKY[light]; vgrad(g, 0, 0, W, H, [[0, c[0]], [.55, c[1]], [1, c[2]]]); airbrush(g, 860, 1500, 620, 420, c[2], .7); airbrush(g, 160, 260, 520, 320, '#ffffff', light === 'dusk' || light === 'night' ? .06 : .35); }
export function deskTop(g, light) {   // the desk from above
  const day = light !== 'dusk', R = rng(9); vgrad(g, 0, 0, W, H, day ? [[0, '#e6b48e'], [.5, '#cf9678'], [1, '#a87468']] : [[0, '#a2606a'], [1, '#4a2a50']]);
  for (let i = 0; i < 90; i++) { g.strokeStyle = i % 3 ? 'rgba(90,36,40,.12)' : 'rgba(255,226,180,.2)'; g.lineWidth = 2 + R() * 6; const y = R() * H, x = R() * W - 400; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 400, y + 20 * (R() - .5), x + 700 + R() * 600, y); g.stroke(); }
  g.save(); g.rotate(-.42); vgrad(g, -900, 420, 2400, 240, [[0, 'rgba(255,244,210,0)'], [.5, `rgba(255,244,210,${day ? .5 : .1})`], [1, 'rgba(255,244,210,0)']]); vgrad(g, -900, 900, 2400, 300, [[0, 'rgba(255,244,210,0)'], [.5, `rgba(255,244,210,${day ? .4 : .08})`], [1, 'rgba(255,244,210,0)']]); g.restore();
}
export function cupTop(g, x, y, r, t, steam = 1) {   // the same cup from above
  soft(g, oval(x + 14, y + 22, r * 1.55, r * 1.5), 'rgba(70,24,40,.5)', 20); for (const [k, c] of [[1.5, '#fff6f0'], [1.18, '#eedcdc']]) { g.fillStyle = c; g.fill(oval(x, y, r * k, r * k)); } g.strokeStyle = '#d5545f'; g.lineWidth = 6; g.stroke(oval(x, y, r * 1.38, r * 1.38)); g.strokeStyle = '#6b4048'; g.lineWidth = 2.6; g.stroke(oval(x, y, r * 1.5, r * 1.5));
  const Q = path([[x + r * .7, y + r * .5], [x + r * 1.3, y + r * .86], [x + r * 1.42, y + r * 1.14], [x + r * 1.14, y + r * 1.24], [x + r * .46, y + r * .8]]); g.fillStyle = '#fff6f0'; g.fill(Q); g.stroke(Q); g.fillStyle = '#fffaf6'; g.fill(oval(x, y, r, r)); g.stroke(oval(x, y, r, r)); const T = oval(x, y, r * .86, r * .86); g.fillStyle = '#b0703f'; g.fill(T); inside(g, T, () => { soft(g, oval(x + r * .3, y + r * .4, r * .7, r * .6), '#c98a52', 12); soft(g, oval(x - r * .3, y - r * .4, r * .4, r * .14, -.6), 'rgba(255,230,190,.8)', 6); }); g.stroke(T);
  if (steam) for (const k of [0, 1.7, 3.1]) soft(g, path(ribbonUp(x - 40 + k * 26, y, t + k)), 'rgba(255,252,246,.55)', 13);
}
const ribbonUp = (x, y, t) => { const L = [], R = []; for (let i = 0; i <= 10; i++) { const u = i / 10, X = x + 34 * u * Math.sin(u * 5 - t * 2), w = 22 * Math.sin(Math.PI * Math.min(1, .1 + u * .9)); L.push([X - w, y - u * 260]); R.push([X + w, y - u * 260]); } return L.concat(R.reverse()); };
export function phoneTop(g, e, {x = 440, y = 730, time, ring = 0, tilt = -.07, face}) {   // lying on the desk; ring 0-1; face: the caller's expression
  g.save(); e.save(); for (const q of [g, e]) { q.translate(x, y); q.rotate(tilt); } soft(g, box(-196, -316, 420, 680, 60), 'rgba(60,20,40,.55)', 26); if (ring) { airbrush(g, 0, 0, 560, 640, '#7fc4ff', .4 * ring); airbrush(e, 0, 0, 420, 520, '#1c4a80', .4 * ring); }
  const P = box(-205, -335, 410, 670, 58), S = box(-185, -315, 370, 630, 42); g.fillStyle = '#2c2546'; g.fill(P); g.strokeStyle = '#181128'; g.lineWidth = 4; g.stroke(P);
  inside(g, S, () => { vgrad(g, -190, -320, 380, 640, ring ? [[0, '#7cc6ff'], [.5, '#4a8ae6'], [1, '#3a55b8']] : [[0, '#4a4f86'], [1, '#2a2650']]); soft(g, [[-190, -320], [40, -320], [-120, 320], [-190, 320]], 'rgba(255,255,255,.14)', 12); });
  g.fillStyle = '#fffaf0'; g.textAlign = 'center'; g.font = `${ring ? 84 : 150}px anton`; g.fillText(time, 0, ring ? -196 : -20); g.textAlign = 'left';
  if (ring) { const A = oval(0, -30, 118, 118); g.save(); g.fillStyle = '#f3d9b8'; g.fill(A); inside(g, A, () => figure(g, 'colleague', face, {cx: 0, top: -128, s: .56})); g.restore(); g.strokeStyle = '#fff6ea'; g.lineWidth = 7; g.stroke(A);
    for (const [k, c, f] of [[-92, '#f0525a', handset(1)], [92, '#46c07e', handset(0)]]) ROUND_BTN(g, k, 212, 52, c, f); }
  g.restore(); e.restore();
}
