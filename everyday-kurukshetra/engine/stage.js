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
// f must set everything it depends on, because shots can share a scene and stills jump around.
const R = new T.WebGLRenderer({canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true});
R.setSize(1080, 1920, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
function render({s, c}) { s.updateMatrixWorld(); R.render(s, c); return R.domElement.toDataURL('image/jpeg', .95); }

export function start({shots, thumb}) {
  const built = data.shots.map(q => { if (!shots[q.name]) throw Error(`scene.js has no shot "${q.name}"`); return {...q, ...shots[q.name]()}; });
  window.draw = t => { const q = built.findLast(q => q.a <= t); q.f(t, (t - q.a) / (q.b - q.a)); return render(q); };
  window.thumb = () => { R.setPixelRatio(2); R.setSize(1080, 1920, false); return render(thumb()); };
  window.ready = true;
}
