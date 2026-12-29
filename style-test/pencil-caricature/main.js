// 10 seconds: she types, the phone rings, she sighs, picks it up and pulls on a smile she doesn't feel. No words.
import {W, H, rng, makePencil, curve, fill, line, atop, soft, hatch, strands, curl} from './pencil.js';
export const DUR = 10, DRAW = 12;                       // drawings a second
const clamp = x => Math.max(0, Math.min(1, x)), mix = (a, b, k) => a + (b - a) * k, ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const key = (t, ks) => { if (t <= ks[0][0]) return ks[0][1]; for (let i = 1; i < ks.length; i++) if (t < ks[i][0]) { const [a, u] = ks[i - 1], [b, v] = ks[i], k = ease((t - a) / (b - a)); return Array.isArray(u) ? u.map((q, j) => mix(q, v[j], k)) : mix(u, v, k); } return ks.at(-1)[1]; };
const C = {skin: '#f3bf90', deep: '#ee9270', red: '#e0523a', ink: '#1b4562', ink2: '#12344d', inkL: '#33698a', rust: '#8d4e30', blue: '#6db8e2', blueL: '#9bd3f0', blueD: '#2a7fb5', navy: '#1d5a80', wood: '#eab871', woodD: '#c98645', cream: '#fdf0d6', line: '#a8553a'};
const SKINS = ['#ffd9ae', '#eda679', '#f7c899', '#e8956e'];

// ---- the performance ----
export const T = {ring1: [2.3, 3.45], ring2: [3.95, 4.95], grab: 4.45, ear: 5.35, smile: [6.15, 6.75]};
export function perf(t) {
  const typing = t < 2.45 ? 1 : 0, ring = [T.ring1, T.ring2].some(([a, b]) => t >= a && t < b) ? 1 : 0, hit = i => typing * Math.max(0, Math.sin(t * 19 + i * 2.1)) ** 2;
  return {
    typing, ring, hit,
    lid: key(t, [[0, .42], [.95, .46], [1.08, 1], [1.25, .44], [2.3, .5], [2.45, .0], [2.95, .05], [3.2, .4], [3.55, .5], [3.7, 1], [4.05, 1], [4.25, .45], [5.35, .42], [5.55, 1], [6.05, 1], [6.3, .12], [6.9, .3], [7.95, .32], [8.05, 1], [8.2, .32], [9.1, .4], [10, .5]]),
    gaze: key(t, [[0, [.55, .6]], [.5, [.75, .55]], [.9, [.5, .62]], [1.6, [.75, .58]], [2.4, [.6, .6]], [2.55, [-.75, .5]], [4.4, [-.7, .75]], [5, [-.5, .3]], [5.5, [.3, .1]], [6.2, [.35, .0]], [7.2, [.35, 0]], [7.35, [.72, -.45]], [8.4, [.72, -.4]], [8.7, [.45, .5]], [10, [.5, .62]]]),
    turn: key(t, [[0, .45], [2.4, .45], [2.65, -.75], [4.4, -.7], [5.3, -.1], [6.2, .1], [10, .2]]),
    nod: key(t, [[0, .45], [2.3, .55], [2.5, -.35], [2.9, -.1], [3.6, .2], [3.75, -.25], [4.15, .75], [4.6, .7], [5.4, .1], [5.8, -.35], [6.4, 0], [6.9, .0], [7.05, .4], [7.2, 0], [7.35, .32], [7.55, 0], [8.8, .1], [10, .5]]),
    tilt: key(t, [[0, 3], [2.35, 4], [2.6, -5], [3.6, -6], [4.2, -3], [5.35, -7], [6.2, -7], [6.8, -4], [8.6, -5], [10, -8]]),
    worry: key(t, [[0, .35], [2.35, .4], [2.5, .55], [3.4, .8], [4.2, 1], [5.5, .75], [6.2, .8], [6.7, 1], [10, 1]]),
    brow: key(t, [[0, 0], [2.35, 0], [2.5, 1], [2.9, .7], [3.3, .15], [4.2, 0], [5.8, .0], [6.4, .75], [8.6, .6], [10, .25]]),
    smile: key(t, [[0, 0], [6.1, 0], [6.35, .35], [6.75, 1], [8.5, 1], [8.8, .7], [9.1, .95], [10, .85]]),
    sad: key(t, [[0, .25], [2.4, .3], [3, .5], [4.1, 1], [5.3, .8], [6, .35], [6.2, 0], [10, 0]]),
    open: key(t, [[0, 0], [2.35, 0], [2.48, .55], [2.75, .4], [2.95, 0], [3.6, 0], [3.78, .5], [4.1, .35], [4.25, 0], [5.55, 0], [5.8, .42], [6.02, 0], [10, 0]]),
    sink: key(t, [[0, .3], [2.3, .5], [2.5, -.2], [3.5, .1], [3.75, -.45], [4.25, 1], [5.4, .5], [5.8, -.5], [6.2, .1], [8.5, .15], [10, .6]]),
    hold: t >= T.grab ? 1 : 0,
    hand: key(t, [[0, [505, 1452]], [2.95, [505, 1452]], [3.35, [440, 1475]], [4.05, [420, 1480]], [T.grab, [222, 1548]], [4.62, [222, 1535]], [4.95, [345, 1190]], [T.ear, [285, 838]], [10, [285, 838]]]),
    elbow: key(t, [[0, [205, 1450]], [3.4, [190, 1455]], [T.grab, [120, 1395]], [4.95, [120, 1400]], [T.ear, [140, 1300]], [10, [140, 1310]]]),
    palm: key(t, [[0, 0], [4, 0], [T.grab, 0], [T.ear, 1], [10, 1]]),
    tear: key(t, [[0, 0], [6.9, 0], [7.2, 1], [10, 1]]),
    drop: key(t, [[0, 0], [7.2, 0], [9.2, 1], [10, 1]]),
  };
}

const finger = (g, a, b, c, w, shade = 1) => { line(g, [a, b, c], C.line, w + 3, .55 * shade); line(g, [a, b, c], C.skin, w); };
function limb(g, a, b, wa, wb, c) { const d = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = -(b[1] - a[1]) / d, ny = (b[0] - a[0]) / d; g.fillStyle = c; g.beginPath(); g.moveTo(a[0] + nx * wa, a[1] + ny * wa); g.lineTo(b[0] + nx * wb, b[1] + ny * wb); g.lineTo(b[0] - nx * wb, b[1] - ny * wb); g.lineTo(a[0] - nx * wa, a[1] - ny * wa); g.closePath(); g.fill(); for (const [p, w] of [[a, wa], [b, wb]]) { g.beginPath(); g.arc(p[0], p[1], w, 0, 7); g.fill(); } }
const at = (x, y, deg = 0, s = 1) => new DOMMatrix().translate(x, y).rotate(deg).scale(s);
const box = p => { const x = p.map(q => q[0]), y = p.map(q => q[1]); return [Math.min(...x), Math.min(...y), Math.max(...x), Math.max(...y)]; };
const quad = (g, p, c) => { g.fillStyle = c; g.beginPath(); p.forEach(q => g.lineTo(...q)); g.closePath(); g.fill(); };

export function setup(cv) {
  const R = 1.5, big = Object.assign(document.createElement('canvas'), {width: W * R, height: H * R}), o = big.getContext('2d'), P = makePencil(R); cv.width = W; cv.height = H; const out = cv.getContext('2d'); let last = -1;
  function scene(t) {
    const p = perf(t), n = Math.floor(t * DRAW + 1e-6), seed = n % 3, I = new DOMMatrix(), put = (M, f, k = {}) => P(o, M, f, {seed, ...k});
    o.globalCompositeOperation = 'source-over'; o.fillStyle = '#fffefb'; o.fillRect(0, 0, big.width, big.height);
    const sy = p.sink * 16 + Math.sin(t * 1.7) * 2, body = at(0, sy);
    const hx = 520 + p.turn * 14, hy = 720 + sy * 1.3 + p.nod * 14, HM = at(hx, hy).translate(-10, 250).rotate(p.tilt).translate(10, -250).scale(1.1);

    // chair
    put(I, g => { fill(g, [[165, 1130], [200, 1030], [330, 1000], [700, 1000], [850, 1030], [890, 1140], [880, 1420], [170, 1420]], '#f3a24e'); atop(g, () => { soft(g, 200, 1300, 160, 260, '#c9622d', .8); soft(g, 860, 1300, 120, 260, '#c9622d', .6); hatch(g, [160, 990, 900, 1430], {n: 500, cols: ['#ffc27c', '#d9772f', '#b8541f'], a: .3, w: 2.5, len: 90}); }); }, {grain: 1});
    // back hair
    put(HM, g => {
      const s = -p.turn * 8; fill(g, [[-60, -300], [90, -290], [222, -190], [262, -60], [238, 50], [276, 150], [250, 235], [292, 320], [240, 410], [120, 430], [-120, 450], [-262, 425], [-250, 350], [-304, 270], [-250, 180], [-284, 90], [-236, 0], [-262, -90], [-205, -210]].map(([x, y]) => [x + s * y / 300, y]), C.ink);
      atop(g, () => { soft(g, -200, 330, 110, 170, C.ink2, .9); soft(g, 220, 0, 70, 200, C.inkL, .5); strands(g, [[[-90, -290], [-255, -90], [-232, 0], [-278, 90], [-246, 180], [-298, 270], [-246, 350], [-255, 430]], [[-60, -270], [-170, -60], [-170, 20], [-200, 100], [-160, 190], [-205, 280], [-150, 360], [-140, 440]]], {n: 170, cols: [C.inkL, C.ink2, C.rust, '#0d2a40'], seed: 5}); strands(g, [[[90, -275], [200, -160], [215, 0], [205, 130], [240, 260], [200, 400]], [[120, -250], [230, -120], [240, 20], [225, 140], [262, 260], [225, 400]]], {n: 130, cols: [C.inkL, C.ink2, C.rust], seed: 6}); });
    }, {ang: 1.5}); put(HM, g => {
      const r = rng(31); for (let i = 0; i < 40; i++) { const L = i % 2, y = -120 + r() * 520, x = L ? -232 - (y > 180 ? 34 : 0) : 228 + (y > 180 ? 22 : 0); curl(g, x + (L ? 14 : -14), y, (L ? Math.PI - .2 : .2) + (r() - .3) * 1.3, 45 + r() * 55, r() < .5 ? C.rust : C.ink, 100 + i); }
    }, {grain: .15});
    // neck
    put(body, g => { const q = (hx - 520) * .6 + p.tilt * -1.2; fill(g, [[430 + q, 880], [600 + q, 880], [608, 1040], [680, 1120], [520, 1250], [370, 1110], [428, 1030]], C.skin); atop(g, () => { soft(g, 505 + q, 965, 165, 95, C.deep, 1); soft(g, 430, 1050, 60, 120, C.red, .35); soft(g, 520, 1180, 110, 80, C.deep, .55); hatch(g, [360, 880, 690, 1250], {n: 420, cols: SKINS, a: .3, len: 60, seed: 8}); line(g, [[470, 1105], [505, 1122], [520, 1125]], C.red, 3, .5); line(g, [[565, 1122], [600, 1108], [625, 1092]], C.red, 3, .5); }); });
    // tee
    put(body, g => { fill(g, [[435, 1150], [530, 1185], [628, 1145], [650, 1420], [410, 1420]], C.cream); atop(g, () => { for (let i = 0; i < 9; i++) line(g, [[400, 1178 + i * 30], [530, 1206 + i * 31], [660, 1172 + i * 30]], C.blue, 5, .9); hatch(g, [400, 1140, 660, 1430], {n: 120, cols: ['#f3d9ab', '#fff'], a: .4}); }); });
    // shirt
    put(body, g => {
      fill(g, [[430, 1035], [385, 1045], [262, 1100], [196, 1180], [168, 1330], [170, 1530], [540, 1540], [515, 1330], [478, 1190]], C.blue); fill(g, [[612, 1035], [660, 1045], [790, 1096], [860, 1180], [890, 1330], [885, 1530], [545, 1540], [560, 1330], [588, 1190]], C.blueL);
      atop(g, () => { soft(g, 250, 1330, 130, 260, C.blueD, .75); soft(g, 480, 1420, 70, 230, C.blueD, .7); soft(g, 850, 1400, 90, 230, C.blue, .9); soft(g, 590, 1420, 60, 200, C.blueD, .5); soft(g, 330, 1140, 110, 60, '#b5e0f5', .8, -.4); hatch(g, [160, 1030, 900, 1540], {n: 1500, cols: ['#c4e8fa', C.blueD, '#4aa3d6', '#8accee'], a: .3, w: 2.6, len: 95, ang: 1.3, seed: 11}); line(g, [[262, 1200], [285, 1300], [290, 1440]], C.navy, 5, .6); line(g, [[795, 1200], [778, 1300], [780, 1440]], C.navy, 5, .45); });
      line(g, [[478, 1200], [512, 1330], [532, 1530]], C.navy, 9, .85);
    }, {ang: 1.3});
    // collar
    put(body, g => {
      fill(g, curve([[424, 1018], [398, 1040], [372, 1092], [398, 1160], [446, 1236], [470, 1200], [508, 1186], [466, 1120], [434, 1066]]), C.navy); fill(g, curve([[616, 1016], [644, 1036], [682, 1088], [668, 1160], [626, 1232], [598, 1200], [560, 1184], [596, 1118], [612, 1064]]), C.blueD);
      atop(g, () => { soft(g, 420, 1070, 60, 70, '#143f5e', .9); soft(g, 440, 1190, 50, 50, '#3f97c4', .8); soft(g, 650, 1120, 50, 80, '#7cc3e8', .8); hatch(g, [360, 1010, 700, 1240], {n: 420, cols: ['#4d9fc9', '#12405e', '#8fd0ef'], a: .4, len: 60, ang: 1.1, seed: 12}); });
    }, {ang: 1.1});
    // desk
    put(I, g => {
      quad(g, [[44, 1462], [1036, 1462], [1052, 1690], [28, 1690]], C.wood); const r = rng(9);
      atop(g, () => { soft(g, 520, 1470, 460, 50, C.woodD, .8); soft(g, 160, 1660, 260, 90, C.woodD, .7); hatch(g, [30, 1455, 1050, 1700], {n: 1100, cols: ['#ffdc9f', '#c47f3e', '#d99a55', '#a9632c'], a: .32, w: 2.8, len: 150, ang: .02, seed: 14}); });
      const cs = ['#ffdc9f', '#e0a55e', C.wood, C.wood, C.woodD]; g.lineWidth = 3;
      for (let i = 0; i < 520; i++) { const d = r() ** 1.7 * 74, l = 50 + r() * 190, x = 40 + d * .9 + r() * (960 - d * 1.8 - l + 40); g.globalAlpha = .8; g.lineWidth = 2.5 + r() * 3; g.strokeStyle = cs[r() * 5 | 0]; g.beginPath(); g.moveTo(x, 1684 + d); g.lineTo(x + l, 1684 + d + (r() - .5) * 7); g.stroke(); }
      for (const [x, s] of [[62, -1], [1018, 1]]) for (let i = 0; i < 190; i++) { const y = 1465 + r() * 226; g.strokeStyle = cs[r() * 5 | 0]; g.lineWidth = 2.5 + r() * 2; g.beginPath(); g.moveTo(x - s * r() * 60, y); g.lineTo(x + s * r() * 44, y + 1); g.stroke(); }
    }, {ang: .02, grain: 1});
    // her other arm, going behind the laptop screen
    const lh = [650, 1470 - p.hit(1) * 7];
    put(body, g => { limb(g, [812, 1190], [872, 1420], 66, 54, C.blueL); limb(g, [872, 1420], [765, 1455], 54, 44, C.blueL); atop(g, () => { soft(g, 860, 1440, 80, 50, C.blueD, .7); hatch(g, [700, 1130, 960, 1510], {n: 420, cols: ['#c4e8fa', C.blueD, '#4aa3d6'], a: .32, len: 80, ang: 1.45, seed: 15, w: 2.6}); }); }, {ang: 1.45});

    // laptop base, then her typing hands
    const base = [[452, 1478], [768, 1466], [842, 1552], [470, 1572]], glow = .9 + .1 * Math.sin(t * 5);
    put(I, g => { soft(g, 640, 1566, 260, 40, '#8a4a22', .75); quad(g, [...base.slice(0, 2), [842, 1552], [842, 1568], [470, 1588], [452, 1490]], '#7d93a3'); quad(g, base, '#cfdce2'); atop(g, () => { quad(g, [[492, 1488], [752, 1477], [800, 1525], [506, 1538]], '#33566d'); for (let i = 1; i < 4; i++) line(g, [[490, 1488 + i * 12.5], [760 + i * 10, 1477 + i * 12]], '#cfdce2', 2.5, .8); for (let i = 1; i < 12; i++) line(g, [[492 + i * 22, 1486], [506 + i * 25, 1536]], '#cfdce2', 2.5, .8); hatch(g, [440, 1460, 850, 1590], {n: 160, cols: ['#fff', '#6c8798'], a: .3, ang: .05}); }); }, {ang: .05});
    const typeHand = (g, x, y, flip, k) => { const s = flip ? -1 : 1; limb(g, [x - 44 * s, y - 8], [x, y], 27, 31, C.skin); for (let i = 0; i < 4; i++) { const d = p.hit(k + i) * 9, q = i - 1.5; finger(g, [x + 10 * s, y + q * 13], [x + 42 * s, y - 13 + q * 14 - d], [x + 62 * s, y + 14 + q * 13 + d * .7], 15); } atop(g, () => { soft(g, x - 25 * s, y + 20, 55, 28, C.deep, .9); soft(g, x + 55 * s, y + 12, 28, 40, C.red, .4); hatch(g, [x - 90, y - 50, x + 90, y + 60], {n: 90, cols: SKINS, a: .35, len: 30, ang: .3}); }); };
    put(body, g => { limb(g, [765, 1455], [690, lh[1]], 30, 26, C.skin); typeHand(g, lh[0] + 25, lh[1] + 6, true, 3); }, {ang: .3});

    // phone lying on the desk
    const bz = p.ring * (n % 2 ? 3.5 : -3.5);
    if (!p.hold) put(at(222 + bz, 1580 + bz * .3, p.ring * (n % 2 ? 1.2 : -1.2)), g => {
      soft(g, 5, 34, 150, 36, '#8a4a22', .8); quad(g, [[-84, -46], [66, -50], [104, 42], [-92, 50]], '#16384f'); quad(g, [[-92, 48], [104, 40], [104, 52], [-92, 61]], '#0e2536');
      quad(g, [[-74, -38], [60, -42], [91, 33], [-80, 41]], p.ring ? '#7fdccb' : '#28506a'); if (p.ring) { fill(g, [[-20, -26], [6, -28], [10, -8], [-22, -7]], '#fff8e8'); for (const [x, c] of [[-44, '#e8503a'], [42, '#3fae5a']]) { g.fillStyle = c; g.beginPath(); g.ellipse(x, 16, 19, 11, 0, 0, 7); g.fill(); } }
    }, {ang: .1, grain: .5});
    if (p.ring && !p.hold) put(I, g => { const k = n % 3; for (let i = 0; i < 3; i++) for (const s of [-1, 1]) { const x = 222 + s * (118 + i * 24 + k * 4), h = 26 + i * 13; line(g, [[x - s * 8, 1562 - h], [x + s * 7, 1562], [x - s * 8, 1562 + h]].map(([a, b]) => [a + (s > 0 ? 8 : -12), b]), C.red, 7 - i, 1 - i * .22); } }, {grain: 1});

    // head
    const u = p.turn * 20, v = p.nod * 11, cheek = p.smile * 4;
    const ear = (g, x) => { fill(g, [[x + 34, -10], [x - 6, -34], [x - 36, -6], [x - 34, 50], [x - 6, 88], [x + 30, 78]], '#f6b596'); atop(g, () => { soft(g, x, 10, 40, 40, C.red, .85); soft(g, x - 4, 50, 24, 30, '#ffd3b4', .9); hatch(g, [x - 40, -40, x + 40, 90], {n: 90, cols: [...SKINS, C.red], a: .3, len: 34}); line(g, [[x + 14, 6], [x - 14, 2], [x - 22, 30], [x - 6, 58]], C.red, 4, .7); }); };
    put(HM, g => ear(g, -190 - u * .5));
    put(HM, g => {
      const j = p.open * 16; fill(g, [[-10, -262], [110, -240], [178, -150], [190 + u * .2, -40], [186 + cheek * .5, 60], [168 + cheek, 130], [118, 216], [50, 262 + j], [-30, 260 + j], [-112, 214], [-166, 130], [-186, 30], [-188, -90], [-140, -205]], C.skin);
      atop(g, () => {
        soft(g, -150, 150, 110, 150, C.deep, .6); soft(g, 30, 270, 150, 60, C.deep, .75); soft(g, 20, -215, 210, 70, C.deep, .5); hatch(g, [-200, -270, 200, 290], {n: 900, cols: SKINS, a: .26, len: 75, w: 2.4, ang: 1.5, seed: 21});
        soft(g, -96 + u, 92 - cheek + v, 92, 70, C.red, .62, -.15); soft(g, 160 + u * .6, 88 - cheek + v, 50, 62, C.red, .55); hatch(g, [-165 + u, 50 - cheek + v, -30 + u, 130 - cheek + v], {n: 70, cols: ['#e8684e', '#f49a7c'], a: .35, len: 48, ang: 1.9, seed: 22});
        if (t < 5.6) { soft(g, 170, 40, 90, 200, '#bfe6f2', .4 * glow * (1 - ease((t - 4.4) / 1.2))); }
      });
    }, {ang: 1.5});
    // eyes, brows, nose, mouth
    const eyes = [[-38 + u * 1.15, -14 + v, 57, 60, 1], [117 + u * .8, -20 + v, 43, 52, -1]];
    put(HM, g => {
      for (const [x, y, rx, ry, s] of eyes) {
        soft(g, x, y + ry * .95, rx * 1.05, 26, '#9a5b78', .75);                                 // tired skin under the eye
        g.fillStyle = '#c98a4b'; g.beginPath(); g.ellipse(x - 1, y - 2, rx + 3, ry + 3, 0, 0, 7); g.fill(); g.fillStyle = '#ffffff'; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill();
      }
    }, {grain: .12, ang: 1.5});
    put(HM, g => {
      for (const [x, y, rx, ry, s] of eyes) {
        g.save(); g.beginPath(); g.ellipse(x, y, rx + 4, ry + 4, 0, 0, 7); g.clip(); g.fillStyle = '#17181c'; g.beginPath(); g.ellipse(x + p.gaze[0] * rx * .5, y + p.gaze[1] * ry * .48, 14.5 * (s < 0 ? .88 : 1), 16 * (s < 0 ? .92 : 1), 0, 0, 7); g.fill();
        const low = (p.smile * .1 + (p.lid > .9 ? .12 : .04)) * ry * 2, yl = y - ry - 6 + p.lid * (ry * 2 - low + 4), sl = s * p.worry * 9 * (1 - (p.lid > .9 ? 1 : 0));   // lids; the inner end sits higher when she worries
        const L = [[x - rx - 8, yl - sl * -1 + 4], [x, yl + (p.lid > .85 ? 9 : -4)], [x + rx + 8, yl - sl + 4]];
        const lid = curve(L, false); lid.lineTo(x + rx + 12, y - ry - 20); lid.lineTo(x - rx - 12, y - ry - 20); fill(g, lid, '#efb088'); line(g, L, '#6d3526', 7);
        const Q = [[x - rx - 6, y + ry - low * .45], [x, y + ry - low], [x + rx + 6, y + ry - low * .45]], lo = curve(Q, false); lo.lineTo(x + rx + 12, y + ry + 16); lo.lineTo(x - rx - 12, y + ry + 16); fill(g, lo, '#f0b090'); line(g, Q, '#b5604a', 4, .8); g.restore();
        const ex = x - s * (rx + 1), ey = Math.min(y + ry * .5, Math.max(y - ry * .45, yl + 4)); for (let i = 0; i < 3; i++) line(g, [[ex + s * i * 7, ey - i * 7], [ex - s * (12 - i * 2), ey - 7 - i * 8], [ex - s * (18 - i * 4), ey - 17 - i * 8]], '#2c2023', 4.5);
        line(g, [[x - rx * .7, y + ry + 13], [x, y + ry + 21], [x + rx * .72, y + ry + 12]], '#b0626a', 3.5, .65);
        // brow: short hatched strokes
        const r = rng(40 + s), bw = rx * 1.05, by = y - ry - 34 - p.brow * 24, up = p.worry * 27; for (let i = 0; i < 44; i++) { const q = i / 43 * 2 - 1, inn = (s > 0 ? q : -q), yy = by - inn * up + (q * q) * 7 * (1 - p.worry * .4); line(g, [[x + q * bw - 6, yy + 6 + r() * 5], [x + q * bw + 6 + r() * 6, yy - 6 - r() * 6]], r() < .35 ? '#9a5a38' : '#4a2a20', 3, .8); }
      }
    }, {grain: .45});
    put(HM, g => {   // nose and mouth
      const nx = 58 + u * 1.7, ny = 52 + v * 1.4 - p.smile * 3; fill(g, [[nx + 2, ny - 52], [nx + 22, ny - 22], [nx + 33, ny + 14], [nx + 12, ny + 33], [nx - 22, ny + 29], [nx - 32, ny + 8], [nx - 14, ny - 24]], '#ee7355'); atop(g, () => { soft(g, nx + 6, ny + 16, 40, 34, '#d63d26', .9); soft(g, nx - 4, ny - 36, 28, 26, '#f7b08a', .9); hatch(g, [nx - 40, ny - 60, nx + 40, ny + 40], {n: 70, cols: ['#f79a78', '#cf3b25'], a: .4, len: 36}); });
    }, {ang: 1.4});
    put(HM, g => {
      const mx = 48 + u * 1.4, my = 142 + v * 1.2, S = p.smile, D = p.sad * (1 - S);
      if (p.open > .04) { const h = p.open * 40, ow = 17 + p.open * 8; fill(g, [[mx - ow, my], [mx, my - h * .45], [mx + ow, my], [mx, my + h * .75]], '#8b2a22'); line(g, [[mx - ow, my], [mx, my - h * .45], [mx + ow, my], [mx, my + h * .75], [mx - ow, my]], '#d9523d', 8); }
      else {   // the approved "Gentle" smile (POLITE[2] in character/head.js), mirrored: small, one clean curve, near corner a little higher, no creases
        const near = 33 + S * 17, far = 28 + S * 7, ln = S * 12 - D * 13, lf = S * 6.5 - D * 9, dip = S * 4 - D * 5;
        const m = [[mx - near, my - ln], [mx - near * .55, my - ln * .25 + dip * .6], [mx, my + dip], [mx + far * .55, my - lf * .25 + dip * .6], [mx + far, my - lf]];
        soft(g, mx - 2, my + dip + 9, 27 + S * 5, 11, '#d9604c', .75); line(g, m, '#b93324', 7);
        line(g, [[mx - 12, my + 36], [mx, my + 39], [mx + 13, my + 36]], '#d5694f', 3.5, .4);
      }
    }, {grain: .5});
    // front hair: parted, tucked behind the near ear, one long lock down the far side
    put(HM, g => {
      const s = -p.turn * 6, lock = [[70, -238], [150, -190], [190, -90], [186, 10], [206, 90], [176, 180], [214, 262], [172, 345], [206, 420], [196, 478], [262, 440], [250, 372], [296, 290], [250, 205], [288, 110], [246, 20], [272, -80], [232, -190], [160, -285], [90, -318]].map(([x, y]) => [x + s * y / 260, y]);
      fill(g, lock, C.ink); fill(g, [[74, -236], [30, -190], [-60, -150], [-134, -84], [-160, 6], [-176, 40], [-212, 20], [-238, -70], [-250, -120], [-222, -205], [-176, -248], [-130, -318], [-60, -322], [-6, -352], [60, -326], [104, -322], [130, -262]], C.ink);
      atop(g, () => { soft(g, -60, -318, 170, 44, C.rust, .8, -.2); soft(g, 150, -270, 80, 44, C.rust, .6, .6); soft(g, -170, -60, 60, 120, C.ink2, .9);
        strands(g, [[[80, -300], [-40, -318], [-160, -250], [-232, -120], [-226, 10]], [[78, -270], [-20, -270], [-120, -210], [-190, -100], [-195, 25]], [[74, -238], [20, -195], [-70, -145], [-140, -75], [-172, 30]]], {n: 230, cols: [C.inkL, C.ink2, '#0d2a40', C.rust, '#4f86a3'], seed: 24});
        strands(g, [[[80, -245], [165, -170], [192, -60], [188, 10], [208, 90], [180, 180], [216, 262], [176, 345], [206, 460]], [[90, -310], [225, -190], [264, -80], [242, 20], [282, 110], [246, 205], [290, 290], [246, 372], [240, 450]]], {n: 190, cols: [C.inkL, C.ink2, '#0d2a40', C.rust, '#4f86a3'], seed: 25}); });
      g.globalAlpha = 1;
    }, {ang: 1.2}); put(HM, g => {
      const r = rng(77); for (let i = 0; i < 46; i++) { const a = -Math.PI * (.08 + .84 * r()), x = -25 + Math.cos(a) * 205, y = -140 + Math.sin(a) * 182; curl(g, x, y, a + (r() - .5) * 1.6, 40 + r() * 62, r() < .62 ? C.rust : C.ink, 300 + i); }
      for (let i = 0; i < 9; i++) curl(g, 240 + r() * 20, 40 + i * 42, .1 + r(), 40 + r() * 35, r() < .5 ? C.rust : C.ink, 350 + i); for (let i = 0; i < 5; i++) curl(g, 60 - i * 26, -212 + i * 14, 1.9 + r() * .5, 60 + r() * 34, C.ink, 370 + i, 2.4);
    }, {grain: .15});
    put(HM, g => { const x = -200 - u * .5; g.strokeStyle = '#d99a1f'; g.lineWidth = 7; g.beginPath(); g.ellipse(x, 104, 13, 18, 0, 0, 7); g.stroke(); }, {grain: .3});
    if (p.tear > 0) put(HM, g => { const y = -186 + p.drop * 44; g.translate(282, 0); g.globalAlpha = p.tear; fill(g, curve([[-136, y - 24], [-124, y - 2], [-136, y + 12], [-148, y - 2]]), '#58b4e4'); line(g, [[-141, y - 2], [-138, y + 4]], '#fff', 4); }, {grain: .4});

    // laptop screen, seen from behind
    put(I, g => {
      const s = [[772, 1470], [842, 1556], [968, 1310], [886, 1236]]; quad(g, [[766, 1470], [836, 1556], [962, 1306], [880, 1232]], '#a9f0ea'); quad(g, s, '#aebfca'); atop(g, () => { soft(g, 860, 1500, 90, 110, '#5d7a8d', .85); hatch(g, [760, 1230, 980, 1560], {n: 220, cols: ['#e6eff3', '#6c8798', '#8ba5b4'], a: .4, len: 80, ang: 2.05, seed: 27}); }); g.fillStyle = '#f6fbfc'; g.beginPath(); g.ellipse(868, 1396, 13, 19, .5, 0, 7); g.fill();
    }, {ang: 2.05});
    // mug
    put(at(946, 1590), g => { soft(g, 0, 58, 96, 22, '#8a4a22', .8); g.strokeStyle = '#d8452f'; g.lineWidth = 15; g.beginPath(); g.ellipse(54, 4, 28, 30, 0, 0, 7); g.stroke(); fill(g, curve([[-54, -52], [54, -52], [52, 30], [36, 58], [-36, 58], [-52, 30]]), '#e8604a'); atop(g, () => { soft(g, -34, 20, 46, 80, '#b8301f', .8); hatch(g, [-70, -60, 90, 70], {n: 120, cols: ['#ff9c84', '#b8301f'], a: .4, len: 50}); }); g.fillStyle = '#fbd9c6'; g.beginPath(); g.ellipse(0, -50, 53, 15, 0, 0, 7); g.fill(); g.fillStyle = '#6b3a22'; g.beginPath(); g.ellipse(0, -47, 44, 10, 0, 0, 7); g.fill(); });

    // near arm, over everything
    const sh = [262, 1190], el = p.elbow, ha = [p.hand[0], p.hand[1] - (p.hold ? 0 : p.hit(0) * 6)], cuff = [mix(el[0], ha[0], .42), mix(el[1], ha[1], .42)], sleeve = g => { limb(g, sh, el, 72, 58, C.blue); limb(g, el, cuff, 58, 46, C.blue); };
    put(body, g => { limb(g, cuff, ha, 34, 27, C.skin); atop(g, () => { soft(g, (cuff[0] + ha[0]) / 2 - 14, (cuff[1] + ha[1]) / 2 + 18, 90, 90, C.deep, .6); hatch(g, box([cuff, ha]).map((q, i) => q + (i < 2 ? -40 : 40)), {n: 160, cols: SKINS, a: .32, len: 50, ang: Math.atan2(ha[1] - cuff[1], ha[0] - cuff[0]), seed: 29}); }); });
    put(body, g => { sleeve(g); atop(g, () => { soft(g, el[0] - 30, el[1] + 20, 100, 90, C.blueD, .85); soft(g, cuff[0], cuff[1] + 20, 60, 50, C.blueD, .6); soft(g, sh[0] - 10, sh[1] - 30, 70, 90, '#b5e0f5', .7); hatch(g, box([sh, el, cuff]).map((q, i) => q + (i < 2 ? -80 : 80)), {n: 700, cols: ['#c4e8fa', C.blueD, '#4aa3d6', '#8accee'], a: .32, w: 2.6, len: 80, ang: 1.35, seed: 30}); const d = Math.atan2(cuff[1] - el[1], cuff[0] - el[0]), X = q => [cuff[0] - Math.sin(d) * q, cuff[1] + Math.cos(d) * q], Y = [Math.cos(d) * 14, Math.sin(d) * 14]; line(g, [X(-48), [cuff[0] + Y[0], cuff[1] + Y[1]], X(48)].map(([x, y]) => [x + Y[0], y + Y[1]]), C.navy, 9, .8); line(g, [[el[0] + 26, el[1] - 50], [el[0] + 4, el[1] - 18]], C.navy, 5, .6); }); }, {ang: 1.35});
    if (p.hold) {   // the phone in her hand; at her ear the fingers wrap over its back
      put(at(ha[0], ha[1] + sy, mix(-50, 12, p.palm)), g => {
        g.fillStyle = '#16384f'; g.beginPath(); g.roundRect(-12, -150, 84, 196, 17); g.fill(); atop(g, () => { soft(g, 20, -110, 50, 60, '#3a7090', .9); hatch(g, [-20, -160, 80, 50], {n: 90, cols: ['#4d87a6', '#0d2536'], a: .4}); }); g.fillStyle = '#7fb2c8'; g.beginPath(); g.arc(8, -128, 8, 0, 7); g.fill();
      }, {grain: .6});
      put(at(ha[0], ha[1] + sy, mix(-50, 12, p.palm)), g => { fill(g, curve([[-30, 34], [28, 40], [34, 0], [20, -60], [-12, -82], [-38, -40]]), C.skin); for (let i = 0; i < 4; i++) { const y = -76 + i * 25; finger(g, [-12, y + 6], [30, y - 8 + i * 2], [68 - Math.abs(i - 1.3) * 5, y + 5], 23); } atop(g, () => { soft(g, -26, 10, 36, 70, C.deep, .9); soft(g, 66, -36, 20, 60, C.red, .4); hatch(g, [-50, -100, 90, 50], {n: 130, cols: SKINS, a: .35, len: 34, ang: .1}); }); }, {ang: .1});
    } else put(body, g => typeHand(g, ha[0] + 14, ha[1], false, 0), {ang: .3});
  }
  return t => { const n = Math.floor(t * DRAW + 1e-6); if (n !== last) { scene(n / DRAW); last = n; } const z = 1 + .045 * ease(t / 11), x = 500, y = 860; out.imageSmoothingQuality = 'high'; out.fillStyle = '#fffefb'; out.fillRect(0, 0, W, H); out.drawImage(big, x - x * z, y - y * z - 50, W * z, H * z); };
}
