// Reusable objects and sets.
import {T, tube, M, V, add, canvasTexture, sky, halo, portrait, ss, mix} from './stage.js';
import {LEAD, person, rig} from './people.js';

const box = (x, a, b, w, h, r) => { x.beginPath(); x.roundRect(a, b, w, h, r); x.fill(); };
// blurred grey bars instead of words: messages are never readable
function bars(x, left, top, rows, width) {
  x.save(); x.filter = 'blur(5px)'; x.fillStyle = 'rgba(255,255,255,.85)';
  for (let i = 0; i < rows; i++) {
    const end = left + width * [1, .82, .6, .9][(i + rows) % 4]; let q = i * 3 + rows;
    for (let a = left; a < end - 20; q++) { const l = Math.min(end - a, 44 + (q * 37) % 60); box(x, a, top + i * 46, l, 24, 12); a += l + 16; }
  }
  x.restore();
}
function plate(w, h, r, tail = 0) {  // rounded rectangle, with an optional speech tail
  const s = new T.Shape(), a = w / 2, b = h / 2;
  s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.quadraticCurveTo(a, -b, a, -b + r); s.lineTo(a, b - r); s.quadraticCurveTo(a, b, a - r, b);
  s.lineTo(-a + r, b); s.quadraticCurveTo(-a, b, -a, b - r); s.lineTo(-a, -b + r); s.quadraticCurveTo(-a, -b, -a + r, -b);
  if (!tail) return s;
  const q = new T.Shape(); q.moveTo(tail * .12, -b + .01); q.lineTo(tail * .21, -b - .075); q.lineTo(tail * .2, -b + .02);
  return [s, q];
}

const RED = '#c23a34', TEAL = '#1b7f81', ORANGE = '#e0742a';
// ui({msgs: [[mine, rows], ...], draft: 0..1, mute: 0..2}): chat above, typing bar and blank keyboard below;
// mute 1 covers the keyboard with a Mute button, 2 = pressed, chat greyed out
export function phone() {
  const g = new T.Group(); let x;
  add(g, new T.ExtrudeGeometry(plate(.165, .335, .022), {depth: .012, bevelSize: .003, bevelThickness: .003, bevelSegments: 3}), M('#1b1c24', {roughness: .35, metalness: .5}), 0, 0, -.015);
  add(g, new T.CylinderGeometry(.012, .012, .004, 20), M('#0a0a0e'), .05, .13, -.02).rotation.x = Math.PI / 2;
  const screen = canvasTexture(600, 1240, q => { x = q; });
  add(g, new T.PlaneGeometry(.155, .32), new T.MeshBasicMaterial({map: screen, toneMapped: false}), 0, 0, .0012, false);
  g.ui = ({msgs, draft = 0, mute = 0}) => {
    x.fillStyle = '#14131f'; x.fillRect(0, 0, 600, 1240);
    let y = 690;
    for (const [mine, rows] of [...msgs].reverse()) {
      const h = 44 + rows * 46; y -= h + 26;
      x.fillStyle = mine ? RED : TEAL; box(x, mine ? 170 : 30, y, 400, h, 34); bars(x, mine ? 204 : 64, y + 34, rows, 330);
    }
    x.fillStyle = '#211f31'; x.fillRect(0, 0, 600, 150); x.fillStyle = TEAL; x.beginPath(); x.arc(92, 80, 44, 0, 7); x.fill();
    x.fillStyle = '#211f31'; x.fillRect(0, 700, 600, 540); x.fillStyle = '#35324a'; box(x, 24, 714, 450, 92, 46);
    if (draft > 0) { x.save(); x.beginPath(); x.rect(24, 700, 40 + 390 * draft, 120); x.clip(); bars(x, 56, 748, 1, 390); x.restore(); }
    x.fillStyle = draft > .05 ? RED : '#4a4760'; x.beginPath(); x.arc(534, 760, 48, 0, 7); x.fill();
    x.fillStyle = '#fff'; x.beginPath(); x.moveTo(516, 738); x.lineTo(558, 760); x.lineTo(516, 782); x.lineTo(524, 760); x.fill();
    x.fillStyle = '#4a4664'; [10, 9, 7].forEach((n, r) => { for (let i = 0; i < n; i++) box(x, 300 - n * 29 + i * 58 + 4, 836 + r * 98, 50, 82, 10); }); box(x, 150, 1130, 300, 82, 10);
    if (mute) {
      x.fillStyle = '#211f31'; x.fillRect(0, 690, 600, 550);
      x.fillStyle = mute > 1 ? '#4a4760' : ORANGE; box(x, 24, 706, 552, 130, 40);
      x.fillStyle = '#fff'; x.font = '700 84px sans-serif'; x.fillText(mute > 1 ? 'Muted' : 'Mute', 80, 800);
      if (mute > 1) { x.fillStyle = 'rgba(40,40,52,.82)'; x.fillRect(0, 0, 600, 690); }
    }
    screen.needsUpdate = true;
  };
  return g;
}

let words;
export function bubble(mine) {  // 3D message, unreadable
  words ||= new T.MeshBasicMaterial({transparent: true, depthWrite: false, map: canvasTexture(440, 180, x => bars(x, 24, 30, 3, 390))});
  const g = new T.Group();
  add(g, new T.ExtrudeGeometry(plate(.5, .25, .075, mine ? 1 : -1), {depth: .03, bevelSize: .008, bevelThickness: .008, bevelSegments: 3}),
    M(mine ? '#c03029' : '#168183', {roughness: .5, emissive: mine ? '#5a0c08' : '#063c3e', emissiveIntensity: .7}));
  add(g, new T.PlaneGeometry(.44, .18), words, 0, 0, .041, false);
  return g;
}

// Pan of milk on a gas hob. set({level: 0..1 (1 = at the rim), spill: 0..1, burnt: 0..1, flame: 0..1, glow: 0..1})
export function stove() {
  const g = new T.Group(), steel = M('#8d93a0', {roughness: .3, metalness: .6, side: T.DoubleSide}), dark = M('#17171c', {roughness: .5});
  add(g, new T.BoxGeometry(.5, .05, .4), dark, 0, -.045, 0); add(g, new T.TorusGeometry(.075, .008, 10, 40), dark, 0, -.008, 0).rotation.x = Math.PI / 2;
  const knob = add(g, new T.BoxGeometry(.05, .03, .016), M('#e8e0d4', {roughness: .4}), .19, -.005, -.06);
  const jets = [...Array(18)].map((_, i) => add(g, new T.ConeGeometry(.007, .04, 8), new T.MeshBasicMaterial({color: '#5aa0ff', transparent: true, opacity: .85}), .066 * Math.cos(i * Math.PI / 9), .01, .066 * Math.sin(i * Math.PI / 9), false));
  add(g, new T.CylinderGeometry(.1, .092, .13, 48, 1, true), steel, 0, .085, 0); add(g, new T.TorusGeometry(.1, .004, 10, 48), steel, 0, .15, 0).rotation.x = Math.PI / 2;
  add(g, new T.CylinderGeometry(.092, .092, .006, 48), steel, 0, .022, 0); add(g, new T.CapsuleGeometry(.011, .15, 8, 16), dark, -.19, .13, 0).rotation.z = Math.PI / 2;
  const cream = M('#fff3de', {roughness: .45, emissive: '#ffb45a', emissiveIntensity: 0}), foam = M('#fff6e6', {roughness: .6});
  const milk = add(g, new T.SphereGeometry(.0915, 40, 20, 0, 7, 0, Math.PI / 2), cream, 0, 0, 0, false);
  const sheet = new T.CylinderGeometry(.105, .105, 1, 90, 12, true), p = sheet.attributes.position;  // milk running down the outside
  for (let i = 0; i < p.count; i++) {
    const a = Math.atan2(p.getZ(i), p.getX(i)), v = .5 - p.getY(i), r = 1 + .05 * Math.sin(v * Math.PI);
    p.setXYZ(i, p.getX(i) * r, -v * (.085 + .035 * Math.sin(a * 5) + .025 * Math.sin(a * 8 + 1)), p.getZ(i) * r);
  }
  sheet.computeVertexNormals();
  const run = add(g, sheet, foam, 0, .153, 0); foam.side = T.DoubleSide;
  const puddle = add(g, new T.SphereGeometry(1, 32, 16), foam, 0, -.018, .02);
  const clean = new T.Color('#8d93a0'), char = new T.Color('#1c120e'), white = new T.Color('#fff6e6'), brown = new T.Color('#4a2a16');
  g.set = (t, {level = .3, spill = 0, burnt = 0, flame = 1, glow = 0}) => {
    milk.visible = burnt < .5; milk.position.y = .03 + .115 * level; milk.scale.y = .08 + .45 * ss(.6, 1, level) + .25 * spill; cream.emissiveIntensity = glow;
    run.visible = spill > .02; run.scale.y = Math.max(.01, spill);
    puddle.visible = spill > .05; puddle.scale.set(.2 * spill, .009, .17 * spill);
    steel.color.copy(clean).lerp(char, burnt * .85); foam.color.copy(white).lerp(brown, burnt);
    jets.forEach((m, i) => { m.visible = flame > .02; m.scale.setScalar(flame * (.9 + .15 * Math.sin(t * 30 + i * 2))); });
    knob.rotation.y = 1.4 * flame;
  };
  return g;
}

// Kitchen: the lead standing with her phone, window behind her. The stove is placed by each shot.
// anger(0..1) turns the red glow up; night(0..1) moves the window and room from morning through sunset to night.
export function kitchen() {
  const s = new T.Scene(); s.background = new T.Color('#0d0b18');
  const air = new T.HemisphereLight('#fff', '#8a6a50', 1), day = new T.Color('#ffe9cc'), dusk = new T.Color('#ff8a48'), dim = new T.Color('#6a70b8'), key = portrait(s); s.add(air);
  const tiles = canvasTexture(512, 512, x => { x.fillStyle = '#8f8a86'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#c4b8a6'; for (let i = 0; i < 4; i++) for (let j = 0; j < 8; j++) box(x, i * 128 + 3, j * 64 + 3, 122, 58, 5); });
  tiles.wrapS = tiles.wrapT = T.RepeatWrapping; tiles.repeat.set(7, 5);
  add(s, new T.PlaneGeometry(8, 5), new T.MeshStandardMaterial({map: tiles, roughness: .6}), 0, 2, -1.3);
  add(s, new T.BoxGeometry(8, .06, .7), M('#5a4030', {roughness: .5}), 0, 1.13, -.95); add(s, new T.BoxGeometry(8, 1.1, .66), M('#3f6a62'), 0, .55, -.96);
  const panes = [[[0, '#7ab8e8'], [.6, '#ffe2b0'], [1, '#fff0d0']], [[0, '#4a3a78'], [.45, '#e0603a'], [1, '#ffb04a']], [[0, '#070c26'], [1, '#1c2450']]].map((c, i) =>
    add(s, new T.PlaneGeometry(.95, 1.1), new T.MeshBasicMaterial({map: sky(c), transparent: true}), -.62, 1.98, -1.28 + i * .005, false));
  for (const [x, y, w, h] of [[-.62, 2.55, 1.07, .06], [-.62, 1.41, 1.07, .06], [-1.12, 1.98, .06, 1.2], [-.12, 1.98, .06, 1.2], [-.62, 1.98, .03, 1.1]]) add(s, new T.BoxGeometry(w, h, .06), M('#e8dcc8'), x, y, -1.25);
  add(s, new T.BoxGeometry(1.1, .04, .2), M('#5a4030'), .66, 1.98, -1.18);
  ['#c8553a', '#d9a441', '#4a7f6a', '#b86a4a'].forEach((c, i) => { add(s, new T.CylinderGeometry(.055, .055, .15, 24), M(c, {roughness: .4}), .28 + i * .19, 2.075, -1.18); add(s, new T.CylinderGeometry(.05, .05, .03, 24), M('#3a2a20'), .28 + i * .19, 2.165, -1.18); });

  const sun = halo(s, '#ffc060', .8, 0, -.42, 0, -1.17), moon = add(s, new T.CircleGeometry(.05, 32), new T.MeshBasicMaterial({color: '#e8ecff', transparent: true}), -.42, 0, -1.262, false);
  const y = person(LEAD); s.add(y); const ph = phone(), hold = rig(y, ph, LEAD.skin), pan = stove(); s.add(pan);
  const glow = new T.PointLight('#9fc4ff', .5, 2.2, 1.4); glow.position.set(0, 1.4, .24); s.add(glow);  // phone light on her face
  const red = new T.PointLight('#ff3a18', 0, 2.6, 1.5); red.position.set(-.7, 1.5, .8); s.add(red);
  return {s, y, ph, hold, glow, pan, moon, anger: a => { red.intensity = 2.8 * a; }, night: n => {
    const set = ss(0, .5, n), dark = ss(.45, 1, n);
    panes[1].material.opacity = set; panes[2].material.opacity = dark;
    sun.position.y = 2.5 - 1.9 * n; sun.material.opacity = .9 * ss(0, .12, n) * (1 - ss(.45, .6, n)); moon.position.y = 1.7 + .6 * dark; moon.material.opacity = ss(.5, 1, dark); moon.visible = dark > .5;
    air.intensity = 1.5 - 1.05 * n; air.color.copy(day).lerp(dusk, set).lerp(dim, dark); key.intensity = 14 - 5 * dark;
  }};
}

// The lead lying awake, seen from the ceiling: she stands, and the mattress is a wall behind her.
// Returns {s, y, dawn(0..1)}.
export function bedroom() {
  const s = new T.Scene(); s.background = new T.Color('#0a0e22');
  const air = new T.HemisphereLight('#fff', '#8088b0', 1), night = new T.Color('#5a6cc8'), morning = new T.Color('#ffd9b8'), key = portrait(s); s.add(air); key.intensity = 18;
  add(s, new T.BoxGeometry(2, 3, .2), M('#7380b8'), 0, 1, -.3);
  const puff = new T.SphereGeometry(1, 64, 48), q = puff.attributes.position, square = v => Math.sign(v) * Math.abs(v) ** .5;
  for (let i = 0; i < q.count; i++) q.setXYZ(i, square(q.getX(i)), square(q.getY(i)), q.getZ(i));  // a ball squared off into a pillow
  puff.computeVertexNormals(); add(s, puff, M('#c3cbea'), 0, 1.6, -.17).scale.set(.4, .235, .12);
  const body = x => .06 + .2 * Math.exp(-((x / .27) ** 2)), top = x => 1.07 + .02 * Math.sin(x * 9);  // the quilt follows her body
  const quilt = new T.PlaneGeometry(2, 1.2, 90, 60), p = quilt.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), d = .6 - p.getY(i); p.setXYZ(i, x, top(x) - d, body(x) + .012 * Math.sin(x * 14 + d * 9) * Math.min(1, d * 4)); }
  quilt.computeVertexNormals(); add(s, quilt, M('#3d5a8a', {roughness: .95}));
  add(s, tube([...Array(21)].map((_, i) => { const x = i / 10 - 1; return [x, top(x), body(x) - .005]; }), .035, 60), M('#dfe4f6'));
  const y = person(LEAD); s.add(y);
  const ph = phone(); ph.position.set(-.32, 1.22, -.15); ph.rotation.z = .3; ph.ui({msgs: []}); ph.children[2].material.color.set('#181820'); s.add(ph);  // face up, screen off
  return {s, y, dawn: n => { air.color.copy(night).lerp(morning, n); air.intensity = .8 + .7 * n;  }};
}

// Garden path in the morning: the lead walking towards the camera with a cup. walk(t) moves the trees past her.
export function garden() {
  const s = new T.Scene(); s.background = new T.Color('#bfe0ee'); s.fog = new T.Fog('#ffe6c0', 5, 16);
  s.add(new T.HemisphereLight('#fff4dc', '#7a8a50', 1.7)); portrait(s);
  add(s, new T.PlaneGeometry(40, 11), new T.MeshBasicMaterial({map: sky([[0, '#1f6cb0'], [.42, '#6fa8cc'], [.62, '#e2b478'], [1, '#e8c890']]), fog: false}), 0, 3.2, -15, false);
  const sun = new T.PointLight('#ffe2c0', 2.4, 4, 1.2); sun.position.set(-.3, 1.7, 1.3); s.add(sun);  // keeps her face bright against the sky
  halo(s, '#ffd890', 5, .3, -1.6, 3.4, -12);
  add(s, new T.PlaneGeometry(40, 40), M('#7f9a4e')).rotation.x = -Math.PI / 2; add(s, new T.PlaneGeometry(1.3, 40), M('#d8b98a'), 0, .01, 0).rotation.x = -Math.PI / 2;
  const trees = [...Array(12)].map((_, i) => {
    const g = new T.Group(), k = i % 2 ? 1 : -1; g.position.x = k * (1.5 + .5 * (i % 3)); g.z0 = i; s.add(g);
    add(g, new T.CylinderGeometry(.07, .1, 1.4, 12), M('#6a4a34'), 0, .7, 0);
    [[0, 1.8, 0, .62], [.32, 1.5, .1, .42], [-.3, 1.55, -.1, .45]].forEach(([x, h, z, r]) => add(g, new T.SphereGeometry(r, 20, 16), M(['#5f8f4a', '#79a352', '#4c7f4c'][i % 3]), x, h, z));
    return g;
  });
  const y = person(LEAD), cup = new T.Group(); s.add(y, cup);
  add(cup, new T.CylinderGeometry(.04, .034, .085, 32), M('#f0e2cc', {roughness: .35})); add(cup, new T.CylinderGeometry(.036, .036, .004, 32), M('#b0703c'), 0, .041, 0); add(cup, new T.TorusGeometry(.024, .006, 10, 24), M('#f0e2cc'), -.045, 0, 0);
  return {s, y, cup, walk: t => { trees.forEach(g => { g.position.z = -((g.z0 + t * .8) % 12); }); }};
}

// A dress on a hanger; y 0 is the neckline and it hangs down .8.
export function dress(material) {
  const g = new T.Group(), hanger = g.hanger = new T.Group(); g.add(hanger); material.side = T.DoubleSide;
  const profile = new T.SplineCurve([[.13, 0], [.128, -.1], [.1, -.25], [.17, -.45], [.25, -.8]].map(p => new T.Vector2(...p))).getPoints(30);
  const geo = new T.LatheGeometry(profile, 72), p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const f = 1 + .09 * ss(-.22, -.8, p.getY(i)) * Math.sin(Math.atan2(p.getZ(i), p.getX(i)) * 9); p.setXYZ(i, p.getX(i) * f, p.getY(i), p.getZ(i) * f * .4); }
  geo.computeVertexNormals(); add(g, geo, material);
  for (const k of [-1, 1]) add(g, tube([[k * .1, -.01, .02], [k * .085, .06, 0], [k * .1, -.01, -.03]], .008), material);
  add(hanger, tube([[-.13, .03, 0], [0, .085, 0], [.13, .03, 0]], .006), M('#c9a070')); add(hanger, tube([[0, .085, 0], [0, .12, 0], [.025, .145, 0], [0, .165, 0], [-.02, .15, 0]], .0035, 24), M('#d8d8e0', {metalness: .6, roughness: .3}));
  return g;
}

// Paper cup, y 0 at its middle. cup.crumple(0..1)
export function paperCup() {
  const g = new T.Group(), geo = new T.CylinderGeometry(.036, .027, .1, 48, 20, true), p = geo.attributes.position, start = p.array.slice();
  add(g, geo, M('#f3e6d0', {side: T.DoubleSide, roughness: .7}));
  g.crumple = k => {
    for (let i = 0; i < p.count; i++) {
      const [x, y, z] = start.slice(i * 3), a = Math.atan2(z, x), v = y / .05, dent = 1 - k * (.38 * Math.exp(-((v + .1) ** 2) * 3) + .16 * Math.sin(a * 5 + v * 4) + .1 * Math.sin(a * 11 - v * 7));
      p.setXYZ(i, x * dent + k * .006 * v, y * (1 - .22 * k) + k * .006 * Math.sin(a * 3), z * dent);
    }
    p.needsUpdate = true; geo.computeVertexNormals();
  };
  g.crumple(0);
  return g;
}

// Getting-ready room and party room for one scene; the shot shows one of them.
export function dressingRoom(outfits) {
  const g = new T.Group();
  g.wall = add(g, new T.PlaneGeometry(7, 4), M('#c98f78'), 0, 1.8, -1.6).material; add(g, new T.PlaneGeometry(7, .9), M('#8a5a50'), 0, .45, -1.59);
  add(g, tube([[-2, 2.02, -1.25], [2, 2.02, -1.25]], .014), M('#d8b070', {metalness: .5, roughness: .35}));
  g.rail = outfits.map(([color, x]) => { const d = dress(M(color)); d.position.set(x, 1.86, -1.25); d.rotation.y = .9; g.add(d); return d; });
  add(g, new T.CylinderGeometry(.12, .17, .2, 32, 1, true), new T.MeshBasicMaterial({color: '#ffd9a0', side: T.DoubleSide}), .78, 1.72, -1.2, false); halo(g, '#ffb868', 1.5, .5, .78, 1.72, -1.1);
  return g;
}
export function partyRoom() {
  const g = new T.Group();
  add(g, new T.PlaneGeometry(9, 5), M('#54406a'), 0, 1.9, -2.4);
  for (let row = 0; row < 2; row++) {
    const wire = [...Array(13)].map((_, i) => [i / 2 - 3, 2.45 - row * .3 - .13 * Math.abs(Math.sin(i * Math.PI / 4 + row)), -2.2]);
    add(g, tube(wire, .006, 60), M('#2a2030')); wire.forEach((p, i) => { add(g, new T.SphereGeometry(.022, 12, 10), new T.MeshBasicMaterial({color: '#ffe0a8'}), ...p, false); halo(g, ['#ffb050', '#ff8f6a', '#ffd080'][i % 3], .42, .55, ...p); });
  }
  add(g, new T.BoxGeometry(4, .06, .5), M('#e8dcc8'), 0, 1.0, -1.9);
  ['#7a9a7a', '#b08a5a', '#8a6a8a', '#6a8a9a'].forEach((c, i) => add(g, new T.CylinderGeometry(.04, .045, .26, 20), M(c, {roughness: .25}), -.7 + i * .42, 1.16, -1.9));
  return g;
}

// Flat bread, y 0 at the bottom. shape 'round', or 'map' for a first attempt. cook(0..1) browns it, puff(0..1) blows it up.
export function roti(shape = 'round') {
  const g = new T.Group(), R = shape === 'round' ? a => .075 * (1 + .012 * Math.sin(a * 3)) : a => .082 * (1 + .2 * Math.sin(a * 2 + .4) + .17 * Math.sin(a * 3 + 1) + .09 * Math.sin(a * 5) + .05 * Math.sin(a * 9));
  const map = canvasTexture(512, 512, x => {
    x.fillStyle = '#d9b67c'; x.fillRect(0, 0, 512, 512); let q = 3; const r = () => (q = q * 16807 % 2147483647) / 2147483647;
    for (let i = 0; i < 46; i++) { x.filter = `blur(${3 + 5 * r()}px)`; x.fillStyle = `rgba(${110 + 40 * r()},${62 + 20 * r()},24,${.35 + .4 * r()})`; x.beginPath(); x.ellipse(512 * r(), 512 * r(), 8 + 22 * r(), 6 + 15 * r(), 3 * r(), 0, 7); x.fill(); }
  });
  const geo = new T.SphereGeometry(1, 72, 24), p = geo.attributes.position, uv = geo.attributes.uv, mat = new T.MeshStandardMaterial({map, roughness: .9});
  const base = p.array.slice(); add(g, geo, mat);
  g.puff = k => {
    for (let i = 0; i < p.count; i++) { const [x, y, z] = base.slice(i * 3), r = R(Math.atan2(z, x)); p.setXYZ(i, x * r, .004 + y * (y > 0 ? .004 + .034 * k : .004), z * r); uv.setXY(i, x / 2 + .5, z / 2 + .5); }
    p.needsUpdate = uv.needsUpdate = true; geo.computeVertexNormals();
  };
  g.puff(0); return g;
}

// Griddle on a gas ring. set(t, flame)
export function tawa() {
  const g = new T.Group(), iron = M('#24242a', {roughness: .45, metalness: .3});
  add(g, new T.BoxGeometry(.36, .03, .3), M('#3a3c46', {roughness: .35, metalness: .5}), 0, .015, 0);
  const jets = [...Array(26)].map((_, i) => add(g, new T.ConeGeometry(.0085, .045, 8), new T.MeshBasicMaterial({color: '#2f6cf0', transparent: true, opacity: .85}), .08 * Math.cos(i * Math.PI / 13), .052, .08 * Math.sin(i * Math.PI / 13), false));
  add(g, new T.CylinderGeometry(.115, .1, .014, 56), iron, 0, .078, 0); add(g, new T.TorusGeometry(.114, .005, 10, 56), iron, 0, .085, 0).rotation.x = Math.PI / 2;
  add(g, new T.CapsuleGeometry(.011, .13, 8, 16), M('#6a4028'), -.185, .082, .03).rotation.z = Math.PI / 2;
  g.set = (t, flame) => jets.forEach((m, i) => { m.visible = flame > .02; m.scale.setScalar(flame * (.9 + .18 * Math.sin(t * 30 + i * 2))); });
  return g;
}
export function rollingPin() {
  const g = new T.Group(), wood = M('#c08a50', {roughness: .5});
  for (const [r, l, x] of [[.017, .17, 0], [.0095, .06, .115], [.0095, .06, -.115]]) add(g, new T.CapsuleGeometry(r, l - 2 * r, 8, 20), wood, x, 0, 0).rotation.z = Math.PI / 2;
  return g;
}

// Kitchen that opens onto the dining table. The cook stands at z 0 facing the camera; the table is behind, at z -2.2.
// dim(0..1) lets everything beyond the cook sink into darkness.
export function dining({wall, wood, lampLight}) {
  const s = new T.Scene(), g = {s}, W = M(wood, {roughness: .5}), dark = new T.Color('#08070d'); s.background = new T.Color('#2a1c18'); s.fog = new T.Fog(dark, 20, 40);
  g.air = new T.HemisphereLight('#ffe8cc', '#8a6a54', 1); s.add(g.air); g.key = portrait(s);
  g.table = new T.Group(); g.table.position.z = -2.5; s.add(g.table); portrait(g.table, 1.45);
  add(s, new T.PlaneGeometry(9, 5), M(wall), 0, 1.8, -3.7); add(s, new T.PlaneGeometry(9, 9), M('#7a5a44'), 0, 0, -1).rotation.x = -Math.PI / 2;
  for (const [x, y, w, h, c] of [[-.75, 2.02, .34, .44, '#d8a860'], [.72, 2.08, .3, .3, '#7a9a86'], [1.12, 1.95, .26, .36, '#c07a5a']]) { add(s, new T.BoxGeometry(w + .05, h + .05, .03), W, x, y, -3.67); add(s, new T.PlaneGeometry(w, h), M(c), x, y, -3.65); }
  add(s, new T.BoxGeometry(2.3, .05, .66), W, 0, .86, -2.12);
  g.counter = new T.Group(); s.add(g.counter); add(g.counter, new T.BoxGeometry(4, .05, .56), M('#4a4650', {roughness: .3}), 0, .965, .46); add(g.counter, new T.BoxGeometry(4, .94, .5), W, 0, .47, .46);
  g.lamp = new T.PointLight(lampLight, 1.6, 5, 1); g.lamp.position.set(0, 2.3, -1.7); s.add(g.lamp);
  const shade = add(s, new T.ConeGeometry(.2, .16, 40, 1, true), new T.MeshBasicMaterial({color: '#ffcf8a', side: T.DoubleSide}), 0, 2.3, -2.5, false), glow = halo(s, '#ff9a50', 1, .3, 0, 2.24, -2.4);
  g.chair = (x, z, color, turn = 0) => {
    const c = new T.Group(), m = M(color, {roughness: .5}); c.position.set(x, 0, z); c.rotation.y = turn; s.add(c);
    for (const k of [-1, 1]) add(c, new T.CapsuleGeometry(.017, 1.12, 8, 14), m, k * .17, .62, 0); for (const y of [.86, .99, 1.12]) add(c, new T.BoxGeometry(.34, .055, .02), m, 0, y, 0); add(c, new T.BoxGeometry(.38, .04, .34), m, 0, .5, .16);
    return c;
  };
  g.plate = (x, z) => { const p = new T.Group(); p.position.set(x, .888, z); s.add(p); add(p, new T.CylinderGeometry(.115, .1, .012, 48), M('#c9ccd4', {metalness: .55, roughness: .3})); const b = add(p, new T.CylinderGeometry(.036, .028, .03, 28), M('#c9ccd4', {metalness: .55, roughness: .3}), .055, .02, -.045); add(p, new T.CylinderGeometry(.031, .031, .004, 28), M('#d08a2a', {roughness: .4}), .055, .034, -.045); p.bread = roti(); p.bread.scale.setScalar(.85); p.bread.position.set(-.02, .007, .02); p.add(p.bread); return p; };
  g.dim = k => { s.fog.near = mix(9, 2.0, k); s.fog.far = mix(16, 3.0, k); glow.material.opacity = .3 * (1 - k); shade.visible = k < .6; g.lamp.intensity = 1.6 * (1 - k); g.table.visible = k < .97; g.air.intensity = mix(.95, .5, k); s.background.set('#2a1c18').lerp(dark, k); };
  return g;
}
