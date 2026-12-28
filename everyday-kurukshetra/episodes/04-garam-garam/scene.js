// Episode 4: garam garam rotis. One home in two times: tonight, and the evening she remembers.
import {T, L, B, M, V, ss, mix, add, cam, look, halo} from '/engine/stage.js';
import {LEAD, person, saree, plaits, watch, kurta, ponytail, moustache, child, blend, blink, talk} from '/engine/people.js';
import {dining, tawa, roti, rollingPin} from '/engine/props.js';

const c = cam(), c2 = cam();
const MAN = {cloth: '#5f7896', skin: '#a8714e', hair: '#17100e', swept: 1};
const TIRED = {open: .72, raise: .35, slant: -.55, curve: .55}, LONELY = {open: .68, raise: .55, slant: -1.1, curve: -.8, gy: -.5}, LAUGH = {open: .72, raise: 1, slant: -.1, curve: 2.2, wid: 1.4};
const SEEN = {open: 1.2, raise: 1, slant: -.6, curve: -.1}, WORRY = {open: 1.05, raise: .7, slant: -1, curve: -.7}, SURE = {open: .95, raise: .2, slant: .12, curve: .3}, CALM = {open: .95, raise: .3, curve: .7}, WARM = {open: .8, raise: .5, curve: 1.5, wid: 1.25};
const AWE = {open: 1.35, raise: 1.3, slant: -.2, curve: .3, wid: .8}, STUNNED = {open: 1.35, raise: 1.2, curve: -.1, wid: .7};

const face = (p, t, f, ...lines) => p.face({...f, open: (f.open ?? 1) * (t === null || t < .6 ? 1 : blink(t + p.id * .37)), say: Math.max(t === null ? 0 : talk(t, ...lines), f.say ?? 0)});
const laugh = (p, t, i, f = {}) => { face(p, t, {...LAUGH, laugh: .55 + .45 * Math.abs(Math.sin(t * 7 + i * 2)), ...f}); p.position.y += .012 * Math.abs(Math.sin(t * 9 + i)); p.H.rotation.z = .07 * Math.sin(t * 2.2 + i); };
const place = (p, x, z, turn = 0, y = 0) => { p.visible = true; p.position.set(x, y, z); p.rotation.y = turn; p.H.rotation.set(0, 0, 0); };
const rest = p => { p.R(.17, .98, .3, {aim: V(-.5, 0, 1), back: V(0, 1, 0)}); p.L(-.17, .98, .3, {aim: V(.5, 0, 1), back: V(0, 1, 0)}); };
// The pose the story hangs on: one hand on the roti, the back of the other wrist to a tired forehead. wipe 0..1, press 0..1
function cook(p, t, wipe = 1, press = .5) {
  const w = p.H.scale.x;  // children have bigger heads
  p.L(-.09, 1.13 - .012 * press + .006 * Math.sin(t * 3), .34, {aim: V(.45, -.5, .8), back: V(0, 1, .5)});
  p.R(mix(.2, .15 * w, wipe) + .22 * Math.sin(Math.PI * wipe), mix(1.05, 1.655 + (w - 1) * .2, wipe), mix(.3, .15 * w, wipe), {out: .3, aim: V(mix(-.4, -.9, wipe), mix(-.1, .35, wipe), .3), back: V(0, mix(1, .1, wipe), mix(.3, -1, wipe))});
  p.H.rotation.set(.1, 0, -.07 * wipe);
}

function home(style, cast) {
  const g = dining(style), S = g.s; Object.assign(g, cast); g.people = Object.values(cast); g.people.forEach(p => S.add(p));
  g.pan = tawa(); g.pan.position.set(0, .99, .44); g.bread = roti(); g.bread.position.y = .087; g.pan.add(g.bread); S.add(g.pan);
  g.steam = [...Array(9)].map((_, i) => Object.assign(halo(S, '#fff0dc', .2, 0, 0, 0, 0), {i}));
  g.seats = [-.44, 0, .44].map(x => g.chair(x, -2.95, '#c79a5e')); g.plates = [-.44, 0, .44].map(x => g.plate(x, -2.12)); g.plates[2].bread.visible = false;
  g.glow = new T.PointLight('#ffcf9a', 0, 1.6, 1.3); S.add(g.glow);  // keeps a child's face bright in the dark
  // stove: the cook's x; every shot starts from here
  g.reset = (t, x = 0, flame = 1) => {
    g.people.forEach(p => { p.visible = false; }); g.dim(0); g.counter.visible = g.pan.visible = true; g.bread.visible = true; g.bread.puff(.5 + .5 * Math.sin(t * 1.6)); g.pan.position.x = x; g.pan.set(t, flame); g.glow.intensity = 0;
    g.steam.forEach(q => { const u = (t * .4 + q.i / 9) % 1; q.position.set(x + .05 * Math.sin(q.i * 2 + u * 5), 1.1 + .55 * u, .46); q.scale.setScalar(.1 + .22 * u); q.material.opacity = .13 * flame * Math.sin(Math.PI * u); });
    g.plates.forEach((p, i) => { p.visible = true; p.bread.visible = i < 2; }); g.seats.forEach(q => { q.visible = true; });
  };
  g.table3 = () => { g.counter.visible = g.pan.visible = false; g.steam.forEach(q => { q.material.opacity = 0; }); };  // shots at the table
  return g;
}

// ---------- tonight
const her = person(LEAD), him = person(MAN), aunty = person({cloth: '#5d4a6e', skin: '#b07a56', hair: '#4a4348', length: .28, wave: .6}), uncle = person({cloth: '#b3a27e', skin: '#9a6848', hair: '#8d8984', swept: -1}), girl = person({cloth: '#f0b92c', skin: '#b98060', hair: '#1c1110', length: -.06, wave: 0});
kurta(her, '#7e1c1c'); kurta(him, '#46597a'); watch(her); saree(aunty, '#8d6f9e', '#d8b060'); moustache(uncle, '#8d8984'); child(girl); plaits(girl, '#1c1110', '#e8643a');
const N = home({wall: '#b98a68', wood: '#6a4630', lampLight: '#ffd9a8'}, {her, him, aunty, uncle, girl}), S = N.s;
const pin = rollingPin(), board = add(S, new T.CylinderGeometry(.115, .115, .025, 48), M('#c9965c', {roughness: .5}), .42, 1.003, .44), flat = roti(), odd = roti('map'), extra = roti(), bag = new T.Group(); S.add(pin, flat, odd, extra, bag);
for (const [w, h, y] of [[.3, .24, 0]]) add(bag, new T.BoxGeometry(w, h, .08), M('#4a3a34', {roughness: .5}), 0, y, 0); add(bag, new T.TorusGeometry(.08, .009, 10, 30, Math.PI), M('#33261f'), 0, .12, 0); bag.position.set(-.82, 1.5, -3.6);  // her work bag on its hook

// ---------- then
const little = person({...LEAD, length: -.06, wave: 0}), mother = person({cloth: '#7a3a34', skin: '#a9704f', hair: '#1a0f0d', length: .46, wave: 1}), father = person({...MAN, cloth: '#a8946e'}), aunt = person({cloth: '#4e6a58', skin: '#b98060', hair: '#2a1c18', length: .3, wave: .3}), grandpa = person({cloth: '#a89a84', skin: '#9a6848', hair: '#d8d2c8', swept: -1});
ponytail(little, LEAD.hair, '#f0628c', '#fff1f4'); child(little); saree(mother, '#d9a94e', '#8a2a26'); saree(aunt, '#7f9e84', '#d8b060'); moustache(father, '#17100e'); moustache(grandpa, '#d8d2c8');
const O = home({wall: '#a8a070', wood: '#5a3a26', lampLight: '#ffc880'}, {little, mother, father, aunt, grandpa});

// tonight's start: her at the stove at x, the family laughing behind
function now(t, x = -.15, flame = 1) {
  N.reset(t, x, flame); board.visible = true; board.position.x = .3; pin.visible = true; pin.position.set(.3, 1.04, .47); pin.rotation.set(0, .3, 0); flat.visible = odd.visible = extra.visible = false; S.add(pin);
  place(her, x, 0);
}
function family(t, mood = 'laugh') {  // seen past her shoulder, so everyone sits on the free side
  const list = [[him, .1, -2.75, -.1], [aunty, .5, -2.8, -.25], [uncle, -.62, -2.75, .3]];
  list.forEach(([p, x, z, r], i) => { place(p, x, z, r, -.13); rest(p); if (mood === 'laugh') laugh(p, t, i); });
  place(girl, .4, -1.75, -.35, -.06); rest(girl); face(girl, t, {open: 1.1, raise: .5, curve: .1, gx: -.8});
}
const MIRROR = (g, k) => look(g, 0, 1.62, mix(1.95, 1.8, k), 0, 1.46, 0);  // mother and daughter share this camera
function past(t, k) { O.reset(t); O.air.color.set('#ffdca8'); place(mother, 0, 0); cook(mother, t); face(mother, t, TIRED); MIRROR(c2, k); }
function dark(t) { now(t, -.17, .5); N.dim(1); cook(her, t, 0); face(her, t, LONELY); }
function copying(t, x, z, turn, y, f) { place(girl, x, z, turn, y); cook(girl, t, 1, .5 + .5 * Math.sin(t * 5)); face(girl, t, f); }
function together(t) {  // side by side at the counter
  now(t, -.2); board.position.x = .22; place(him, .22, 0, -.05);
}

export const shots = {
  stove: () => ({s: S, c, f(t, k) {
    now(t); family(t); face(aunty, t, {...LAUGH, laugh: .5 + .5 * Math.abs(Math.sin(t * 12))}); aunty.L(-.1, 1.27, .3, {aim: V(0, 1, .1), back: V(0, 0, 1)});
    cook(her, t, 0, .5 + .5 * Math.sin(t * 6)); her.H.rotation.set(.04, .05, .03 * Math.sin(t * 2)); face(her, t, {...TIRED, gx: .4 * ss(.2, .6, k), curve: mix(.9, .4, k)}); look(c, -.01, 1.78, mix(1.9, 1.78, k), -.01, 1.4, 0);
  }}),
  serve: () => ({s: S, c, f(t, k) {  // she stands behind her own empty chair
    now(t); N.table3(); board.visible = pin.visible = false;
    [[aunty, -.44, .15], [him, 0, .1]].forEach(([p, x, r], i) => { place(p, x, -2.75, r, -.13); rest(p); laugh(p, t, i, i ? {gx: -.6} : {gx: .5}); });
    him.L(-.04, 1.27, .27, {aim: V(.3, .9, -.1), back: V(0, .1, 1)}); extra.visible = true; extra.scale.setScalar(.5); extra.position.set(.03, 1.24 + him.position.y + .13, -2.42); extra.rotation.set(1.3, 0, .3); N.plates[1].bread.visible = false;
    const back = ss(.1, .4, k), sad = ss(L.amma.a - .2, L.amma.a + .5, t);
    place(her, .4, -3.12, mix(-.35, 0, back)); her.L(mix(-.32, -.18, back), mix(1.12, 1.0, back), mix(.42, .28, back), {aim: V(-.6, -.2, 1), back: V(0, 1, 0)}); her.R(.2, 1.02, .28, {aim: V(-.6, 0, 1), back: V(0, 1, 0)});
    face(her, t, blend({...CALM, gx: -.5, gy: -.4}, {...LONELY, curve: -.2, gy: -.8, gx: 0}, sad)); her.H.rotation.set(.1 + .08 * sad, 0, 0);
    look(c, .08, 1.76, mix(.75, .5, k), .08, 1.32, -2.7);
  }}),
  bubble: () => ({s: S, c, f(t, k) {  // the steam swells into a memory
    now(t, 0); family(t); him.position.x = .45; aunty.position.x = -.45; uncle.visible = girl.visible = false; cook(her, t, .0); face(her, t, {...LONELY, gy: -.9}); MIRROR(c, 0);
    supper(t); this.inset = {s: O.s, c: c2, x: 540, y: mix(1250, 960, ss(.2, 1, k)), r: 1160 * ss(.1, 1, k) ** 1.5, a: 1};
  }}),
  then: () => ({s: S, c, f(t) { supper(t); this.inset = {s: O.s, c: c2, x: 540, y: 960, r: 1300, a: 1}; }}),
  girl: () => ({s: S, c, f(t, k) {  // only the little girl looks
    O.reset(t, .33); O.pan.position.z = -.6; O.counter.position.z = -1.04; O.steam.forEach(q => { q.position.z -= 1.04; }); place(mother, .32, -1.04); cook(mother, t); face(mother, t, TIRED);
    const turn = ss(.05, .4, k); place(little, -.13, -.1, mix(.1, .7, turn), .3); rest(little); face(little, t, blend({...CALM, curve: 1}, {...SEEN, gx: .8, open: 1.1, slant: -.8, curve: -.4}, turn)); little.H.rotation.y = .25 * turn;
    look(c2, 0, 1.6, mix(1.85, 1.72, k), .03, 1.4, 0); this.inset = {s: O.s, c: c2, x: 540, y: 960, r: 1300, a: 1};
  }}),
  match: () => ({s: S, c, f(t, k) {
    now(t, 0); family(t); him.position.x = .5; aunty.position.x = -.5; uncle.visible = girl.visible = false; cook(her, t); face(her, t, TIRED); O.counter.position.z = 0; O.pan.position.z = .44; past(t, k); MIRROR(c, k); O.counter.position.z = 0;
    this.inset = {s: O.s, c: c2, x: 540, y: 960, r: 1300, a: 1 - ss(.45, .9, k)};
  }}),
  dark: () => ({s: S, c, f(t, k) {
    const q = ss(B.dark, B.dark + 1.7, t); now(t, -.13, 1 - .5 * q); family(t); cook(her, t, 1 - ss(0, .2, k)); face(her, t, blend(TIRED, LONELY, ss(.15, .6, k))); her.H.rotation.y = .3 * Math.sin(Math.PI * ss(.1, .5, k)); N.dim(q);
    look(c, .0, 1.68, mix(1.9, 1.65, k), 0, 1.47, 0);
  }}),
  verse: () => ({s: S, c, f(t, k) {
    dark(t); const come = ss(0, .3, k); copying(t, .2, -.5, -.25, .22, {open: 1, raise: .6, curve: .8, gx: -.6}); N.glow.intensity = 1.5 * come; N.glow.position.set(.35, 1.75, .15); her.position.x = -.2; N.pan.position.x = -.2; board.visible = pin.visible = false;
    look(c, .02, 1.85, 2.0, .02, 1.53, 0);
  }}),
  notice: () => ({s: S, c, f(t, k) {  // her eyes, then her head, find the girl
    dark(t); const see = ss(B.see, B.see + .4, t); her.position.x = -.13; copying(t, .19, -.48, -.35, .22, {open: 1, raise: .7, curve: 1.4, gx: -.7}); N.glow.intensity = 1.6; N.glow.position.set(.33, 1.75, .15); board.visible = pin.visible = false;
    her.H.rotation.set(.05, .5 * see, 0); her.rotation.y = .2 * see; face(her, t, blend(LONELY, {...SEEN, gx: .9, gy: -.4}, see)); look(c, .02, 1.72, mix(1.75, 1.62, k), .01, 1.48, 0);
  }}),
  me: () => ({s: S, c, f(t) {  // the girl, herself at that age, the girl again
    const then = t > L.me.a + .1 && t < L.me.a + 1.25, near = g => look(g, 0, 1.36, 1.4, 0, 1.17, 0); this.inset = null;
    if (then) { O.reset(t); O.table3(); O.dim(1); O.glow.intensity = .8; O.glow.position.set(.2, 1.5, .8); place(little, 0, 0, 0, .1); cook(little, t, 1, .5 + .5 * Math.sin(t * 5)); face(little, t, {open: 1, raise: .7, curve: 1.2}); near(c2); this.inset = {s: O.s, c: c2, x: 540, y: 960, r: 1300, a: 1}; return; }
    now(t); N.table3(); board.visible = pin.visible = false; her.visible = false; N.dim(1); copying(t, 0, 0, 0, .1, {open: 1, raise: .7, curve: 1.6, wid: 1.2}); N.glow.intensity = .8; N.glow.position.set(.2, 1.5, .8); near(c);
  }}),
  drop: () => ({s: S, c, f(t, k) {  // she understands
    dark(t); her.position.x = 0; N.pan.position.x = 0; board.visible = pin.visible = false; her.H.rotation.set(0, .3, 0); her.rotation.y = .1; face(her, k < .3 ? null : t, blend({...SEEN, gx: .7, curve: .5}, {...SEEN, gx: .6, open: 1.05, slant: -1.1, curve: -.7}, ss(.1, .7, k))); look(c, 0, 1.6, mix(1.25, 1.12, k), 0, 1.55, 0);
  }}),
  back: () => ({s: S, c, f(t, k) {  // the room returns; this time her hands stay still
    now(t); family(t); N.dim(1 - ss(0, .3, k)); face(aunty, t, {...LAUGH, laugh: .5 + .5 * Math.abs(Math.sin(t * 12))}); aunty.L(-.1, 1.27, .3, {aim: V(0, 1, .1), back: V(0, 0, 1)}); copyAtTable(t);
    her.L(-.15, 1.03, .3, {aim: V(.4, 0, 1), back: V(0, 1, 0)}); her.R(.15, 1.03, .3, {aim: V(-.4, 0, 1), back: V(0, 1, 0)}); face(her, t, {open: .95, raise: .3, slant: -.5, curve: -.3, gx: .3}); look(c, .02, 1.76, mix(1.85, 1.75, k), .02, 1.42, 0);
  }}),
  fear: () => ({s: S, c, f(t, k) {
    now(t); family(t); const say = t > L.fear.a + 1.4; her.L(-.02, 1.2, .24, {aim: V(.6, .6, .1), back: V(0, 0, 1)}); her.R(.06, 1.17, .25, {aim: V(-.8, .4, .1), back: V(0, 0, 1)});
    face(her, t, {...WORRY, gx: say ? .9 : .45, gy: .1}); her.H.rotation.set(.04, say ? .38 : .15, -.03); look(c, .0, 1.67, mix(1.62, 1.48, k), .0, 1.49, 0);
  }}),
  decide: () => ({s: S, c, f(t, k) {  // the girl's hands again; she turns the flame down
    const q = ss(B.flame, B.flame + .4, t); now(t, -.17, 1 - .75 * q); family(t); copyAtTable(t); girl.position.set(.24, .2, -.95);
    her.L(-.12, 1.05, .32, {aim: V(.3, -.3, 1), back: V(0, 1, 0)}); her.R(.15, 1.03, .3, {aim: V(-.4, 0, 1), back: V(0, 1, 0)}); const sure = ss(.05, .28, k), down = ss(.72, .85, k); her.H.rotation.set(mix(mix(.04, -.04, sure), .06, down), mix(.45, .12, ss(.3, .6, k)), 0); face(her, t, blend(blend({...WORRY, gx: .8, gy: -.3}, {...SURE, gx: mix(.7, .2, ss(.3, .6, k)), gy: 0}, sure), {...SURE, gy: -.7}, down));
    look(c, .03, 1.74, 1.8, .03, 1.44, 0);
  }}),
  resolve: () => ({s: S, c, f(t, k) {
    now(t, 0, .25); rest(her); board.visible = pin.visible = false; const up = ss(0, .35, k); her.H.rotation.set(mix(.14, -.03, up), 0, 0); her.position.y = .01 * up; face(her, t, blend({...SURE, gy: -.9, open: .7}, SURE, up)); look(c, 0, 1.6, mix(1.3, 1.08, k), 0, 1.56, 0);
  }}),
  turn: () => ({s: S, c, f(t, k) {  // calm; she makes room and holds out the rolling pin
    now(t, -.12, .4); board.position.x = .32; const out = ss(L.dear.b, L.dear.b + .5, t), called = ss(L.dear.a + .25, L.dear.a + .65, t); place(her, mix(-.1, -.15, out), 0, .3); her.H.rotation.set(-.03, mix(.4, .2, ss(L.come.a, L.come.a + .5, t)), .03);
    place(him, .5, -2.75, -.1, -.13); rest(him); laugh(him, t, 0); if (called > 0) him.face(blend({...WARM, gx: -.3}, {...SEEN, gx: -.6, curve: .3}, called)); him.H.rotation.set(-.05 * called, -.15 * called, 0);
    her.L(-.17, 1.02, .28, {aim: V(.4, 0, 1), back: V(0, 1, 0)}); her.R(mix(.16, .1, out), mix(1.02, 1.17, out), mix(.28, .4, out), {aim: V(-.25, 1, .1), back: V(.2, .1, 1)});
    her.updateMatrixWorld(); pin.position.copy(her.R.hand.localToWorld(V(0, .075, -.026))); pin.rotation.set(0, .25, .5); face(her, t, {...SURE, curve: .8, gx: .6}, 'dear', 'come', 'cook'); look(c, -.05, 1.62, mix(1.55, 1.4, k), -.05, 1.45, .05);
  }}),
  freeze: () => ({s: S, c, f(t, k) {  // the pin, then her empty chair
    seated(null); const q = ss(.5, .62, k); him.L(-.04, 1.27, .27, {aim: V(.3, .9, -.1), back: V(0, .1, 1)}); extra.visible = true; extra.scale.setScalar(.5); extra.position.set(.01, 1.24, -2.42); extra.rotation.set(1.3, 0, .3); face(him, null, {...STUNNED, gx: mix(0, 1, q), gy: mix(.15, -.4, q)});
    look(c, .17, 1.62, -.72, .17, 1.3, -2.75);
  }}),
  haan: () => ({s: S, c, f(t) {
    const up = ss(B.stand, B.stand + .6, t), soft = ss(L.haan.a, L.haan.a + .5, t); seated(t); him.position.y = mix(-.13, .06, up); him.position.x = .1 * up; him.rotation.y = .3 * up; face(him, t, blend({...STUNNED, gx: .2}, {...WARM, curve: 1.1}, soft), 'haan'); him.H.rotation.set(.12 * Math.sin(Math.PI * ss(L.haan.a, L.haan.a + .7, t)), 0, .05 * soft);
    extra.scale.setScalar(1); [aunty].forEach(p => face(p, t, {open: 1.1, raise: .8, curve: .4 + up, gx: .7})); look(c, .17, 1.68, mix(-.72, -.6, up), .17, mix(1.3, 1.42, up), -2.75);
  }}),
  roll: () => ({s: S, c, f(t, k) {
    together(t); const s = .04 * Math.sin(t * 7); flat.visible = true; flat.position.set(.22, 1.016, .44); flat.scale.set(1.15, .6, 1.15);
    pin.position.set(.22, 1.04, .45 + s); pin.rotation.set(s * 40, 0, 0); him.R(.135, 1.095, .35 + s, {aim: V(0, -.45, 1), back: V(0, 1, .3)}); him.L(-.135, 1.095, .35 + s, {aim: V(0, -.45, 1), back: V(0, 1, .3)}); him.H.rotation.set(.16, -.05, .04 * Math.sin(t * 3)); face(him, t, {open: .9, raise: .5, slant: -.2, curve: .5, gy: -.9});
    cook(her, t, 0, .5 + .5 * Math.sin(t * 5)); her.R(.16, 1.03, .2, {aim: V(-.4, 0, 1), back: V(0, 1, 0)}); her.H.rotation.set(.03, .4 * ss(.3, .6, k), 0); face(her, t, blend({...CALM, gy: -.7}, {...WARM, gx: .8, gy: -.5}, ss(.3, .6, k))); look(c, .02, 2.02, mix(2.35, 2.2, k), .02, 1.33, .1);
  }}),
  map: () => ({s: S, c, f(t, k) {  // his first roti
    together(t); pin.position.set(.42, 1.02, .5); const up = ss(B.show - .3, B.show + .15, t), ha = ss(B.laugh - .1, B.laugh + .25, t), j = .008 * Math.sin(t * 16) * ha;
    odd.visible = true; odd.scale.setScalar(1.35); odd.position.set(.2, mix(1.08, 1.3, up) + j, .36); odd.rotation.set(mix(.2, 1.45, up), 0, .1 * Math.sin(t * 2)); him.R(.13, mix(1.04, 1.2, up) + j, .3, {aim: V(-.35, 1, .1), back: V(.5, 0, -1)}); him.L(-.15, mix(1.04, 1.2, up) + j, .3, {aim: V(.35, 1, .1), back: V(-.5, 0, -1)});
    face(him, t, blend({...STUNNED, gy: -.6, curve: -.4}, LAUGH, ha)); him.H.rotation.set(.1 - .16 * ha, -.25 * ha, -.08 * ha); cook(her, t, 0); her.R(mix(.2, .04, ha), mix(1.05, 1.24, ha), .27, {aim: V(-.5, .8, .1), back: V(0, 0, 1)});
    face(her, t, blend({...CALM, gx: .8, gy: -.5}, {...LAUGH}, ha)); if (ha > .5) her.face({...LAUGH, gx: .6, laugh: .5 + .4 * Math.abs(Math.sin(t * 7))}); if (ha > .5) him.face({...LAUGH, gx: -.6, laugh: .5 + .5 * Math.abs(Math.sin(t * 6 + 1))}); her.H.rotation.set(-.1 * ha, .35, .1 * ha); look(c, .05, 1.75, mix(2.2, 2.05, ha), .05, 1.4, 0);
  }}),
  wait: () => ({s: S, c, f(t, k) {  // everyone puts their roti down
    now(t); N.table3(); board.visible = pin.visible = her.visible = him.visible = false; const down = [ss(.02, .3, k), ss(.3, .6, k)];
    place(aunty, -.2, -2.75, .12, -.13); place(uncle, .26, -2.8, -.2, -.13); [[aunty, extra, -.2], [uncle, flat, .26]].forEach(([p, bread, x], i) => { const d = down[i]; rest(p); p.R(.13, mix(1.22, 1.01, d), .33, {aim: V(-.5, mix(.7, .1, d), .7), back: V(0, .6, .6)}); bread.visible = true; bread.scale.setScalar(.62); bread.rotation.set(mix(1.2, 0, d), 0, 0); p.updateMatrixWorld(); bread.position.copy(p.R.hand.localToWorld(V(0, .09, -.03))).lerp(V(x + .02, .9, -2.2), ss(.75, 1, d)); });
    N.plates.forEach(p => { p.visible = false; }); face(uncle, t, {...WARM, gx: -.6}); aunty.L(-.2, 1.0 + .16 * ss(.35, .5, k), .33, {aim: V(-.4, .5, .8), back: V(0, .6, -.6)}); aunty.H.rotation.set(0, 0, .05 * Math.sin(t * 2.4)); face(aunty, t, {...WARM, gx: .15}, 'wait');
    look(c, .02, 1.72, mix(-.4, -.55, k), .02, 1.3, -2.75);
  }}),
  sit: () => ({s: S, c, f(t, k) {  // the empty chair is hers
    const down = ss(.05, .35, k); now(t); N.table3(); board.visible = pin.visible = uncle.visible = girl.visible = false; N.plates[2].bread.visible = true;
    place(him, 0, -2.75, .12, mix(.06, -.13, down)); place(her, .44, -2.75, -.12, mix(.06, -.13, down)); place(aunty, -.5, -2.75, .2, -.13);
    [[him, .7], [her, -.7], [aunty, .5]].forEach(([p, gx], i) => { rest(p); face(p, t, {...WARM, gx}); eat(p, t, i, ss(.45, .6, k)); }); her.H.rotation.y = -.15; him.H.rotation.y = .15;
    look(c, .2, 1.78, mix(.35, .1, k), .2, 1.24, -2.6);
  }}),
  awe: () => ({s: S, c, f(t, k) {  // framed like the little girl and her mother, but now there are two
    const close = k > .42, q = ss(.55, .85, k); now(t); N.table3(); board.visible = pin.visible = false; aunty.visible = uncle.visible = false; N.plates[2].bread.visible = true;
    her.visible = him.visible = !close; place(girl, close ? 0 : -.3, close ? 0 : -1.25, close ? .2 : .7, .3); rest(girl); girl.H.rotation.set(-.08, close ? .05 : .2, 0); face(girl, t, blend({...AWE, gx: mix(.9, .5, ss(.12, .3, k)), gy: .2, curve: .8}, {...AWE, curve: 1.5, wid: 1.1, open: 1.15, gx: .35, gy: .3}, q)); if (q < .25) girl.face({...AWE, gx: close ? .45 : .8, gy: .25, say: .5});  // lips parted
    if (close) { look(c, 0, 1.55, mix(1.5, 1.2, ss(.42, 1, k)), 0, 1.45, 0); return; }
    place(him, .02, -2.75, .12, -.02); place(her, .42, -2.75, -.12, -.02); [[him, .8], [her, -.8]].forEach(([p, gx], i) => { rest(p); face(p, t, {...WARM, gx}); eat(p, t, i, 1); }); her.H.rotation.y = -.25; him.H.rotation.y = .25; look(c, .04, 1.75, mix(.75, .6, k), .06, 1.42, -2.0);
  }}),
};

function supper(t) {  // the remembered table
  O.reset(t); O.table3(); [[father, -.42, .15], [aunt, .42, -.15]].forEach(([p, x, r], i) => { place(p, x, -2.75, r, -.13); rest(p); laugh(p, t, i); }); place(grandpa, .75, -2.95, -.3, -.1); rest(grandpa); laugh(grandpa, t, 2);
  place(little, 0, -2.6, 0, .13); rest(little); face(little, t, {...CALM, gx: .5}); look(c2, 0, 1.66, -.2, 0, 1.34, -2.75);
}
function eat(p, t, i, k) {  // a piece of roti to the mouth and back
  const b = k * ss(.1, .7, .5 + .5 * Math.sin(t * 2.6 + i * 2)); p.L(mix(-.15, -.065, b), mix(1.0, 1.39, b), mix(.33, .24, b), {aim: V(mix(.5, .45, b), mix(0, .9, b), mix(1, -.55, b)), back: V(-.2, mix(1, .1, b), mix(0, 1, b))});
}
function copyAtTable(t) { cook(girl, t, 1, .5 + .5 * Math.sin(t * 5)); }
function seated(t) {  // his side of the table: her chair is empty beside him
  now(t ?? 0); N.table3(); board.visible = pin.visible = her.visible = false; place(aunty, -.46, -2.8, .3, -.13); rest(aunty); face(aunty, t, {open: 1.15, raise: .9, curve: .2, gx: .7}); place(him, 0, -2.75, 0, -.13); rest(him); extra.rotation.set(0, 0, 0);
}

export function thumb() { shots.dark().f(L.alone.b, .8); N.dim(.55); look(c, 0, 1.7, 1.55, 0, 1.56, 0); return {s: S, c}; }
