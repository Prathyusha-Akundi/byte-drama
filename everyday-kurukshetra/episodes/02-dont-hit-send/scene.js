// Episode 2: one morning in the kitchen, twice. The milk rises as the anger does.
import {T, L, B, ss, mix, V, ru, cam, look, halo, canvasTexture} from '/engine/stage.js';
import {blink} from '/engine/people.js';
import {kitchen, bedroom, garden, bubble} from '/engine/props.js';

const K = kitchen(), {y, pan} = K, BED = bedroom(), OUT = garden(), c = cam(), eyes = cam(52);
const CHAT = [[0, 2], [1, 1], [0, 3]], MINE = [...CHAT, [1, 3]];
const FURY = {open: .8, raise: -.5, slant: 1.3, curve: -1.2, gy: -.6, flush: .9};
const TIRED = {open: .55, raise: .5, slant: -.9, curve: -1};
const CALM = {open: .95, raise: .3, slant: -.15, curve: .5};
const blend = (a, b, k) => Object.fromEntries(['open', 'raise', 'slant', 'curve', 'gx', 'gy', 'flush', 'wid'].map(n => {
  const d = {open: 1, wid: 1}[n] ?? 0; return [n, mix(a[n] ?? d, b[n] ?? d, k)];
}));
const talk = (t, ...names) => names.some(n => t > L[n].a && t < L[n].b) ? .35 + .65 * Math.abs(Math.sin(t * 13)) : 0;

const BACK = [.36, 1.21, -.82], FRONT = [0, .98, .62];  // where the stove stands: behind her, or between her and the camera
const crowd = B.bubbles.map((_, i) => {
  const b = bubble(i % 2), side = i % 2 ? 1 : -1;
  b.at = V(side * ru(.27, .37), ru(i % 2 ? 1.5 : 1.3, 1.8), ru(-.45, -.1)); b.side = side; K.s.add(b);
  return b;
});
const steam = [...Array(22)].map(() => Object.assign(halo(K.s, '#fff0dc', ru(.08, .16), 0, 0, 0, 0), {u: [ru(-.07, .07), ru(0, 1), ru(-.05, .05), ru(.3, .5)]}));
const surge = halo(K.s, '#ff7a28', 1.3, 0, 0, 0, 0);
await new FontFace('tiro', 'url(/assets/fonts/tiro.ttf)').load().then(f => document.fonts.add(f));
const word = new T.Sprite(new T.SpriteMaterial({transparent: true, depthTest: false, fog: false, map: canvasTexture(1024, 512, x => {
  x.font = '300px tiro'; x.textAlign = 'center'; x.fillStyle = '#ffd592'; x.shadowColor = '#ff8a30'; x.shadowBlur = 50; x.fillText('वेगं', 512, 350);
})}));
word.scale.set(.46, .23, 1); K.s.add(word);

// Puts the kitchen in a known state; each shot then changes only what it needs.
function room(t, {face = CALM, head = [0, 0, 0], hands = {}, chat = CHAT, draft = 0, mute = 0, anger = 0, night = 0, at = BACK, milk = {}, heat = 0}) {
  y.visible = y.H.visible = true; y.face({...face, open: (face.open ?? 1) * blink(t)}); y.H.rotation.set(...head);
  K.hold(t, hands); K.hold.group.visible = true; K.ph.ui({msgs: chat, draft, mute});
  K.anger(anger); K.night(night); K.glow.intensity = .5;
  pan.position.set(...at); pan.set(t, milk); word.visible = false; crowd.forEach(b => { b.visible = false; });
  surge.position.set(at[0], at[1] + .15, at[2] - .15); surge.material.opacity = heat;
  steam.forEach(m => { const [a, p, z, v] = m.u, q = (t * v + p) % 1; m.position.set(at[0] + a + .03 * Math.sin(t * 2 + p * 9) * q, at[1] + .16 + .4 * q, at[2] + z); m.material.opacity = (milk.burnt ? .06 : .16) * Math.sin(q * Math.PI); });
}
// hands folded, phone out of them
function rest() {
  y.R(.1, .95, .25, {back: V(.3, .5, 1), aim: V(-.9, -.1, .3)}); y.L(-.1, .97, .23, {back: V(-.3, .5, 1), aim: V(.9, -.1, .3)});
  y.R.hand.visible = y.L.hand.visible = true; K.hold.group.visible = false;
}
// her own view of the phone, with the pan beyond it: the head is hidden so the camera can sit where the eyes are
function overPhone(k) { y.H.visible = false; K.glow.intensity = .12; look(eyes, .02, mix(1.66, 1.64, k), .1, .035, 1.19, .31); return eyes; }
const BEYOND = [.215, .92, .6];

const typing = (t, k) => ({face: {...FURY, grit: true, wid: 1.1}, head: [.1, 0, .04 * Math.sin(t * 5)], hands: {typing: 1}, draft: mix(.3, 1, k), anger: 1});
// The whole lost day. u 0..1 goes from the first ping, through sunset, to night with the milk burnt; the rewind runs it backwards.
const arrives = B.bubbles.map(x => (x - L.fight.a) / (L.said.a - L.fight.a));
function lostDay(t, u) {
  const side = Math.sin(t * 6), burnt = ss(.8, 1, u);
  room(t, {face: {...FURY, gy: -.2, gx: side}, head: [.05, .18 * side, 0], hands: {typing: 1}, chat: MINE, anger: 1 - .5 * burnt, night: Math.min(1, u / .9),
    milk: {level: mix(.6, 1, ss(0, .4, u)), spill: ss(.4, .75, u), burnt, flame: 1 - burnt}});
  const back = ss(0, .3, u); look(c, mix(.05, .24, back), 1.6, mix(1.65, 2.35, back), .03, mix(1.5, 1.53, back), 0);  // room to see the window
  crowd.forEach((b, i) => {
    const p = ss(0, .1, u - arrives[i]); b.visible = p > 0;
    b.position.copy(b.at); b.position.x += b.side * (1 - p) * .6; b.rotation.set(0, -b.side * .25, .06 * Math.sin(i * 3)); b.scale.setScalar(.46 * p);
  });
}

export const shots = {
  hook: () => ({s: K.s, c, f(t, k) {
    room(t, {...typing(t, k), milk: {level: .35}});
    look(c, -.05, 1.56, mix(1.5, 1.36, k), .03, 1.5, 0);
  }}),
  win: () => ({s: K.s, c, f(t, k) {
    const sent = t >= B.sent, cut = B.sent + .22, joy = ss(cut - .1, cut + .15, t);
    room(t, {chat: sent ? MINE : CHAT, draft: sent ? 0 : 1, head: [-.05 * joy, .08, .05], milk: {level: .5}, at: t < cut ? BEYOND : BACK,
      hands: {send: 1, press: Math.exp(-(((t - B.sent) / .09) ** 2))}, face: {open: .9, raise: .8, slant: .4, curve: 1.7, wid: 1.4}});
    this.c = t < cut ? overPhone(k) : c;
    if (t >= cut) look(c, .1, 1.58, mix(1.4, 1.25, k), .03, 1.5, 0);
  }}),
  fight: () => ({s: K.s, c, f(t, k) { lostDay(t, k); }}),
  alone: () => ({s: BED.s, c, f(t, k) {
    const why = ss(L.why.a - .25, L.why.a, t), y = BED.y;
    y.face({...blend({...FURY, flush: .7, gx: -.3, gy: 0}, {...TIRED, open: 1, slant: -1.3, gx: .3, gy: .3}, why), say: talk(t, 'said', 'why')});
    y.H.rotation.set(0, mix(-.2, .22, why), mix(.06, -.1, why) + .02 * Math.sin(t * 5));
    const hit = Math.exp(-(((t - L.said.b + .35) / .12) ** 2));  // fist on the quilt at "that!", then a hand to her head
    y.R(mix(.33, .17, why), mix(1.1, 1.62, why), mix(.42 - .14 * hit, .17, why), {aim: V(-.5, 1, .2), back: V(.3, 0, 1)}); y.L(-.12, 1.02, .3, {aim: V(.9, .1, .1), back: V(0, .2, 1)});
    BED.dawn(0); t < L.why.a ? look(c, 0, 1.46, mix(2.4, 2.1, k), 0, 1.4, 0) : look(c, 0, 1.5, mix(2, 1.75, k), 0, 1.46, 0);
  }}),
  cost: () => ({s: BED.s, c, f(t, k) {  // same bed, staring up; the night is already over
    const y = BED.y; y.face({...TIRED, open: .75 * blink(t), gy: .1}); y.H.rotation.set(0, .05, -.04);
    y.R(.1, 1.0, .31, {aim: V(-.9, .1, .1), back: V(0, .2, 1)}); y.L(-.12, 1.02, .3, {aim: V(.9, .1, .1), back: V(0, .2, 1)});
    BED.dawn(ss(0, .8, k)); look(c, 0, 1.5, mix(1.9, 1.45, k), 0, 1.47, 0);
  }}),
  verse: () => ({s: K.s, c, f(t, k) {
    const peace = ss(L.yogi.a + 1, L.yogi.b, t), heat = ss(L.vega.a, L.rush.b, t) * (1 - peace), milk = {level: 1 - .45 * peace, glow: .15 + .35 * heat, flame: 1 - .7 * peace};
    if (t < L.rush.a - .1) {
      room(t, {night: 1, at: FRONT, milk, heat: .3}); y.visible = false;
      word.visible = true; word.position.set(0, 1.5, .5); word.material.opacity = ss(L.vega.a + .3, L.vega.a + 1, t);
      look(c, 0, 1.5, mix(1.8, 1.65, k * 5), 0, 1.3, .62);
      return;
    }
    const shut = 1 - ss(L.yogi.a, L.yogi.a + .6, t);
    room(t, {face: {...blend({open: .8, slant: .8, curve: -.6}, CALM, peace), open: mix(.95, .08, shut)}, anger: heat, heat: .5 * heat, night: 1, milk, at: [.4, 1.21, -.82], head: [.03 * shut, .03 * shut * Math.sin(t * 14), 0]});
    rest(); K.moon.visible = false;  // it would sit behind the verse
    t < L.yogi.a - .1 ? look(c, .6, 1.6, mix(2.8, 2.65, k), 0, 1.57, 0) : look(c, .1, 1.6, mix(2.6, 2.4, k), 0, 1.58, 0);
  }}),
  rewind: () => ({s: K.s, c, f(t) {
    const u = 1 - ss(L.same.a - .1, B.rewound, t), after = ss(B.rewound, B.rewound + .5, t);
    if (u > .02) lostDay(t, u);
    else { room(t, {face: {...CALM, curve: mix(-.3, .4, after), gy: -.3}, milk: {level: .35}}); look(c, .05, 1.6, mix(1.65, 1.5, after), .03, 1.5, 0); }
  }}),
  again: () => ({s: K.s, c, f(t, k) {  // mirrors the hook
    const hit = ss(B.insult, B.insult + .25, t);
    room(t, {...typing(t, k), face: {...FURY, flush: .9 * hit, grit: hit > .5, wid: 1.1}, anger: hit, hands: {typing: ss(.4, .6, k)}, draft: ss(.4, 1, k), milk: {level: mix(.35, .75, k)}});
    look(c, -.05, 1.56, mix(1.5, 1.36, k), .03, 1.5, 0);
  }}),
  send: () => ({s: K.s, c: eyes, f(t, k) {  // the turn: thumb over Send, milk at the rim, no sound
    room(t, {draft: 1, anger: 1, at: BEYOND, milk: {level: mix(.8, 1, k)}, heat: .25 * k, hands: {send: .72 + .035 * Math.sin(t * 38), press: 0}});
    overPhone(k);
  }}),
  mute: () => ({s: K.s, c, f(t, k) {
    const cut = B.muted + .6, off = t > B.muted, low = ss(B.low, B.low + .7, t);
    if (t < cut) {
      room(t, {at: BEYOND, milk: {level: 1}, mute: off ? 2 : 1, anger: .5, hands: {send: 1, press: Math.exp(-(((t - B.muted) / .09) ** 2))}});
      this.c = overPhone(1); return;
    }
    this.c = c;
    room(t, {at: [-.1, .98, .6], milk: {level: mix(1, .74, low), flame: mix(1, .15, low)}, anger: .5 * (1 - low), head: [.12, .05, 0], face: blend({...FURY, gy: -.9, curve: -.5}, {...CALM, gy: -.7}, low)});
    rest(); y.R(.13, 1.03, .42, {aim: V(-.25, -.45, 1), back: V(0, 1, .4)});  // on the knob
    look(c, .1, 1.55, 2, 0, 1.32, 0);
  }}),
  walk: () => ({s: OUT.s, c, f(t, k) {
    const p = OUT.y, frown = ss(L.should.a - .6, L.should.a, t) * (1 - ss(L.should.b + .3, L.ginger.a, t)), smile = ss(L.ginger.a + .5, L.ginger.b, t);
    const sip = ss(L.should.b, L.should.b + .4, t) * (1 - ss(L.ginger.a - .3, L.ginger.a, t));
    p.position.y = .012 * Math.abs(Math.sin(t * 5)); p.rotation.y = .03 * Math.sin(t * 5);
    p.face({...blend(blend(CALM, {...FURY, flush: .2, gx: -.6, gy: .2}, frown), {open: .85, raise: .6, slant: -.2, curve: 1.6, wid: 1.35}, smile), say: talk(t, 'should', 'ginger') * (t < L.ginger.b - .8)});
    p.H.rotation.set(-.04 * smile - .05 * sip, .12 * frown - .1 * smile, .05 * smile);
    const w = V(mix(.14, .075, sip), mix(1.2, 1.44, sip), mix(.27, .2, sip));
    p.R(w.x, w.y, w.z, {aim: V(-.75, .35, .5), back: V(.4, .1, 1)}); p.L(-.2, .93, .12, {aim: V(0, -1, .2)});
    OUT.cup.position.set(w.x - .055, w.y + .055, w.z - .01); OUT.cup.rotation.x = -.5 * sip;
    OUT.walk(t); look(c, .1, 1.62, mix(1.95, 1.6, ss(0, .6, k)), 0, mix(1.48, 1.545, ss(.5, .75, k)), 0);
  }}),
};

export function thumb() {
  room(1, {face: {open: 1.02, raise: -.55, slant: 1.35, gy: -.12, flush: .6, grit: true}, head: [.07, 0, .05], anger: .6, draft: 1, night: 1, milk: {level: 1, spill: .6}});
  crowd.slice(0, 4).forEach((b, i) => { b.visible = true; b.position.set(b.side * .4, [1.78, 1.7, 1.52, 1.46][i], -.3); b.rotation.set(0, -b.side * .25, 0); b.scale.setScalar(.55); });
  K.moon.visible = false; look(c, 0, 1.58, 1.6, 0, 1.64, 0);
  return {s: K.s, c};
}
