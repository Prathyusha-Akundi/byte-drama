// Her desk for episode 4: the approved desk shot in three lights, with softer laptop, cup and phone. ?look=desk&light=morning|afternoon|dusk
import {canvas, path, line, airbrush, vgrad, rgba, rng} from '../cel-anime-80s/engine/cel.js';
import {oval, inside, soft} from './head.js';
const W = 1080, H = 1920, quad = (...p) => path(p.map(([x, y]) => [x, y, 1]));
const WOOD = {dusk: ['#a85f55', '#7c4156', '#3b2145', '#ffb27a'], morning: ['#d9a37e', '#bd8470', '#8f6068', '#fff0cc'], afternoon: ['#dba071', '#c08062', '#92605c', '#ffe6a6']};
const fill = (g, P, stops, y0, y1) => { const q = g.createLinearGradient(0, y0, 0, y1); stops.forEach((c, i) => q.addColorStop(i / (stops.length - 1), c)); g.fillStyle = q; g.fill(P); };
const edge = (g, P, c, w = 2.4) => { g.strokeStyle = c; g.lineWidth = w; g.lineJoin = 'round'; g.stroke(P); };
export function wood(light) {
  const [c, g] = canvas(W, H), w = WOOD[light], R = rng(8), day = light !== 'dusk'; vgrad(g, 0, 1510, W, 410, [[0, w[0]], [.3, w[1]], [1, w[2]]]); g.save(); g.beginPath(); g.rect(0, 1510, W, 410); g.clip();
  for (let i = 0; i < 60; i++) { g.strokeStyle = i % 3 ? `rgba(70,24,44,${day ? .1 : .16})` : 'rgba(255,200,150,.13)'; g.lineWidth = 1 + R() * 4; const y = 1520 + R() * 400, x = R() * W - 300; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 300, y + 8 * (R() - .5), x + 500 + R() * 500, y); g.stroke(); }
  airbrush(g, 120, 1790, 480, 130, day ? '#e4e6ff' : '#7f8cf0', day ? .35 : .6); airbrush(g, 900, 1560, 460, 90, w[3], .5); g.restore(); g.fillStyle = w[3]; g.fillRect(0, 1508, W, 5); return c;
}
export function laptop(g, e) {   // seen from behind, turned to her
  const L = quad([-20, 1352], [398, 1322], [384, 1662], [-20, 1710]); soft(g, [[-20, 1715], [390, 1668], [430, 1690], [200, 1740], [-20, 1760]], 'rgba(40,14,44,.5)', 12);
  fill(g, L, ['#aeb6d6', '#8f98c2', '#6d74a4'], 1330, 1710); inside(g, L, () => { soft(g, [[60, 1330], [190, 1320], [40, 1580], [-20, 1600], [-20, 1460]], 'rgba(235,240,255,.45)', 20); soft(g, [[240, 1700], [400, 1500], [400, 1700]], 'rgba(62,56,110,.5)', 26); });
  edge(g, L, '#4a3c5c'); const B = path([[-20, 1710, 1], [384, 1662, 1], [401, 1671], [396, 1682], [-20, 1732, 1]]); fill(g, B, ['#5d5a86', '#3f3b66'], 1662, 1732); edge(g, B, '#3a2c4a');
  soft(g, oval(180, 1512, 24, 24), 'rgba(230,238,255,.8)', 5); g.fillStyle = '#f1f5ff'; g.fill(oval(180, 1512, 17, 17)); for (const [c, w, k] of [[g, 5, '#f6f9ff'], [e, 5, '#5a689a']]) line(c, [[-20, 1350, 1], [397, 1320, 1], [384, 1658, 1]], k, w);
}
export function cup(g, {level = 1, steam = 0, t = 0, held = false} = {}) {   // level: how full, steam 0-1
  const l = '#6b4048'; if (!held) { soft(g, oval(700, 1716, 190, 30), 'rgba(50,16,44,.5)', 12);
  const SA = oval(676, 1692, 160, 40); fill(g, SA, ['#fff8f4', '#d9c3cc'], 1652, 1732); edge(g, SA, l); inside(g, SA, () => soft(g, oval(700, 1690, 104, 24), 'rgba(140,96,120,.6)', 9)); }
  const HA = path([[768, 1548], [818, 1536], [842, 1580], [814, 1628], [754, 1638], [760, 1616], [798, 1606], [817, 1578], [802, 1557], [768, 1566]]); fill(g, HA, ['#fff6f2', '#c9aebb'], 1536, 1636); edge(g, HA, l);
  const B = path([[556, 1512, 1], [560, 1590], [588, 1662], [630, 1692], [708, 1692], [748, 1662], [776, 1590], [780, 1512, 1]]); fill(g, B, ['#fffaf6', '#f0dfe2'], 1512, 1692);
  inside(g, B, () => { soft(g, [[716, 1500], [800, 1500], [790, 1620], [740, 1710], [640, 1710], [700, 1650], [724, 1580]], 'rgba(158,116,146,.62)', 16); soft(g, [[582, 1530], [606, 1534], [612, 1620], [628, 1670], [596, 1640]], '#ffffff', 7); line(g, [[556, 1560], [600, 1575], [668, 1581], [736, 1575], [780, 1560]], '#d5545f', 6); line(g, [[556, 1572], [600, 1587], [668, 1593], [736, 1587], [780, 1572]], '#e9a24e', 2.4); });
  edge(g, B, l); const O = oval(668, 1512, 112, 29); fill(g, O, ['#e6d2d6', '#fffaf6'], 1483, 1541); edge(g, O, l);
  const I = oval(668, 1514, 101, 23); g.fillStyle = '#d9c0c6'; g.fill(I); inside(g, I, () => { const y = 1516 + (1 - level) * 22, T = oval(668, y, 98, 21); g.fillStyle = '#b0703f'; g.fill(T); soft(g, oval(640, y - 5, 48, 8), 'rgba(236,178,120,.75)', 5); });
  if (steam) for (const [x, k] of [[628, 0], [672, 1.7], [712, 3.1]]) for (const [w, b, a] of [[30, 13, .5], [9, 4, .5]]) { g.save(); g.filter = `blur(${b}px)`; g.strokeStyle = `rgba(255,252,248,${a * steam})`; g.lineCap = 'round'; for (let i = 0; i < 12; i++) { const u = i / 12, X = v => x + 20 * v ** .8 * Math.sin(v * 5 + k - t * 2), Y = v => 1496 - v * (190 + 30 * Math.sin(k)); g.globalAlpha = Math.sin(Math.PI * Math.min(1, u * .92 + .08)); g.lineWidth = w * (.5 + u); g.beginPath(); g.moveTo(X(u), Y(u)); g.lineTo(X(u + 1 / 12), Y(u + 1 / 12)); g.stroke(); } g.restore(); }
}
export function phone(g, e, lit = 0) {   // lying on the desk; lit 0-1 while it rings
  soft(g, [[840, 1880], [1040, 1880], [1052, 1710], [1000, 1890]], 'rgba(40,14,44,.55)', 10); if (lit) { airbrush(g, 940, 1770, 260, 190, '#7fc4ff', .42 * lit); airbrush(e, 940, 1770, 220, 160, '#1c4a80', .5 * lit); }
  const B = path([[828, 1852], [857, 1692], [862, 1684], [871, 1681], [1024, 1691], [1032, 1695], [1034, 1705], [1010, 1866], [1006, 1874], [996, 1876], [838, 1864], [830, 1860]], true, .5); fill(g, B, ['#4a4468', '#2a2440'], 1681, 1876); edge(g, B, '#211830', 2.6);
  const P = path([[882, 1698], [1014, 1706], [1018, 1712], [998, 1850], [992, 1856], [852, 1845], [847, 1838], [875, 1703]], true, .5); fill(g, P, lit ? ['#8fd0ff', '#4b8fe8', '#3565c4'] : ['#3a4270', '#262a50'], 1697, 1856); inside(g, P, () => soft(g, [[880, 1690], [940, 1690], [880, 1860], [840, 1860]], `rgba(255,255,255,${.12 + .14 * lit})`, 8));
  if (!lit) return; soft(g, oval(944, 1744, 34, 25), 'rgba(255,255,255,.5)', 5); g.fillStyle = '#fff4e2'; g.fill(oval(944, 1744, 30, 22)); g.fillStyle = '#dfa32e'; inside(g, oval(944, 1744, 30, 22), () => { g.fill(oval(943, 1766, 23, 12)); g.fillStyle = '#4a2a20'; g.fill(oval(943, 1741, 14, 13)); g.fillStyle = '#d99a6c'; g.fill(oval(943, 1744, 8.4, 9)); });
  for (const [x, y, c] of [[895, 1812, '#ff6a62'], [967, 1818, '#4fd98a']]) { soft(g, oval(x, y, 23, 17), rgba(c, .7), 5); g.fillStyle = c; g.fill(oval(x, y, 19, 13.5)); }
}
