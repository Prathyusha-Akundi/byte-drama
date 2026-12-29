// Coloured pencil on toothed paper. A layer is painted flat on a canvas, then a shader breaks it into grain that follows the stroke direction and moves with the object.
export const W = 1080, H = 1920;
export const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const FS = `#version 300 es
precision highp float; uniform sampler2D T; uniform vec2 S; uniform mat3 I; uniform float ang, grain, seed, R; out vec4 o;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13+p.y*3.7);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
void main(){
  vec2 px=vec2(gl_FragCoord.x,S.y-gl_FragCoord.y), q=(I*vec3(px/R,1.)).xy+700.;
  vec2 w=vec2(n(q/46.+seed*3.),n(q/46.+90.+seed*3.))-.5; w+=(vec2(n(q/6.+seed*13.),n(q/6.+40.+seed*7.))-.5)*.22;
  vec2 u=px+w*4.*R; float a=0.; vec4 c=texture(T,u/S);
  for(int i=0;i<8;i++){float k=float(i)*.785;a+=texture(T,(u+vec2(cos(k),sin(k))*2.6*R)/S).a;} a=(a+c.a*2.)/10.;
  if(a<.004){o=vec4(0);return;}
  if(c.a<.02){for(int i=0;i<8;i++){float k=float(i)*.785;vec4 e=texture(T,(u+vec2(cos(k),sin(k))*2.6*R)/S);if(e.a>c.a)c=e;}}
  vec2 d=vec2(cos(ang),sin(ang)); vec2 f=vec2(dot(q,d),dot(q,vec2(-d.y,d.x)));
  float fib=n(vec2(f.x/9.,f.y/1.25))*.55+n(vec2(f.x/22.+9.,f.y/2.1))*.45, tooth=n(q/1.2)*.6+n(q/2.3+50.)*.4, k=fib*.55+tooth*.45;
  float cov=smoothstep(-.05,.3,a*1.3-k*.95), fleck=smoothstep(.56,.8,k)*grain;
  vec3 col=c.rgb/max(c.a,.001); float pat=n(q/60.)*.6+n(q/23.)*.4;
  col*=1.+(.5-k)*.34*grain+(pat-.5)*.09; col=mix(col,vec3(1.,.995,.98),fleck*.62);
  float A=clamp(cov*min(1.,c.a*1.15),0.,1.); o=vec4(clamp(col,0.,1.)*A,A);
}`;
export function makePencil(R) {
  const cv = (w, h) => Object.assign(document.createElement('canvas'), {width: w, height: h}), T = cv(W * R, H * R), g = T.getContext('2d'), G = cv(W * R, H * R);
  const gl = G.getContext('webgl2', {premultipliedAlpha: true, preserveDrawingBuffer: true}), sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
  const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, '#version 300 es\nvoid main(){vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0,1);}')); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(p); gl.useProgram(p);
  const U = k => gl.getUniformLocation(p, k); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture()); gl.bindVertexArray(gl.createVertexArray());
  for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
  // paint(g) draws in the space of matrix M; ang: stroke direction in that space
  return (out, M, paint, {ang = 1.45, grain = .8, seed = 0} = {}) => {
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, T.width, T.height);
    g.setTransform(new DOMMatrix([R, 0, 0, R, 0, 0]).multiply(M)); g.lineCap = g.lineJoin = 'round'; paint(g);
    const i = M.inverse(); gl.viewport(0, 0, G.width, G.height); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, T);
    gl.uniform2f(U('S'), G.width, G.height); gl.uniformMatrix3fv(U('I'), false, [i.a, i.b, 0, i.c, i.d, 0, i.e, i.f, 1]); gl.uniform1f(U('ang'), ang); gl.uniform1f(U('grain'), grain); gl.uniform1f(U('seed'), seed); gl.uniform1f(U('R'), R);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLES, 0, 3); out.drawImage(G, 0, 0);
  };
}
// ---- marks ----
export function curve(pts, closed = true) {   // smooth path through points
  const p = new Path2D(), n = pts.length, at = i => closed ? pts[(i + n) % n] : pts[Math.max(0, Math.min(n - 1, i))]; p.moveTo(...pts[0]);
  for (let i = 0; i < (closed ? n : n - 1); i++) { const [a, b, c, d] = [at(i - 1), at(i), at(i + 1), at(i + 2)]; p.bezierCurveTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1]); }
  if (closed) p.closePath(); return p;
}
export const fill = (g, pts, c) => { g.fillStyle = c; g.fill(pts instanceof Path2D ? pts : curve(pts)); };
export const line = (g, pts, c, w, a = 1) => { g.save(); g.globalAlpha *= a; g.strokeStyle = c; g.lineWidth = w; g.stroke(curve(pts, false)); g.restore(); };
export const atop = (g, f) => { g.save(); g.globalCompositeOperation = 'source-atop'; f(); g.restore(); };
export function soft(g, x, y, rx, ry, c, a = 1, rot = 0) {   // rubbed-in colour
  g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(rot); g.scale(rx, ry); const q = g.createRadialGradient(0, 0, 0, 0, 0, 1); q.addColorStop(0, c); q.addColorStop(.45, c + 'b0'); q.addColorStop(1, c + '00'); g.fillStyle = q; g.fillRect(-1, -1, 2, 2); g.restore();
}
export function hatch(g, [x0, y0, x1, y1], {ang = 1.45, n = 500, len = 70, w = 2, a = .22, cols, seed = 1, bend = .1}) {   // short pencil strokes over an area
  const r = rng(seed); g.save(); g.lineWidth = w * .62;
  for (let i = 0; i < n * 2.2; i++) { const x = x0 + (x1 - x0) * r(), y = y0 + (y1 - y0) * r(), t = ang + (r() - .5) * .22, l = len * (.4 + r()), dx = Math.cos(t) * l / 2, dy = Math.sin(t) * l / 2, b = (r() - .5) * bend * l; g.strokeStyle = cols[r() * cols.length | 0]; g.globalAlpha = a * (.4 + r()); g.beginPath(); g.moveTo(x - dx, y - dy); g.quadraticCurveTo(x - dy / l * b, y + dx / l * b, x + dx, y + dy); g.stroke(); }
  g.restore();
}
export function strands(g, guides, {n = 120, cols, w = 2.4, a = .6, seed = 2, spread = 8}) {   // hair combed between guide curves
  const r = rng(seed); g.save();
  for (let i = 0; i < n * 2.4; i++) { const u = r() * (guides.length - 1), k = Math.min(guides.length - 2, u | 0), f = u - k, s = r() * .25, j = (r() - .5) * spread, A = guides[k], B = guides[k + 1], m = 12, pts = [], e = .72 + r() * .3;
    const P = (G, v) => { v *= G.length - 1; const q = Math.min(G.length - 2, v | 0), z = v - q; return [G[q][0] + (G[q + 1][0] - G[q][0]) * z, G[q][1] + (G[q + 1][1] - G[q][1]) * z]; };
    for (let q = 0; q <= m; q++) { const v = Math.min(1, s + (e - s) * q / m), c = P(A, v), d = P(B, v); pts.push([c[0] + (d[0] - c[0]) * f + j * Math.sin(v * 5 + j), c[1] + (d[1] - c[1]) * f + j * .4]); }
    g.globalAlpha = a * (.35 + r() * .8); g.strokeStyle = cols[r() * cols.length | 0]; g.lineWidth = w * .62 * (.5 + r()); g.stroke(curve(pts, false)); }
  g.restore();
}
export function curl(g, x, y, ang, len, c, seed, w = 2.7, a = 1) {   // one loose looping hair
  const r = rng(seed), pts = []; let t = ang, k = (r() - .5) * .3; const turn = (r() < .5 ? -1 : 1) * (.25 + r() * .4), st = len / 15;
  for (let i = 0; i < 16; i++) { pts.push([x, y]); x += Math.cos(t) * st; y += Math.sin(t) * st; k += (turn - k) * .13; t += k; } line(g, pts, c, w, a);
}
