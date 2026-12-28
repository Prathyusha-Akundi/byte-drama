// Renderer, timings and small helpers shared by every episode.
import * as T from 'three';
export {T};

// ---------- timings from t.json; a wrong name fails instead of drawing the wrong thing
export const EP = new URLSearchParams(location.search).get('ep');
const data = await (await fetch(`${EP}/t.json`)).json();
const strict = o => new Proxy(o, {get(q, n) { if (!(n in q)) throw Error(`no timing called "${String(n)}"`); return q[n]; }});
export const L = strict(data.lines), B = strict(data.beats);

// ---------- maths
export const ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
export const mix = (a, b, k) => a + (b - a) * k;
export const V = (x, y, z) => new T.Vector3(x, y, z);
let seed = 7;
export const ru = (a, b) => { seed = seed * 16807 % 2147483647; return a + (b - a) * seed / 2147483647; };

// ---------- meshes and textures
export const M = (color, o = {}) => new T.MeshStandardMaterial({color, roughness: .78, ...o});
export function add(parent, geo, mat, x = 0, y = 0, z = 0, shadow = true) {
  const m = new T.Mesh(geo, mat);
  m.position.set(x, y, z); m.castShadow = m.receiveShadow = shadow; parent.add(m);
  return m;
}
export const tube = (points, r, seg = 18) => new T.TubeGeometry(new T.CatmullRomCurve3(points.map(p => V(...p))), seg, r, 12);
export function canvasTexture(w, h, paint) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; paint(c.getContext('2d'));
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
export const sky = stops => canvasTexture(16, 1024, x => {
  const g = x.createLinearGradient(0, 0, 0, 1024); stops.forEach(s => g.addColorStop(...s));
  x.fillStyle = g; x.fillRect(0, 0, 16, 1024);
});
const SOFT = canvasTexture(256, 256, x => {
  const g = x.createRadialGradient(128, 128, 0, 128, 128, 128);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.25, 'rgba(255,255,255,.45)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 256, 256);
});
export function halo(scene, color, size, opacity, x, y, z) {
  const s = new T.Sprite(new T.SpriteMaterial({map: SOFT, color, transparent: true, opacity, blending: T.AdditiveBlending, depthWrite: false, fog: false}));
  s.scale.setScalar(size); s.position.set(x, y, z); scene.add(s);
  return s;
}

// ---------- lights and camera
function spot(scene, color, power, from, to, shadow = false) {
  const l = new T.SpotLight(color, power, 0, .6, .9, 1.6);
  l.position.set(...from); l.target.position.set(...to); scene.add(l, l.target);
  if (shadow) { l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.bias = -.0006; l.shadow.normalBias = .02; l.shadow.radius = 5; l.shadow.camera.near = .3; l.shadow.camera.far = 30; }
  return l;
}
// Rule 9: every scene with a face uses this. Key light in front, two rims behind dark hair.
export function portrait(scene, y = 1.6) {
  const key = spot(scene, '#ffdcb8', 14, [.9, y + .9, 2.2], [0, y - .1, 0], true);
  spot(scene, '#ffb060', 22, [1.3, y + .7, -1.1], [0, y, 0]);
  spot(scene, '#7aa8ff', 22, [-1.3, y + .7, -1.1], [0, y, 0]);
  return key;
}
export const cam = (fov = 33) => new T.PerspectiveCamera(fov, 1080 / 1920, .05, 120);
export const look = (c, px, py, pz, x, y, z) => { c.position.set(px, py, pz); c.lookAt(x, y, z); };

// ---------- drawing. A shot is {s: scene, c: camera, f(t, k)}; k runs 0..1 through the shot.
// Optional: fade = [object, opacity] shows one object half gone, by blending pictures with and without it.
// inset = {s, c, x, y, r, a} shows a second scene as a memory in a steam bubble: centre and radius in pixels, a = opacity.
// f must set everything it depends on, because shots can share a scene and stills jump around.
const R = new T.WebGLRenderer({canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true});
R.setSize(1080, 1920, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
const blended = Object.assign(document.createElement('canvas'), {width: 1080, height: 1920}), pen = blended.getContext('2d');
function render({s, c, fade, inset}) {
  s.updateMatrixWorld(); R.render(s, c);
  if (inset?.r > 0 && inset.a > 0) return memory(inset);
  if (!fade) return R.domElement.toDataURL('image/jpeg', .95);
  const [who, k] = fade;
  pen.globalAlpha = 1; pen.drawImage(R.domElement, 0, 0);
  who.visible = false; R.render(s, c); who.visible = true;
  pen.globalAlpha = 1 - k; pen.drawImage(R.domElement, 0, 0);
  return blended.toDataURL('image/jpeg', .95);
}

function memory({s, c, x, y, r, a}) {
  pen.globalAlpha = 1; pen.drawImage(R.domElement, 0, 0);
  s.updateMatrixWorld(); R.render(s, c);
  pen.save(); pen.globalAlpha = a; pen.beginPath(); pen.arc(x, y, r, 0, 7); pen.clip(); pen.filter = 'sepia(.35) saturate(.9) brightness(1.08)'; pen.drawImage(R.domElement, 0, 0); pen.restore();
  pen.save(); pen.globalAlpha = .8 * a; pen.strokeStyle = '#fff6e6'; pen.lineWidth = 26; pen.filter = 'blur(12px)'; pen.beginPath(); pen.arc(x, y, r, 0, 7); pen.stroke(); pen.restore();
  return blended.toDataURL('image/jpeg', .95);
}

// A shot {back: seconds} runs the film backwards, fast, to that moment, like a tape.
function rewind({s, c}, t) {
  s.updateMatrixWorld(); R.render(s, c);
  pen.globalAlpha = 1; pen.filter = 'saturate(.55) brightness(1.08)'; pen.drawImage(R.domElement, 0, 0); pen.filter = 'none';
  for (let i = 0; i < 5; i++) {  // torn bands sliding up the picture
    const y = 1920 - (t * 2600 + i * 431) % 2000, h = 34 + 22 * i;
    pen.drawImage(R.domElement, 0, y, 1080, h, i % 2 ? 60 : -70, y, 1080, h);
    pen.fillStyle = 'rgba(255,255,255,.35)'; pen.fillRect(0, y, 1080, 5);
  }
  pen.fillStyle = '#fff4dc'; pen.shadowColor = '#000'; pen.shadowBlur = 24; pen.beginPath();
  for (const x of [368, 468]) { pen.moveTo(x, 400); pen.lineTo(x + 92, 342); pen.lineTo(x + 92, 458); }
  pen.fill(); pen.shadowBlur = 0;
  return blended.toDataURL('image/jpeg', .95);
}

export function start({shots, thumb}) {
  const built = data.shots.map(q => { if (!shots[q.name]) throw Error(`scene.js has no shot "${q.name}"`); return {...q, ...shots[q.name]()}; });
  const play = t => { const q = built.findLast(q => q.a <= t); if (q.f) q.f(t, (t - q.a) / (q.b - q.a)); return q; };
  window.draw = t => { const q = play(t); return 'back' in q ? rewind(play(mix(q.a - .05, q.back, ss(q.a, q.b, t))), t) : render(q); };
  window.thumb = () => { R.setPixelRatio(2); R.setSize(1080, 1920, false); return render(thumb()); };
  window.ready = true;
}
