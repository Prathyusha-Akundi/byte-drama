import * as T from 'three';
const J=await (await fetch('t.json')).json(),L=J.L,DUR=J.dur;
await Promise.all([new FontFace('CG','url(../../assets/fonts/cg700.ttf)').load().then(f=>document.fonts.add(f)),new FontFace('CGI','url(../../assets/fonts/cg600i.ttf)').load().then(f=>document.fonts.add(f))]);
const at=x=>L.find(l=>l.x.startsWith(x)).a, en=x=>L.find(l=>l.x.startsWith(x)).b;
const se=i=>[Math.min(...L.filter(l=>l.s==i).map(l=>l.a)),Math.max(...L.filter(l=>l.s==i).map(l=>l.b))];
const S=[0];for(let i=1;i<9;i++)S.push(se(i)[1]*.4+se(i+1)[0]*.6);S.push(DUR);window.S=S;
const R=new T.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
R.setSize(1080,1920,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.05;
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k,V=(x,y,z)=>new T.Vector3(x,y,z);
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},ru=(a,b)=>a+(b-a)*rnd();
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.78,...o});
function add(p,g,m,x=0,y=0,z=0,sh=true){const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=sh;p.add(o);return o}
function sky(st){const c=document.createElement('canvas');c.width=16;c.height=1024;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,1024);st.forEach(([o,h])=>g.addColorStop(o,h));x.fillStyle=g;x.fillRect(0,0,16,1024);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t}
function soft(col='255,255,255'){const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d'),g=x.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,`rgba(${col},1)`);g.addColorStop(.25,`rgba(${col},.45)`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.fillRect(0,0,256,256);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t}
const SOFT=soft();
function halo(p,col,s,op,x,y,z){const m=new T.Sprite(new T.SpriteMaterial({map:SOFT,color:col,opacity:op,blending:T.AdditiveBlending,depthWrite:false,fog:false}));m.scale.set(s,s,1);m.position.set(x,y,z);p.add(m);return m}
function word(txt,h=.2,font='CGI',col='#ffffff',bl=0){const c=document.createElement('canvas'),x=c.getContext('2d'),ls=txt.split('\n');x.font=`96px ${font}`;const w=Math.max(...ls.map(l=>x.measureText(l).width))+40;c.width=w;c.height=104*ls.length+30;x.font=`96px ${font}`;x.textAlign='center';x.fillStyle=col;if(bl)x.filter=`blur(${bl}px)`;ls.forEach((l,i)=>x.fillText(l,w/2,88+i*104));
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(h*w/104,h*c.height/104),new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,side:T.DoubleSide,color:'#ff9a4a',toneMapped:false}));m.renderOrder=5;return m}
const BL=15,mum=(x,h)=>word(x,h,'CGI','#ffffff',BL),MA='Mnoe rilv\nseurna voel',MB='Vei lonra hesm\nui rolne vash',MC='Osne vilu rameh\ntoi shelm nou';
// ---------- people: faceless clay figures
function lathe(P,seg=40){return new T.LatheGeometry(new T.SplineCurve(P.map(p=>new T.Vector2(...p))).getPoints(40),seg)}
function person(o={}){const g=new T.Group(),{cloth='#b8402c',skin='#a9694a',hair='#17100f',woman=true,sit=false,wide=1,trim='#e9a944'}=o;
 const mc=M(cloth),ms=M(skin,{roughness:.6}),mh=M(hair,{roughness:.55}),mt=M(trim,{roughness:.45,metalness:.25});const y0=sit?.42:0;
 const prof=sit?[[.0,.40],[.27,.42],[.26,.55],[.19,.92],[.225,1.17],[.2,1.33],[.075,1.42],[.055,1.5]]:woman?[[.0,.02],[.40,.02],[.36,.25],[.27,.62],[.175,.98],[.215,1.18],[.195,1.33],[.075,1.42],[.055,1.5]]:[[0,.42],[.27,.42],[.25,.7],[.215,.98],[.245,1.2],[.225,1.34],[.08,1.43],[.06,1.5]];
 const b=add(g,lathe(prof),mc);b.scale.set(wide,1,.74*wide);
 if(!sit&&woman){const t=add(g,new T.TorusGeometry(.392,.018,10,60),mt,0,.06,0);t.rotation.x=Math.PI/2;t.scale.set(wide,.74*wide,1)}
 if(!sit&&!woman)for(const k of[-1,1])add(g,new T.CapsuleGeometry(.075,.42,6,14),M('#cfc6b8'),k*.1,.27,0);
 const nk=add(g,new T.CylinderGeometry(.047,.06,.13,20),ms,0,1.46,0);
 const cl=add(g,new T.TorusGeometry(.064,.012,12,40),mc,0,1.437,0);cl.rotation.x=Math.PI/2;
 const H=new T.Group();H.position.set(0,1.475,0);g.add(H);const hd=add(H,new T.SphereGeometry(.128,36,28),ms,0,.12,0);hd.scale.set(.88,1.16,.98);
 const ms2=ms.clone();hd.material=ms2;const sz=(x,y)=>.125*Math.sqrt(Math.max(.02,1-(x/.1126)**2-(y/.1485)**2));
 const hr=add(H,new T.SphereGeometry(.133,40,26,0,7,0,1.42),new T.MeshStandardMaterial({color:hair,roughness:.7}),0,.13,-.012);hr.scale.set(.94,1.18,1.0);hr.rotation.x=woman?-.98:-.62;
 const ns=add(H,new T.SphereGeometry(.0165,18,14),ms2,0,.098,.128);ns.scale.set(.85,1.25,.95);
 const FM=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.35,...o}),dk=FM('#1a0f0d'),wh=FM('#f3ece4'),lipm=FM('#8a3a36',{roughness:.5});
 const eyes=[-1,1].map(k=>{const e=new T.Group();e.position.set(k*.042,.135,sz(.042,.015)-.004);e.rotation.y=k*.33;H.add(e);const w=add(e,new T.SphereGeometry(.0205,24,18),wh,0,0,0,false);w.scale.set(1,.72,.45);const p=add(e,new T.SphereGeometry(.0118,20,16),dk,0,0,.0052,false);p.scale.set(1,1.05,.5);const gl=add(e,new T.SphereGeometry(.0028,8,8),new T.MeshBasicMaterial({color:'#fff'}),.004,.005,.0112,false);
  const lash=add(e,new T.TorusGeometry(.0205,.0021,8,22,Math.PI),dk,0,0,.004,false);lash.scale.set(1,.72,1);return{e,p,gl}});
 const brow=[-1,1].map(k=>{const m=add(H,new T.CapsuleGeometry(.0036,.032,6,12),dk,k*.044,.172,0,false);m.k=k;return m});
 const mo=add(H,new T.BufferGeometry(),lipm,0,0,0,false),hole=add(H,new T.SphereGeometry(.015,20,14),FM('#2a0c0c'),0,.046,.112,false);
 const tears=[-1,1].map(()=>add(H,new T.SphereGeometry(.0052,12,10),FM('#dff0ff',{roughness:.08,transparent:true,opacity:.85,emissive:'#8ab0d0',emissiveIntensity:.35}),0,0,0,false));
 const base=new T.Color(skin);let last='';
 g.face=(f={})=>{const{open=1,raise=0,slant=0,curve=.35,gap=0,gx=0,gy=0,tear=0,flush=0,wid=1}=f;const ky=[open,raise,slant,curve,gap,gx,gy,tear,flush,wid].map(v=>v.toFixed(3)).join();if(ky==last)return;last=ky;
  eyes.forEach(o=>{o.e.scale.y=Math.max(.08,open);o.p.position.set(gx*.007,gy*.006,.0055);o.gl.position.set(gx*.007+.004,gy*.006+.005,.0115)});
  brow.forEach(m=>{const x=.044,y=.047+raise*.016;m.position.set(m.k*x,.12+y,sz(x,y)+.002);m.rotation.set(0,m.k*.35,Math.PI/2+m.k*slant*.5)});
  const P=[];for(let i=0;i<=10;i++){const u=i/5-1,x=u*.026*wid,y=-.074+curve*.012*(u*u-.4);P.push(V(x,.12+y,sz(x,y)+.0015))}mo.geometry.dispose();mo.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(P),24,.0036,8);mo.visible=gap<.12;hole.visible=!mo.visible;hole.scale.set(.75+.1*gap,Math.max(.1,gap),.35);
  tears.forEach((m,i)=>{m.visible=tear>.02&&i==1||tear>.35;const q=Math.max(0,tear-(i?0:.3)),x=(i?1:-1)*.05,y=-.07*q;m.position.set(x,.12+y,sz(x,y)+.001);m.scale.set(1,1.5,.7)});
  ms2.color.copy(base).lerp(new T.Color('#b8443a'),flush*.55)};g.face({});
 const hs=o.hs||{len:.4,wave:.5};{const NA=96,NV=40,hg=new T.BufferGeometry(),ps=new Float32Array((NA+1)*(NV+1)*3),ix=[];for(let i=0;i<NV;i++)for(let j=0;j<NA;j++){const a=i*(NA+1)+j;ix.push(a,a+NA+1,a+1,a+1,a+NA+1,a+NA+2)}hg.setAttribute('position',new T.BufferAttribute(ps,3));hg.setIndex(ix);
  const hm=add(H,hg,new T.MeshStandardMaterial({color:hair,roughness:.62,side:T.DoubleSide}));hm.frustumCulled=false;hm.visible=woman;
  g.hair=(t=0,w=0)=>{for(let i=0;i<=NV;i++){const v=i/NV,y=.288-Math.pow(v,1.15)*(.288+hs.len*.9),fall=Math.max(0,.02-y),half=y>.17?mix(2.5,3.14,ss(.17,.262,y)):y>.06?mix(2.02,2.5,ss(.06,.17,y)):mix(1.35,2.02,ss(-.3,.06,y));
    const e=y>.12?Math.sqrt(Math.max(.0005,1-((y-.12)/.1685)**2)):1,tp=1-.35*ss(.75,1,v);for(let j=0;j<=NA;j++){const a=(j/NA*2-1)*half,st=(.0042*Math.sin(j*2.35)+.003*Math.sin(j*5.1+y*9))*Math.min(1,e*1.3),wv=hs.wave*.012*Math.sin(y*38+j*.35)*Math.min(1,fall*6);
     const R0=(.137*e+st)*(1+fall*.35)*(fall>0?tp:1);const x=Math.sin(a)*R0*.97+wv+w*fall*(.35+.22*Math.sin(t*2.7+j*.13-y*7)),z=-Math.cos(a)*R0*1.08-Math.min(.115,fall*.95)-.004+w*fall*(-.35+.2*Math.sin(t*3.3-y*9+j*.2));const n=(i*(NA+1)+j)*3;ps[n]=x;ps[n+1]=y+w*fall*(.35+.12*Math.sin(t*3+j*.1))+.02*ss(.85,1,v)*Math.sin(j*1.9);ps[n+2]=z}}hg.attributes.position.needsUpdate=true;hg.computeVertexNormals()};g.hair(0,0);if(woman)for(const k of[-1,1])for(let q=0;q<4;q++){const L=hs.len*(.78+.07*q),a=q*.013,P=[V(k*(.1-a*.3),.2-a,.052-a),V(k*(.119+a*.2),.1,.05-a),V(k*(.122+a*.5),-.02,.045-a*.6),V(k*(.125-a*.5+.008*hs.wave),-.13,.158-a*.3),V(k*(.118-a-.01*hs.wave),-.13-L*.35,.203-a*.2),V(k*(.112-a*.8+.012*hs.wave),-.13-L*.7,.2-a*.2)],tg=new T.TubeGeometry(new T.CatmullRomCurve3(P),40,.0125,8),p=tg.attributes.position,cv=new T.CatmullRomCurve3(P);for(let i=0;i<=40;i++){const ct=cv.getPointAt(i/40),m=.35+.75*Math.sin(Math.PI*Math.min(1,.12+i/40*.86));for(let n=0;n<=8;n++){const z=i*9+n;p.setXYZ(z,ct.x+(p.getX(z)-ct.x)*m,ct.y+(p.getY(z)-ct.y)*m,ct.z+(p.getZ(z)-ct.z)*m)}}tg.computeVertexNormals();add(H,tg,hm.material)}}
 const arm=k=>{const u=add(g,new T.CylinderGeometry(.05,.042,1,14),mc),f=add(g,new T.CylinderGeometry(.036,.028,1,14),ms),e=add(g,new T.SphereGeometry(.044,14,12),mc),h=add(g,new T.SphereGeometry(.042,14,12),ms),s=add(g,new T.SphereGeometry(.053,16,12),mc);
  const seg=(m,a,b)=>{m.position.copy(a).lerp(b,.5);m.scale.y=a.distanceTo(b);m.quaternion.setFromUnitVectors(V(0,1,0),b.clone().sub(a).normalize())};
  return(x,y,z,out=.12)=>{const A=V(k*.2*wide,1.3,0),B=V(x,y,z);let d=B.clone().sub(A);const l=.56;if(d.length()>l*.99)B.copy(A).addScaledVector(d.normalize(),l*.99);d=B.clone().sub(A);const D=d.length(),hh=Math.sqrt(Math.max(0,.0784-D*D/4));const pole=V(k*out*4,-1,-.35);pole.addScaledVector(d.clone().normalize(),-pole.dot(d.clone().normalize())).normalize();const E=A.clone().lerp(B,.5).addScaledVector(pole,hh);
   s.position.copy(A);e.position.copy(E);h.position.copy(B);seg(u,A,E);seg(f,E,B)}};
 g.R=arm(1);g.L=arm(-1);g.H=H;g.R(.27,.8,.05);g.L(-.27,.8,.05);
 if(woman&&!sit||o.scarf){const pg=new T.PlaneGeometry(.2,1.25,4,24);const m=add(g,pg,M(trim,{side:T.DoubleSide,roughness:.6}));g.scarf=(t,w)=>{const p=pg.attributes.position;for(let i=0;i<=24;i++)for(let j=0;j<=4;j++){const v=i/24,n=i*5+j,x=(j/4-.5)*(.15+.13*v);p.setXYZ(n,-.13+x-w*.1*v+(.02+w*.13)*Math.sin(t*2.6-v*6)*v,1.36-v*(1.05-.5*w)+w*.1*Math.sin(t*3.1-v*6+x*4)*v,-.13-v*(.1+w*.95)+(.05+w*.16)*Math.sin(t*4-v*8+x*5)*v)}p.needsUpdate=true;pg.computeVertexNormals()};g.scarf(0,0)}
 return g}
const YOU={cloth:'#8c2c2b',trim:'#f0b04c',hair:'#1c1110',skin:'#b57a58',hs:{len:.52,wave:1}},THEM={cloth:'#14777a',trim:'#9fd8cf',skin:'#b98262',hair:'#3a2018',hs:{len:.34,wave:.25}};
function spot(s,col,i,x,y,z,tx,ty,tz,ang=.6,pen=.7,sh=true,sz=1024){const l=new T.SpotLight(col,i,0,ang,pen,1.6);l.position.set(x,y,z);l.target.position.set(tx,ty,tz);s.add(l,l.target);if(sh){l.castShadow=true;l.shadow.mapSize.set(sz,sz);l.shadow.bias=-.0006;l.shadow.normalBias=.02;l.shadow.radius=5;l.shadow.camera.near=.3;l.shadow.camera.far=30}return l}
function cam(f=34){return new T.PerspectiveCamera(f,1080/1920,.05,120)}
function look(c,px,py,pz,x,y,z){c.position.set(px,py,pz);c.lookAt(x,y,z)}
const flick=t=>1+.05*Math.sin(t*9)+.04*Math.sin(t*13.7);
const shots=[];
// ---------- dining room (shots 1,2)
function room(){const s=new T.Scene();s.background=new T.Color('#0b0709');s.fog=new T.Fog('#0b0709',6,13);s.add(new T.HemisphereLight('#9a90b0','#5a362a',1.7));
 const lamp=spot(s,'#ffcf9c',30,0,3.1,.2,0,.6,0,1.0,.8);
 add(s,new T.PlaneGeometry(20,20),M('#2b1a16'),0,0,0).rotation.x=-Math.PI/2;add(s,new T.PlaneGeometry(20,8),M('#4a2a2a'),0,4,-3.4);
 const wd=M('#6a3b22',{roughness:.45});const tb=add(s,new T.CylinderGeometry(.5,.5,.05,64),wd,0,.78,0);tb.scale.z=1.0;add(s,new T.CylinderGeometry(.08,.2,.76,24),wd,0,.38,0);
 const br=M('#d79a45',{metalness:.75,roughness:.3});
 for(const x of[-.26,.26]){add(s,new T.CylinderGeometry(.15,.13,.025,40),br,x,.82,.06);for(let i=0;i<3;i++)add(s,new T.SphereGeometry(.045,18,12),M(['#e8dcc0','#b5541f','#5f7a2c'][i]),x+Math.cos(i*2.1)*.09,.845,.06+Math.sin(i*2.1)*.09).scale.y=.55}
 add(s,new T.CylinderGeometry(.05,.07,.14,24),br,0,.87,-.25);
 const sh=add(s,new T.ConeGeometry(.3,.24,40,1,true),M('#c47a3a',{side:T.DoubleSide,emissive:'#ff8a30',emissiveIntensity:.8}),0,2.42,0,false);add(s,new T.CylinderGeometry(.008,.008,2,6),M('#111'),0,3.5,0,false);halo(s,'#ffb060',1.5,.55,0,2.32,0);
 const y=person({...YOU,sit:true,scarf:true});y.position.set(.64,0,-.02);y.rotation.y=-Math.PI/2+.2;s.add(y);
 const r=person({...THEM,sit:true});r.position.set(-.64,0,-.02);r.rotation.y=Math.PI/2-.2;s.add(r);
 for(const p of[y,r])add(s,new T.CylinderGeometry(.22,.2,.42,28),wd,p.position.x,.21,p.position.z);
 // the others, who hear nothing
 for(const[x,z,c,w,ro]of[[-.52,-1.75,'#6b6256',true,.7],[.02,-1.95,'#5c5560',false,-.6],[.56,-1.7,'#6a5a50',true,-.8]]){const p=person({cloth:c,trim:c,skin:'#8a5f48',woman:w,sit:true});p.position.set(x,0,z);p.rotation.y=ro;p.H.rotation.y=ro*.5;s.add(p)}
 const cup=new T.Group();add(cup,new T.CylinderGeometry(.04,.03,.08,20),M('#e9ddc8',{roughness:.35}));s.add(cup);
 return{s,y,r,lamp,cup}}
{const {s,y,r,lamp,cup}=room(),c=cam(36),w1=mum(MA,.17),w2=mum(MB,.17);s.add(w1,w2);cup.position.set(.4,.86,.24);const heat=new T.PointLight('#ff4a1c',0,2.4,1.6);heat.position.set(.62,1.5,.55);s.add(heat);
 const q=at('And the moment'),nt=at('But you do'),key=spot(s,'#ffdcb8',0,-.5,2.3,2.6,.62,1.55,0,.3,.9,false);
 const oth=s.children.filter(o=>o.H&&o!==y&&o!==r);
 shots.push({s,c,f(t){const z=ss(1.1,3.0,t)*(t<q-.12?1:0),wide=t>=q-.12,push=ss(3,q,t)*.12;lamp.intensity=30*flick(t)*(1-.35*z);key.intensity=11*z;
  if(!wide){c.fov=mix(36,31,z);look(c,mix(-.05,-.17+push*.5,z),mix(1.5,1.62,z),mix(5.3,1.42-push,z),mix(0,.6,z),mix(1.0,1.505,z),mix(0,-.02,z))}else{c.fov=36;const p=ss(q-.12,S[1]+.3,t);look(c,mix(-.05,.12,p),1.5,mix(5.2,4.85,p),0,1.0,0)}c.updateProjectionMatrix();
  const talk=t<1.9;r.H.rotation.set(.03+(talk?.04*Math.sin(t*8):0),.12,.07*Math.sin(t*1.3));r.R(.12,1.02+(talk?.05*Math.sin(t*4.5):0),.38);r.L(-.14,.86,.4);r.face({curve:.9,wid:1.15,raise:.35,open:.85,gap:talk?.3+.3*Math.abs(Math.sin(t*9)):0});
  const sh=ss(1.7,2.1,t)*(1-ss(3.2,4.0,t)),hu=ss(3.3,4.1,t)*(1-ss(nt+.1,nt+.8,t)),an=ss(nt+.15,nt+.9,t),bk=[2.95,4.75].some(b=>Math.abs(t-b)<.07)?.1:1,rest=1-Math.min(1,sh+hu+an),re=ss(q+.15,q+.9,t);
  y.face({open:bk*(rest+1.38*sh+.78*hu+.74*an),raise:1.25*sh+.55*hu-.55*an,slant:-.15*sh-1.05*hu+1.15*an,curve:.3*rest-.2*sh-1.5*hu-1.15*an,gap:Math.max(sh>.25?.75*sh:0,re>.3?.35+.3*Math.abs(Math.sin(t*10)):0),gx:-.5*sh+.2*hu-.7*an,gy:-.75*hu,tear:ss(4.0,5.6,t)*(1-ss(nt+.4,nt+.9,t)),flush:an,wid:1-.15*an});
  y.H.rotation.set(-.07*sh+.1*hu+.03*an-.1*re,.42*z,-.06*hu);y.position.x=.64-.07*re;y.rotation.z=.05*re;y.R(.16,mix(.86,1.28,re),mix(.38,.42,re)+.03*re*Math.sin(t*10));y.L(-.14,mix(.86,1.1,re),.4);y.hair(t,0);heat.intensity=(1.1*an*(1-re)+4*re)*flick(t*2);
  [[w1,.25,1.86],[w2,1.0,1.7]].forEach(([w,t0,yy],i)=>{const p=ss(t0,t0+2.2,t);w.position.set(mix(-.4,.24-.02*i,p),mix(1.56,yy,Math.sin(p*1.57)),mix(.3,.12,p));w.scale.setScalar(mix(.4,1,Math.min(1,p*2.2))*mix(1,.42,z));w.material.opacity=wide?0:.95*ss(t0,t0+.3,t)*(1-ss(2.9+i*.3,3.7+i*.3,t))});
  oth.forEach((p,i)=>{const kk=ss(q+.5+i*.2,q+1.1+i*.2,t);p.rotation.y=[.7,-.6,-.8][i]*(1-kk)+[.35,.3,.05][i]*kk;p.H.rotation.set(.28*(1-kk),[.35,-.3,-.4][i]*(1-kk)+[.25,.15,0][i]*kk,0);p.face({raise:.9*kk,open:.8+.3*kk,curve:.2-.5*kk})})}})}
{const {s,y,r,lamp,cup}=room(),c=cam(33),ws=[MA,MB,MC].map(x=>mum(x,.085));s.add(...ws);
 const a=at('They need'),n=at('Not a reply');
 shots.push({s,c,f(t){lamp.intensity=30*flick(t);const k=ss(S[1],S[2],t);look(c,mix(-1.35,-1.05,k),1.55,mix(3.75,3.4,k),mix(.24,.32,k),1.1,0);
  r.H.rotation.y=.1;r.R(.12,.95,.38);r.L(-.14,.86,.4);
  const up=ss(n-.4,n+.7,t)*(1-ss(n+2.4,n+3.2,t));r.visible=false;y.face({open:.86-.5*up*ss(n+1.0,n+1.6,t),curve:.35,gx:-.2});y.hair(t,0);y.H.rotation.set(-.05*up,ss(n+1.7,n+2.7,t)*.75,0);y.R(.1,mix(.9,1.42,up),mix(.36,.24,up));y.L(-.14,.86,.38);y.updateMatrixWorld(true);
  cup.position.copy(y.localToWorld(V(mix(.1,.09,up),mix(.92,1.46,up),mix(.42,.29,up))));
  ws.forEach((w,i)=>{const t0=a+.1+i*.55,fall=n-.2+i*.45,p=ss(t0,t0+1.2,t),q=Math.max(0,t-fall);w.position.set(mix(-.28,-.1,p)+i*.03,Math.max(.83+i*.01,1.72-i*.2-1.6*q*q),.3);w.rotation.set(-Math.min(1.5,q*2.2),-.45,(i-1)*.1*Math.min(1,q*2));w.material.color.set('#ff8f45').lerp(new T.Color('#4a4444'),ss(fall-.4,fall+.3,t));w.material.opacity=ss(t0,t0+.3,t)*(1-ss(fall+1.0,fall+1.8,t))})}})}
// ---------- 3 tolerating
{const s=new T.Scene(),c=cam(34);s.background=new T.Color('#0a0a10');s.fog=new T.Fog('#0a0a10',5,11);s.add(new T.HemisphereLight('#7a86a8','#2a2024',1.2));spot(s,'#c9d4ff',38,.6,4.4,2.2,0,.6,0,.5,.9);spot(s,'#ff7a3a',10,-2.5,1.8,-2,0,1,0,.7,1,false);
 add(s,new T.PlaneGeometry(30,30),M('#23232e'),0,0,0).rotation.x=-Math.PI/2;const y=person({...YOU,sit:true,scarf:true});s.add(y);add(s,new T.CylinderGeometry(.24,.22,.42,28),M('#3a2a26'),0,.21,0);
 const D=[["Mnoe rilv seurna voel",0,.70,.36,.012],["Vei lonra hesm ui rolne",.04,.89,.36,-.02],["Osne vilu rameh toi sh",-.03,1.08,.36,.018],["Lurn esa movei hanl",.03,1.27,.36,-.014]];
 const sl=D.map(([x,px,py,pz,ro])=>{const g=new T.Group();add(g,new T.BoxGeometry(1.02,.185,.24),M('#5a4a4c',{roughness:.9}));const w=mum(x,.1);const mx=.94/w.geometry.parameters.width;if(mx<1)w.scale.setScalar(mx);w.material.color.set('#ffc79a');w.position.z=.124;g.add(w);s.add(g);g.u=[px,py,pz,ro];return g});
 const a=at('Tolerating');
 shots.push({s,c,f(t){const k=ss(S[2],S[3],t);look(c,mix(.35,-.1,k),1.35,mix(5.2,4.8,k),0,.86,0);let w=0;sl.forEach((g,i)=>{const t0=a-.1+i*.62,q=Math.max(0,t-t0+.5),[px,py,pz,ro]=g.u;const yy=Math.max(py,4.2-6*q*q*1.9);g.visible=t>t0-.5;g.position.set(px,yy,pz);g.rotation.z=ro;w+=ss(t0,t0+.3,t)});
  y.face({open:.8-.05*w,raise:.4,slant:-.25*w,curve:-.35*w,gy:-.22*w});y.H.rotation.set(.1+.05*w,0,0);y.position.y=-.02*w;y.rotation.x=.035*w;y.R(.4,.68,.36);y.L(-.4,.68,.36)}})}
// ---------- 4 the door
{const s=new T.Scene(),c=cam(36);s.background=new T.Color('#0f1a2c');s.fog=new T.Fog('#131f33',5,16);s.add(new T.HemisphereLight('#8a7a78','#3a2018',.6));const wm=spot(s,'#ffd0a0',36,1.6,3.2,3.2,-.1,1,0,.75,.8);spot(s,'#7fa4ff',60,-.5,3.5,-5,0,.6,1,.55,.6,true);
 add(s,new T.PlaneGeometry(30,30),M('#4a2d22',{roughness:.6}),0,0,0).rotation.x=-Math.PI/2;const wl=M('#8a5140');add(s,new T.BoxGeometry(4,5,.14),wl,-2.62,2.5,0);add(s,new T.BoxGeometry(4,5,.14),wl,2.62,2.5,0);add(s,new T.BoxGeometry(1.3,2.8,.14),wl,0,3.68,0);
 const fr=M('#3c2115',{roughness:.5});for(const x of[-.65,.65])add(s,new T.BoxGeometry(.09,2.32,.2),fr,x,1.15,0);add(s,new T.BoxGeometry(1.39,.1,.2),fr,0,2.32,0);
 const dr=new T.Group();dr.position.set(-.6,0,.02);s.add(dr);const dm=M('#7a3f1f',{roughness:.5});add(dr,new T.BoxGeometry(1.19,2.26,.06),dm,.6,1.14,0);for(const yy of[.62,1.62])for(const xx of[.33,.87])add(dr,new T.BoxGeometry(.4,.78,.03),M('#8f4d28',{roughness:.5}),xx,yy,.035);const br=M('#e8b050',{metalness:.8,roughness:.25});add(dr,new T.SphereGeometry(.04,18,14),br,1.1,1.1,.07);
 // marigold toran
 for(let i=0;i<15;i++){const u=i/14;add(s,new T.SphereGeometry(.052,12,10),M(i%2?'#ff9a1f':'#f2c230',{emissive:'#7a3500',emissiveIntensity:.35}),mix(-.7,.7,u),2.34-Math.sin(u*Math.PI*3)**2*.12,.14)}
 const r=person(THEM);r.position.set(.02,0,-1.5);s.add(r);const y=person(YOU);y.position.set(.52,0,.75);s.add(y);const w=mum(MC,.13);s.add(w);const a=at('Ignoring is');
 shots.push({s,c,f(t){const k=ss(S[3],S[4],t),d=ss(a+.45,a+1.75,t);look(c,mix(-.35,-.15,k),1.5,mix(6.2,5.7,k),.05,1.1,0);dr.rotation.y=-1.75*(1-d);y.rotation.y=mix(Math.PI+.35,Math.PI+.1,d)+ss(a+1.9,a+2.9,t)*2.5;const g=1-ss(a+1.8,a+2.3,t);
  y.L(mix(-.27,-.2,g),mix(.8,1.12,g),mix(.05,.5,g));y.scarf(t,.1);r.R(.2,1.1+.05*Math.sin(t*5),.35);r.face({curve:.9,raise:.3,gap:.25+.25*Math.abs(Math.sin(t*8))});y.hair(t,.05);y.face({curve:.4});w.position.set(-.02,1.98,-1.2+.35*ss(a,a+1.5,t));w.material.opacity=ss(S[3],S[3]+.4,t)*(1-ss(a+1.3,a+1.6,t))}})}
// ---------- 5 lotus, rain, still water
{const s=new T.Scene(),c=cam(34);s.background=sky([[0,'#0a1026'],[.45,'#1d2748'],[.6,'#5b4358'],[.66,'#2a2c48'],[1,'#0a1020']]);s.fog=new T.Fog('#2b2c48',7,22);s.add(new T.HemisphereLight('#8f9ad0','#3a2a3a',1.0));spot(s,'#ffd9a8',46,1.5,4,3.2,0,.3,0,.5,.8);spot(s,'#8fa8ff',30,-2,3,-4,0,.4,0,.6,1,false);
 const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(.2,.16,.2,.5,0,.8);sh.bezierCurveTo(-.2,.5,-.2,.16,0,0);const pg=new T.ShapeGeometry(sh,14);{const p=pg.attributes.position;}
 const pet=()=>{const n=10,m=14,v=[],id=[],col=[];for(let i=0;i<=m;i++)for(let j=0;j<=n;j++){const u=i/m,w=Math.sin(Math.PI*Math.pow(u,.8))*.17*(1-.12*u)+.012*(1-u),x=(j/n*2-1);v.push(x*w,u*.8,.55*x*x*w-.25*Math.sin(u*1.7)*.35);const q=new T.Color('#ffd9d2').lerp(new T.Color('#e0507c'),u**1.6);col.push(q.r,q.g,q.b)}for(let i=0;i<m;i++)for(let j=0;j<n;j++){const a=i*(n+1)+j;id.push(a,a+1,a+n+1,a+1,a+n+2,a+n+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('color',new T.Float32BufferAttribute(col,3));g.setIndex(id);g.computeVertexNormals();return g};
 const PG=pet(),pm=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.55,emissive:'#5a1830',emissiveIntensity:.35});
 const mk=()=>{const g=new T.Group();g.P=[];[[7,.28,.78],[9,.62,.9],[11,1.0,1.0],[12,1.32,1.02]].forEach(([n,op,sc],k)=>{for(let i=0;i<n;i++){const a=new T.Group();a.rotation.y=(i+k*.5)/n*6.283;const m=add(a,PG,pm,0,0,.03+k*.018);m.scale.setScalar(sc);m.op=op;g.P.push(m);g.add(a)}});add(g,new T.SphereGeometry(.09,20,14),M('#ffcf4a',{emissive:'#ff9a20',emissiveIntensity:1.1}),0,.1,0);
  for(const[x,z,r]of[[-.85,.35,.52],[.9,-.25,.6],[.35,1.0,.42]]){const l=add(g,new T.CircleGeometry(r,40,.3,5.9),M('#2c6a46',{side:T.DoubleSide,roughness:.4}),x,-.045,z);l.rotation.x=-Math.PI/2;l.rotation.z=x*3}return g};
 const A=mk(),B=mk();A.position.y=.08;B.position.y=-.08;B.scale.y=-1;s.add(A,B);const wt=add(s,new T.PlaneGeometry(60,60),new T.MeshStandardMaterial({color:'#101c38',transparent:true,opacity:.74,roughness:.6,metalness:.1}),0,0,0,false);wt.rotation.x=-Math.PI/2;
 const gl=halo(s,'#ffb46a',2.6,.4,0,.45,.0);const N=300,dg=new T.BufferGeometry(),dp=new Float32Array(N*6),dd=[...Array(N)].map(()=>[ru(-4,4),ru(-6,2.6),rnd(),ru(.8,1.2)]);dg.setAttribute('position',new T.BufferAttribute(dp,3));s.add(new T.LineSegments(dg,new T.LineBasicMaterial({color:'#aebcf0',transparent:true,opacity:.42})));
 const RG=new T.RingGeometry(.93,1,56),rs=[...Array(38)].map((_,i)=>{const m=add(s,RG,new T.MeshBasicMaterial({color:i<3?'#ffc88a':'#9fb2ea',transparent:true,depthWrite:false}),0,.004,0,false);m.rotation.x=-Math.PI/2;m.u=[ru(-3,3),ru(-5,2.4),rnd(),ru(.8,1.3)];return m});
 shots.push({s,c,f(t){const u=t-S[4],k=u/(S[5]-S[4]);look(c,mix(-.5,.35,k),mix(1.75,1.5,k),mix(6.3,5.4,k),0,.62,0);const o=ss(-.4,3.8,u);for(const g of[A,B])g.P.forEach(m=>{m.rotation.x=m.op*mix(.45,1,o)});gl.material.opacity=.2+.3*o;
  dd.forEach(([x,z,p,v],i)=>{const y=6-((p+t*1.5*v)%1)*6;if(Math.hypot(x,z)<.75&&y<1.2){dp.fill(-9,i*6,i*6+6);return}dp.set([x,y,z,x-.012,y+.2,z],i*6)});dg.attributes.position.needsUpdate=true;
  rs.forEach((m,i)=>{const[x,z,p,v]=m.u;if(i<3){const q=(t*.2+i/3)%1;m.position.set(0,.005,0);m.scale.setScalar(.7+2.4*q);m.material.opacity=.5*(1-q)}else{const q=(p+t*v)%1;m.position.set(x,.004,z);m.scale.setScalar(.03+.24*q);m.material.opacity=.5*(1-q)}})}})}
// ---------- 6 don't spoil yours / theirs
{const s=new T.Scene(),c=cam(35);s.background=new T.Color('#0d0a14');s.fog=new T.Fog('#0d0a14',6,13);s.add(new T.HemisphereLight('#8a80b0','#3a2622',1.0));const l1=spot(s,'#ffd0a0',55,.75,4.8,1.0,.62,0,0,.24,.6),l2=spot(s,'#9db8f0',46,-.75,4.8,1.0,-.68,0,0,.24,.6);add(s,new T.PlaneGeometry(30,30),M('#3a2c30'),0,0,0).rotation.x=-Math.PI/2;
 const y=person(YOU),r=person(THEM);y.position.set(.5,0,0);r.position.set(-.54,0,-.1);r.rotation.y=1.15;s.add(y,r);const w=mum(MA,.15);s.add(w);const a=at("So don't let"),b=at("And don't spoil");
 const PM=[M('#ff9a1f',{side:T.DoubleSide,emissive:'#a04400',emissiveIntensity:.6}),M('#ffc63a',{side:T.DoubleSide,emissive:'#a05a00',emissiveIntensity:.6})],pgm=new T.CircleGeometry(.032,8),ps=[...Array(130)].map((_,i)=>{const m=add(s,pgm,PM[i%2]);m.u=[ru(-.55,.55),ru(-.14,.16),ru(0,6),ru(.6,1.2),ru(0,.35)];return m});
 shots.push({s,c,f(t){const k=(t-S[5])/(S[6]-S[5]);look(c,mix(.2,-.05,k),1.5,mix(5.9,5.5,k),0,.95,0);const g=ss(a+.9,a+1.5,t),u=ss(a+.2,a+1.0,t)*(1-ss(b,b+.8,t));y.rotation.y=mix(-1.05,.12,ss(b-.1,b+.9,t));y.R(mix(.27,.12,u),mix(.8,1.3,u),mix(.05,.46,u));y.scarf(t,.08);y.hair(t,.05);y.face({open:.9,curve:.6*g+.1});r.face({curve:.5,raise:.2});r.H.rotation.x=.05;
  const px=mix(-.42,.0,ss(S[5],a+1,t));w.position.set(px,1.92,.45);w.material.opacity=(1-g);w.scale.setScalar(.9);
  ps.forEach(m=>{const[x,yy,ph,v,d]=m.u,q=t-(a+1.0+d);m.visible=q>0;if(q>0){const Y=Math.max(.012,1.92+yy-.62*v*q);m.position.set(px+x*(1+.15*q)+.07*Math.sin(ph+q*3),Y,.45+.1*Math.cos(ph+q*2));Y>.02?m.rotation.set(ph+q*3,ph+q*2,0):m.rotation.set(-Math.PI/2,0,ph)}})}})}
// ---------- 7 circles
{const s=new T.Scene(),c=cam(36);s.background=new T.Color('#0b0912');s.fog=new T.Fog('#0b0912',11,19);s.add(new T.HemisphereLight('#8a84b0','#3a2622',1.0));spot(s,'#ffd6a8',130,1,7.5,2,0,0,0,.34,.8);const lr=spot(s,'#9db4ee',40,-1.5,5,-1,-.6,0,-1.2,.3,.9,false);add(s,new T.PlaneGeometry(40,40),M('#2a2130'),0,0,0).rotation.x=-Math.PI/2;
 const rg=[1.25,2.35,3.5].map((r,i)=>{const m=add(s,new T.TorusGeometry(r,.02,8,120),new T.MeshBasicMaterial({color:['#ffb04a','#c07048','#6a5068'][i],toneMapped:false}),0,.02,0,false);m.rotation.x=Math.PI/2;return m});const fl=add(s,new T.CircleGeometry(1.23,72),new T.MeshBasicMaterial({color:'#ff9a40',transparent:true,opacity:.13,depthWrite:false}),0,.012,0,false);fl.rotation.x=-Math.PI/2;
 const y=person(YOU);y.position.z=.1;s.add(y);[['#b08a4a',true,.86,.35],['#8d86a0',false,-.82,.5]].forEach(([cl,w,x,z])=>{const p=person({cloth:cl,trim:'#e8c070',woman:w,skin:'#9a664a'});p.position.set(x,0,z);p.rotation.y=-Math.sign(x)*1.1;p.scale.setScalar(.96);s.add(p)});const r=person(THEM);s.add(r);
 const ob=['plans','problems','news'].map(x=>{const g=new T.Group();add(g,new T.SphereGeometry(.075,20,16),new T.MeshBasicMaterial({color:'#ffdf9a',toneMapped:false}),0,0,0,false);halo(g,'#ffb050',.7,.6,0,0,0);const w=word(x,.24,'CG');w.material.color.set('#fff0d0');w.position.y=.26;w.material.depthTest=false;g.add(w);s.add(g);g.w=w;return g});
 const h=at('How'),a=at('Fewer'),b=at('Shorter'),d=at('And your');
 shots.push({s,c,f(t){const k=ss(S[6],S[7],t);look(c,mix(.9,-.5,k),mix(5.2,5.8,k),mix(8.6,8.9,k),0,.35,-.55);const m=[ss(h+1.2,h+2.5,t),ss(a,a+1.0,t),ss(b,b+1.0,t),ss(d+2.6,d+4.4,t)];const q=.85+m[0]*.95+m[1]*.55+m[2]*.65+m[3]*1.4,an=mix(1.85,1.72,k);r.position.set(Math.cos(an)*q,0,-Math.sin(an)*q);r.rotation.y=-.3+m[3]*2.6;r.position.y=.012*Math.abs(Math.sin(q*9));y.face({curve:.7});r.face({curve:-.2,raise:.3});lr.target.position.copy(r.position);lr.position.set(r.position.x-.6,5,r.position.z+1);lr.intensity=70*(1-.85*m[3]);
  rg.forEach((g,i)=>{const t0=[h+1.6,b+.3,d+2.9][i],p=t>t0?Math.exp(-(t-t0)*2.2):0;g.scale.set(1+.02*p,1+.02*p,1+3*p)});fl.material.opacity=.12+.12*ss(h+2,h+3,t);
  ob.forEach((g,i)=>{const o=ss(d+.45+i*.62,d+.9+i*.62,t),A=[-2.5,1.571,-.64][i]+.12*Math.sin(t*.8+i);g.visible=o>0;g.position.set([-.62,0,.62][i],2.1+[0,.5,0][i]+.05*Math.sin(t*2+i),.3);g.scale.setScalar(o)})}})}
// ---------- 8 audience
function sun(s,x,y,z,r){add(s,new T.CircleGeometry(r,64),new T.MeshBasicMaterial({color:'#fff0c8',fog:false,toneMapped:false}),x,y,z,false);return halo(s,'#ffa850',r*6,.4,x,y,z+.1)}
{const s=new T.Scene(),c=cam(38);s.background=sky([[0,'#1c1838'],[.3,'#6a3a54'],[.5,'#e88a4a'],[.6,'#ffc878'],[1,'#3a1a22']]);s.fog=new T.Fog('#b8603c',12,40);s.add(new T.HemisphereLight('#ffc8a0','#2a1420',.8));const bk=new T.DirectionalLight('#ffc070',3.2);bk.position.set(0,6,-12);s.add(bk);add(s,new T.PlaneGeometry(60,60),M('#2a161c'),0,-.6,0).rotation.x=-Math.PI/2;
 for(let i=0;i<16;i++){const st=add(s,new T.BoxGeometry(1.7,.2,.5),M('#7a3e34'),0,-.35+i*.2,-1.8-i*.5);const e=add(s,new T.BoxGeometry(1.7,.018,.02),new T.MeshBasicMaterial({color:'#ffcf80',toneMapped:false}),0,-.245+i*.2,-1.54-i*.5,false)}sun(s,0,5.3,-24,2.7);
 const ds=M('#171018'),bl=M('#4d5a70');let kk=0;const him=[];for(let rw=0;rw<3;rw++)for(let i=0;i<7;i++){const x=(i-3)*.62+(rw%2)*.31,z=2.6-rw*1.05,me=rw==1&&i==2;add(s,new T.BoxGeometry(.5,.72,.07),M('#3a141c'),x,-.1-.0*rw,z+.2);const p=person(me?{...THEM,sit:true}:{cloth:['#2c2530','#33262a','#262a33'][(i+rw)%3],trim:'#222',skin:'#4a342e',woman:(i*3+rw)%2==0,sit:true});p.position.set(x,-.62,z);p.rotation.y=Math.PI;p.R(.13,.72,.34);p.L(-.13,.72,.34);s.add(p);if(me)him.push(p)}
 const hl=spot(s,'#a8c0ff',22,-1.2,4,3.4,him[0].position.x,.7,him[0].position.z,.16,.8,false);const y=person(YOU);s.add(y);const a=at('Slowly'),b=at('Watching');
 shots.push({s,c,f(t){const u=t-S[7],k=u/(S[8]-S[7]);look(c,mix(-.45,.1,k),mix(2.0,2.35,k),mix(8.6,7.6,k),0,mix(1.2,1.6,k),-3);const n=2+u*1.35,i=Math.floor(n),fr=n-i,st=i+ss(.15,.85,fr);y.position.set(0,-.25+Math.min(st,15)*.2,-1.8-st*.5);y.rotation.y=Math.PI+.08*Math.sin(n*Math.PI);y.rotation.z=.03*Math.sin(n*Math.PI);const q=.22*Math.sin(n*Math.PI);y.R(.26,.82,q);y.L(-.26,.82,-q);y.scarf(t,.5);y.hair(t,.35);him[0].H.rotation.x=-.18*k;hl.intensity=26*ss(a+1.2,a+2.4,t)}})}
// ---------- 9 not looking back
{const s=new T.Scene(),c=cam(32);s.background=sky([[0,'#2c3a6a'],[.3,'#7d5a78'],[.5,'#c9785a'],[.62,'#e8a868'],[.7,'#b87058'],[1,'#5a2c38']]);s.fog=new T.Fog('#c07858',10,42);s.add(new T.HemisphereLight('#e8c0b8','#5a3040',.75));const bk=new T.DirectionalLight('#ffc080',2.0);bk.position.set(3,4,-10);s.add(bk);const fl=new T.DirectionalLight('#ffb8a0',1.5);fl.position.set(-3,3,6);s.add(fl);
 const hill=(z,h,c0,q)=>{const g=new T.PlaneGeometry(60,16,120,24);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),zz=p.getZ(i);p.setY(i,h*Math.exp(-zz*zz/14)*(1+.4*Math.sin(x*.45+q)+.25*Math.sin(x*1.1+q*2)))}g.computeVertexNormals();return add(s,g,M(c0),0,-.9,z,false)};hill(-13,1.5,'#a86a68',1);hill(-22,3.0,'#c08878',3);const gd=add(s,new T.PlaneGeometry(60,24),M('#4a2a2c'),0,0,2,false);gd.rotation.x=-Math.PI/2;const pt=add(s,new T.PlaneGeometry(1.5,40),M('#9a6248'),0,.006,-4,false);pt.rotation.x=-Math.PI/2;
 const sn=sun(s,.35,3.0,-30,2.5);const y=person(YOU);s.add(y);const PM=[M('#ff9a1f',{side:T.DoubleSide}),M('#ffd04a',{side:T.DoubleSide})],ps=[...Array(60)].map((_,i)=>{const m=add(s,new T.CircleGeometry(.028,8),PM[i%2],0,0,0,false);m.u=[ru(-1.8,1.8),ru(0,3.4),ru(-3,2.5),ru(0,6)];return m});
 shots.push({s,c,f(t){const u=t-S[8];const n=u*1.7,z=-u*.42;y.position.set(0,.018*Math.abs(Math.sin(n*Math.PI)),z);y.rotation.y=Math.PI+.06*Math.sin(n*Math.PI);const q=.24*Math.sin(n*Math.PI);y.R(.26,.82,q);y.L(-.26,.82,-q);y.scarf(t,.85);y.hair(t,.75);look(c,mix(-.9,-.35,ss(0,6,u)),1.25,mix(4.3,5.0,ss(0,6,u)),.02,1.12,z);
  ps.forEach(m=>{const[a,b,d,e]=m.u;m.position.set(((a+u*.35+1.8)%3.6)-1.8+.1*Math.sin(e+t*2),((b-u*.16+34)%3.4),d+z);m.rotation.set(e+t*2,e+t*1.3,0)})}})}
window.shots=shots;
window.draw=(i,t)=>{const h=shots[i];h.f(t);h.s.updateMatrixWorld();R.render(h.s,h.c);return R.domElement.toDataURL('image/jpeg',.95)};

{const s=new T.Scene();s.background=sky([[0,'#1a1240'],[.45,'#3a1c5c'],[.75,'#1c1038'],[1,'#0a0618']]);s.add(new T.HemisphereLight('#a8a0e0','#402040',1.1));
 const c=cam(30);spot(s,'#ffe4c8',26,.5,2.6,3.0,.12,1.5,0,.6,.9,true,2048);spot(s,'#ff3a20',34,2.6,1.7,.6,.12,1.5,0,.6,.9,false);spot(s,'#5ae0ff',40,-2.6,2.2,-1.2,-.3,1.5,-.2,.7,.9,false);spot(s,'#cfe8ff',9,-1.2,1.9,2.4,-.3,1.55,-.3,.35,.9,false);
 halo(s,'#ff5a30',3.2,.55,.1,1.62,-1.4);
 const y=person({...YOU,cloth:'#c22a22'}),r=person({...THEM,cloth:'#0f8f92'});y.position.set(.095,0,.06);y.rotation.y=-.12;y.scarf(0,0);y.children.forEach(o=>{if(o.geometry&&o.geometry.type=='PlaneGeometry')o.visible=false});r.position.set(-.235,.05,-.34);r.rotation.y=.62;r.rotation.z=-.06;s.add(y,r);
 y.face({open:.86,raise:-.45,slant:1.1,curve:-1.5,gx:-.05,gy:.05,tear:0,flush:.8,wid:1.05});y.H.rotation.set(.04,.02,.03);
 r.face({open:.72,raise:.7,slant:.35,curve:1.7,wid:1.35,gx:.7,gy:-.1});r.H.rotation.set(.05,.15,-.1);
 y.hair(0,0);r.hair(0,0);
 window.thumb=()=>{look(c,.0,1.6,1.72,-.005,1.665,0);R.setPixelRatio(2);R.setSize(1080,1920,false);s.updateMatrixWorld();R.render(s,c);return R.domElement.toDataURL('image/jpeg',.97)}}
window.ready=true;
