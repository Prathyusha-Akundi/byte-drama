// The shot in our current look: the same character, lights and finish as the episodes (loaded from everyday-kurukshetra, unchanged).
import {T, M, V, add, cam, look, halo, portrait, canvasTexture, mix, ss} from '/engine/stage.js';
import {LEAD, person, kurta, blend} from '/engine/people.js';
import {perf} from '/@test/shot.js';

const S = new T.Scene(), c = cam(); S.background = new T.Color('#1b1426');
const air = new T.HemisphereLight('#b9a3d8', '#5a3444', .75), key = portrait(S); key.intensity = 6; S.add(air); const fill = new T.PointLight('#c9b6ff', .55, 3, 1); fill.position.set(.1, 1.45, 1.3); S.add(fill);

// dusk window, wall and curtain
const dusk = canvasTexture(1024, 1400, x => {
  const g = x.createLinearGradient(0, 0, 0, 1400); [[0, '#3a3170'], [.4, '#8a4a80'], [.68, '#ee7f55'], [.85, '#ffc277']].forEach(s => g.addColorStop(...s)); x.fillStyle = g; x.fillRect(0, 0, 1024, 1400);
  x.fillStyle = '#33244f'; [[0, 210, 330], [190, 150, 430], [330, 190, 300], [500, 130, 400], [620, 210, 270], [820, 210, 360]].forEach(([a, w, h]) => x.fillRect(a, 1400 - h, w, h));
  x.fillStyle = '#ffcf7a'; for (let i = 0; i < 46; i++) x.fillRect((i * 197) % 1000, 1080 + (i * 83) % 300, 13, 19);
});
add(S, new T.PlaneGeometry(1.05, 1.5), new T.MeshBasicMaterial({map: dusk}), .12, 1.85, -1.3, false);
const wall = M('#5b4460'), frame = M('#33222e');
add(S, new T.PlaneGeometry(1.2, 3), wall, -1, 1.6, -1.25); add(S, new T.PlaneGeometry(1.2, 3), wall, 1.24, 1.6, -1.25); add(S, new T.PlaneGeometry(4, 1), wall, 0, .62, -1.25);
for (const x of [-.4, .12, .64]) add(S, new T.BoxGeometry(.035, 1.7, .05), frame, x, 1.92, -1.22);
add(S, new T.BoxGeometry(1.12, .035, .05), frame, .12, 1.72, -1.22); add(S, new T.BoxGeometry(1.2, .05, .12), frame, .12, 1.12, -1.2);

const her = person(LEAD); kurta(her, '#7e1d1f'); S.add(her);

// desk with laptop (seen from behind), cold tea and phone
const D = 1.165; add(S, new T.BoxGeometry(2.4, .05, .95), M('#7d5038', {roughness: .5}), 0, D - .025, .695);
const laptop = new T.Group(); laptop.position.set(-.17, D, .43); laptop.rotation.y = .38; laptop.scale.setScalar(.92); S.add(laptop);
const shell = M('#a3a9ba', {metalness: .2, roughness: .45});
const lid = new T.Group(); lid.rotation.x = .26; laptop.add(lid);
add(lid, new T.BoxGeometry(.25, .165, .006), shell, 0, .0855, 0); add(lid, new T.CircleGeometry(.012, 32), M('#dfe6f5', {emissive: '#9ab4ff', emissiveIntensity: .7}), 0, .09, .0035);
add(lid, new T.PlaneGeometry(.236, .15), new T.MeshBasicMaterial({color: '#cfe2ff'}), 0, .0855, -.0036, false).rotation.y = Math.PI;
add(laptop, new T.BoxGeometry(.25, .01, .16), shell, 0, .005, -.09);
const glow = new T.PointLight('#8fbcff', 1.7, 2.4, 1.3); glow.position.set(-.13, 1.36, .46); S.add(glow);

const cup = new T.Group(); cup.position.set(.055, D, .44); cup.scale.setScalar(1.25); S.add(cup); const china = M('#e9dcc6', {roughness: .3});
const wallOf = [[.018, 0], [.024, .002], [.03, .02], [.036, .05], [.0375, .062], [.035, .062], [.0335, .05]].map(p => new T.Vector2(...p));
add(cup, new T.LatheGeometry(wallOf, 48), Object.assign(china, {side: T.DoubleSide})); add(cup, new T.CylinderGeometry(.052, .036, .007, 48), M('#b9a78f', {roughness: .5}), 0, .002, 0);
add(cup, new T.CircleGeometry(.0342, 40), M('#8d5a35', {roughness: .75}), 0, .053, 0).rotation.x = -Math.PI / 2; add(cup, new T.TorusGeometry(.027, .0011, 8, 40), M('#b98a5e'), 0, .0535, 0).rotation.x = Math.PI / 2;
add(cup, new T.TorusGeometry(.017, .0042, 12, 30), china, .044, .034, 0);

const call = canvasTexture(500, 1000, x => {
  const g = x.createLinearGradient(0, 0, 0, 1000); g.addColorStop(0, '#31507e'); g.addColorStop(1, '#16223c'); x.fillStyle = g; x.fillRect(0, 0, 500, 1000);
  const dot = (a, b, r, col) => { x.fillStyle = col; x.beginPath(); x.arc(a, b, r, 0, 7); x.fill(); };
  dot(250, 300, 125, '#8fb0dc'); dot(250, 268, 46, '#2b4468'); x.fillStyle = '#2b4468'; x.beginPath(); x.ellipse(250, 385, 82, 52, 0, Math.PI, 0); x.fill();
  dot(125, 800, 74, '#e2473f'); dot(375, 800, 74, '#3ecb6c');
});
const phone = new T.Group(); phone.position.set(.162, D + .006, .52); S.add(phone);
add(phone, new T.BoxGeometry(.074, .008, .15), M('#15141b', {roughness: .3}));
const screen = add(phone, new T.PlaneGeometry(.068, .143), new T.MeshBasicMaterial({map: call}), 0, .0045, 0, false); screen.rotation.x = -Math.PI / 2;
const ringGlow = halo(S, '#6fa8ff', .3, 0, .162, D + .03, .52);

const FORCED = {open: 1.05, raise: 1, slant: -.95, grit: true, gx: -.5, gy: -.3}, GONE = {open: .74, raise: .5, slant: -1.05, curve: -.95, gx: .55, gy: -.75};
export const shots = {desk: () => ({s: S, c, f(t) {
  const p = perf(t), k = 1 - p.smile;
  const f = k < .4 ? {...FORCED, open: 1.05 - .15 * p.strain} : blend({...FORCED, curve: 1.4, wid: 1.4}, GONE, ss(.3, 1, k)); f.gx = mix(-.5, .55, p.gaze); f.gy = mix(-.3, -.85, p.gaze);
  her.face({...f, open: f.open * (1 - .9 * p.blink)});
  her.position.y = -.02 + .002 * p.breath - .012 * p.sink; her.H.rotation.set(mix(-.02, .13, p.sink), mix(-.1, .06, p.gaze), mix(-.05, .03, p.sink));
  her.R(.26, D + .03, .3, {aim: V(-1, .1, .3), back: V(0, 1, 0)}); her.L(-.24, D + .03, .3, {aim: V(1, .1, .3), back: V(0, 1, 0)});
  glow.intensity = 1.0 + .03 * Math.sin(t * 5);
  phone.position.x = .162 + .0012 * p.buzz; phone.rotation.y = -.22 + .02 * p.buzz; screen.material.color.setScalar(.55 + .75 * p.pulse); ringGlow.material.opacity = .4 * p.pulse;
  const z = mix(1.74, 1.65, p.push); look(c, .015, 1.66, z, .0, 1.405, 0);
}})};
