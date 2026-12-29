// Character images: ?look=traditional | modern | blue (her), colleague | manager (add &face=1 for a second expression), desk (add &light=morning | afternoon | dusk).
import {canvas, airbrush, vgrad} from '../cel-anime-80s/engine/cel.js';
import {makePost} from '../cel-anime-80s/engine/post.js';
import {room} from '../cel-anime-80s/main.js';
import {head, backHair, cast} from './head.js';
import {kurta, tee, cardigan, mustard, olive} from './clothes.js';
import {managerHead} from './manager.js';
import {wood, laptop, cup, phone} from './desk.js';
const W = 1080, H = 1920, S = 1.44, OX = 540 - 326 * S, OY = 78, B = 1.36;   // B: body size against the head
const COLLEAGUE = {fringe: true, round: true, cut: .5, pearl: false, colours: {skin: '#d99a6c', warm: '#cc7f50', shade: '#ab6244', deep: '#8c4c3a', light: '#f0bd90', hair: '#3b211a', hair2: '#24120f', gloss: '#a06a4c', lip: '#c4605a', brow: '#2c1712'}};
const MANAGER = {front: true, colours: {skin: '#dda06c', warm: '#c67f4e', shade: '#a85c3a', deep: '#84452e', light: '#f0bd88'}};
export const LOOKS = {
  traditional: {bindi: true, jhumka: true, wear: kurta, e: {open: 1, smile: .15, look: [-.35, .1], worry: .12}}, modern: {stud: ['#f04b50', '#a01c30', '#ffd9d0'], wear: tee, e: {open: .98, smile: .8, look: [-.3, 0], worry: 0}},
  blue: {pearl: true, wear: cardigan, e: {open: .98, smile: .8, look: [-.3, 0], worry: 0}},
  colleague: {...COLLEAGUE, wear: mustard, flip: true, wall: ['#f3d9b8', '#d9a98c'], e: {open: .8, smile: .55, look: [-.95, .1], worry: -.3, arch: 7, talk: .3}, e2: {open: .7, smile: 1, look: [-1, .1], worry: -.55, arch: 9, polite: {far: 22, near: 38, liftF: 1, liftN: 10, dip: 1.6}}},
  manager: {...MANAGER, wear: olive, wide: 1.06, wall: ['#cfd2c4', '#a3a294'], e: {}, e2: {talk: .5, worry: .5}},
};
export const POST = {bloom: .7, halo: .12, sk: .05, scan: 0, grille: 0, bleed: 1, rshift: 0, soft: 0, glow: .12, corner: .2, noiseA: .012, contrast: .08, lift: .02, sat: 1.02, tint: [1, 1, 1]};
export function person(h, look, e) {   // body, then head, as that person
  cast(look, () => { if (!look.front) backHair(h); h.save(); h.translate(328, 404); h.scale(B * (look.wide || 1), B); h.translate(-328, -404); look.wear(h); h.restore(); (look.front ? managerHead(h, e) : head(h, look, e)); });
}
export function backdrop(g, [a, b]) {   // a plain, softly lit wall behind the people on a call
  vgrad(g, 0, 0, W, H, [[0, a], [1, b]]); g.save(); g.filter = 'blur(16px)'; g.fillStyle = 'rgba(120,70,60,.28)'; g.fillRect(70, 260, 300, 26); g.fillRect(70, 560, 300, 26); ['#c98a5a', '#a86a58', '#d9b07a', '#8f6a68', '#c48f7a'].forEach((c, i) => { g.fillStyle = c; g.fillRect(90 + i * 50, 330 + i % 2 * 30, 40, 230 - i % 2 * 30); });
  g.fillStyle = '#6f8a58'; for (const [x, y, r] of [[950, 700, 1.1], [1000, 620, 1.5], [900, 640, .7], [1010, 760, 1.9]]) { g.beginPath(); g.ellipse(x, y, 120, 34, -r, 0, 7); g.fill(); } g.fillStyle = '#b9714c'; g.fillRect(890, 800, 170, 190); g.restore(); airbrush(g, 820, 240, 700, 480, '#fff3d6', .6);
}
export async function setup(cv) {
  const q = new URLSearchParams(location.search), name = q.get('look') || 'traditional', light = q.get('light') || 'morning'; cv.width = W; cv.height = H; const post = makePost(cv), [sc, g] = canvas(W, H), [gc, e] = canvas(W, H);
  const mask = (c, f) => { e.save(); e.setTransform(1, 0, 0, 1, 0, 0); const [m, k] = canvas(W, H); k.drawImage(c, 0, 0); k.globalCompositeOperation = 'source-in'; k.fillStyle = '#000'; k.fillRect(0, 0, W, H); e.drawImage(m, 0, 0); e.restore(); };
  if (name === 'desk') { const [bg, be] = room(light), look = LOOKS.blue, dusk = light === 'dusk'; return () => {
    g.drawImage(bg, -20, 0); e.drawImage(be, -20, 0); const [her, h] = canvas(W, H); h.translate(8, 282); h.scale(1.7, 1.7); backHair(h); h.save(); h.translate(328, 404); h.scale(1.32, 1.32); h.translate(-328, -404); look.wear(h); h.restore();
    head(h, look, dusk ? {open: .72, sad: .5, worry: .85, look: [.75, 1], screen: 1} : {open: .95, smile: .35, worry: .1, look: [-.35, .5], screen: .5}); h.setTransform(1, 0, 0, 1, 0, 0); h.drawImage(wood(light), 0, 0);
    if (!dusk) { h.globalCompositeOperation = 'soft-light'; h.fillStyle = 'rgba(255,240,214,.3)'; h.fillRect(0, 0, W, 0); h.globalCompositeOperation = 'source-over'; }
    g.drawImage(her, 0, 0); mask(her); laptop(g, e); cup(g, {steam: light === 'morning' ? 1 : light === 'afternoon' ? 0 : 0, level: light === 'dusk' ? .92 : 1}); phone(g, e, dusk ? 1 : 0);
    post.render(sc, gc, 1, null, {...POST, bloom: dusk ? .7 : .35, scan: .04, corner: dusk ? .22 : .08});
  }; }
  const look = LOOKS[name], [bg, be] = look.wall ? [] : room();
  return () => {
    g.setTransform(1, 0, 0, 1, 0, 0); e.fillStyle = '#000'; e.fillRect(0, 0, W, H);
    if (look.wall) backdrop(g, look.wall); else { g.save(); g.filter = 'blur(9px)'; g.drawImage(bg, -80, -40, 1240, 2060); g.restore(); airbrush(g, 540, 1800, 900, 500, '#120a24', .5); e.save(); e.globalAlpha = .5; e.filter = 'blur(12px)'; e.drawImage(be, -80, -40, 1240, 2060); e.restore(); }
    const [her, h] = canvas(W, H); if (look.flip) { h.translate(W, 0); h.scale(-1, 1); } h.translate(OX, OY); h.scale(S, S); person(h, look, q.get('face') ? look.e2 : look.e);
    g.drawImage(her, 0, 0); mask(her); post.render(sc, gc, 1, null, look.wall ? {...POST, bloom: .3, corner: .1} : POST);
  };
}
