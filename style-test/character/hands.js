// Her hands: reach() hovers over something with the fingers forward; holdCup() lifts a cup to her mouth.
import {path, line, ribbon, rgba} from '../cel-anime-80s/engine/cel.js';
import {C, oval, inside, soft} from './head.js';
import {cloth, SKIN} from './clothes.js';
import {cup} from './desk.js';
const finger = (g, [a, b, c], w, nail) => {
  cloth(g, ribbon([...Array(16)].map((_, i) => { const u = i / 15, k = 1 - u; return [0, 1].map(m => k * k * a[m] + 2 * k * u * b[m] + u * u * c[m]); }), u => w * (1 - .2 * u) * Math.sqrt(Math.max(.02, 1 - Math.max(0, (u - .86) / .14) ** 2))), SKIN, {blur: 6, shade: [[[a[0] + w * .2, a[1]], [b[0] + w * .2, b[1]], [c[0] + w * .2, c[1]], [c[0] + w, c[1]], [b[0] + w, b[1]], [a[0] + w, a[1]]]]});
  if (!nail) return; const r = Math.atan2(c[1] - b[1], c[0] - b[0]) + Math.PI / 2, x = c[0] - Math.sin(r) * -w * -.36, y = c[1] + Math.cos(r) * w * .36, N = oval(x, y, w * .24, w * .33, r); g.fillStyle = '#f3b9a4'; g.fill(N); inside(g, N, () => soft(g, oval(x - w * .06, y - w * .1, w * .1, w * .16, r), 'rgba(255,255,255,.8)', 2)); g.strokeStyle = rgba(C.shade, .8); g.lineWidth = 1.6; g.stroke(N);
};
export function reach(g) {   // right hand from above, pointing up; the wrist is at y 330
  finger(g, [[70, 90], [90, 0], [92, -66]], 40, 1); finger(g, [[28, 60], [40, -50], [36, -140]], 47, 1); finger(g, [[-20, 56], [-22, -60], [-26, -166]], 49, 1); finger(g, [[-66, 76], [-80, -30], [-84, -124]], 47, 1); finger(g, [[-60, 240], [-140, 160], [-158, 60]], 52, 1);
  const P = path([[-66, 1100, 1], [-64, 480], [-60, 340], [-84, 250], [-94, 150], [-90, 76], [-66, 52], [-22, 36], [28, 40], [72, 62], [92, 96], [94, 170], [78, 260], [62, 340], [74, 480], [92, 1100, 1]]); g.fillStyle = SKIN.f; g.fill(P);
  inside(g, P, () => { soft(g, [[40, 60], [120, 60], [110, 1100], [40, 1100], [36, 340], [66, 220]], rgba(C.shade, .6), 18); soft(g, [[-70, 90], [0, 60], [20, 200], [-50, 250]], rgba(C.light, .6), 22); for (const [x, y] of [[-66, 84], [-20, 66], [28, 70], [68, 98]]) soft(g, oval(x, y, 17, 9), rgba('#e58a68', .55), 6); for (const [a, b] of [[-44, 96], [2, 84], [44, 92]]) soft(g, path(ribbon([[a, b], [a * .9, b + 60], [a * .8, b + 110]], u => 5 * Math.sin(Math.PI * u) + .2)), rgba(C.shade, .5), 3); });
  line(g, path([[-66, 1100], [-64, 480], [-60, 340], [-82, 256]], false), C.line, 2.6); line(g, path([[-93, 190], [-94, 150], [-91, 84]], false), C.line, 2.6); line(g, path([[90, 90], [94, 170], [78, 260], [62, 340], [74, 480], [92, 1100]], false), C.line, 2.6);
}
export function holdCup(g, o) {   // in the cup's own units (rim centre 668, 1512); her left hand, with the watch
  cloth(g, [[792, 1560], [846, 1556], [880, 1610], [936, 1730], [1080, 1950], [1290, 2230, 1], [1190, 2380, 1], [960, 2020], [830, 1800], [776, 1700]], SKIN, {blur: 9, rim: 6, shade: [[[770, 1600], [806, 1620], [856, 1780], [1000, 2010], [1230, 2310], [1180, 2400], [930, 2030], [770, 1760]]]});
  g.save(); g.translate(872, 1770); g.rotate(-.2); g.scale(1.06, 1); g.translate(-872, -1768); const S = path([[808, 1772, 1], [860, 1762], [919, 1730, 1], [930, 1762, 1], [874, 1796], [819, 1806, 1]]); g.fillStyle = '#9a5a36'; g.fill(S); g.strokeStyle = '#3d1c12'; g.lineWidth = 2; g.stroke(S); for (const [r, c] of [[25, '#4a2a12'], [22, '#f0b850'], [17, '#fffaf0']]) { g.fillStyle = c; g.fill(oval(872, 1770, r, r)); } line(g, [[872, 1770], [868, 1757]], '#2a1a1c', 2); line(g, [[872, 1770], [881, 1774]], '#2a1a1c', 2.4); g.restore();
  cup(g, {...o, held: true});
  cloth(g, [[776, 1546], [812, 1534], [848, 1560], [862, 1612], [846, 1672], [800, 1700], [764, 1672], [768, 1600]], SKIN, {blur: 9, shade: [[[764, 1650], [830, 1640], [860, 1700], [770, 1710]]]});
  for (const [y, x, w] of [[1690, 668, 30], [1656, 640, 33], [1620, 628, 35], [1582, 634, 35]]) finger(g, [[812, y - 14], [730, y - 10], [x, y + 2]], w, 1);
  soft(g, [[782, 1560], [830, 1560], [842, 1640], [800, 1680], [778, 1640]], rgba(C.skin, 1), 8);
}
