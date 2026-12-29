// People. Units are "s" = half a head width. Figure origin = centre of the head.
const SK={a:'#d9a87c',b:'#c98f63',c:'#e2b48a',d:'#b87d54'},HR='#54433d',GREY='#b9b3ae';
const CAST={
 divya:{name:'Divya',skin:SK.b,hair:'lowbun',hc:HR,top:'#6fb0ad',gar:'kurta',sh:1.25,glasses:1,ear:1,bindi:1},
 husband:{name:'Husband',skin:SK.b,hair:'short',hc:HR,top:'#b9b2a4',gar:'tee',sh:1.5,stubble:1},
 ishaan:{name:'Ishaan',skin:SK.b,hair:'messy',hc:HR,top:'#a9c77c',gar:'stripe',sh:.95,kid:1},
 sameer:{name:'Sameer',skin:SK.a,hair:'curly',hc:HR,top:'#8c9f66',gar:'hoodie',sh:1.45,stubble:1},
 vicky:{name:'Vicky',skin:SK.a,hair:'quiff',hc:HR,top:'#e58fa6',gar:'hawaii',sh:1.5,shades:1},
 meera:{name:'Meera',skin:SK.c,hair:'braid',hc:HR,top:'#a07bb0',gar:'dupatta',sh:1.22,ear:1,bindi:1,dup:'#dcc3e2'},
 anu:{name:'Anu',skin:SK.c,hair:'pigtails',hc:HR,top:'#f3ca55',gar:'frock',sh:.85,kid:1},
 uncle:{name:'Uncle',skin:SK.b,hair:'bald',hc:GREY,top:'#93bfd8',gar:'waistcoat',sh:1.95,mous:1,glasses:1,vest:'#8a5a5a'},
 nikita:{name:'Nikita',skin:SK.d,hair:'bob',hc:HR,top:'#7484c0',gar:'shirt',sh:1.2,ear:1},
 aunty:{name:'Aunty',skin:SK.a,hair:'greybun',hc:GREY,top:'#c76a92',gar:'sari',sh:1.5,glasses:1,ear:1,bindi:2,blouse:'#8f4a72'},
 cousin:{name:'Cousin',skin:SK.d,hair:'quiff',hc:HR,top:'#d8b46a',gar:'tee',sh:1.4,stubble:1},
 kavita:{name:'Kavita',skin:SK.a,hair:'long',hc:HR,top:'#4f9a72',gar:'dress',sh:1.18,ear:2},
 arjun:{name:'Arjun',skin:SK.b,hair:'side',hc:HR,top:'#b3a4dc',gar:'shirt',sh:1.5,beard:1},
 boss:{name:'Boss',skin:SK.a,hair:'side',hc:GREY,top:'#dfe6ee',gar:'shirt',sh:1.6,glasses:1},
 tanvi:{name:'Tanvi',skin:SK.c,hair:'topbun',hc:HR,top:'#9cc3e6',gar:'bigtee',sh:1.25},
 isha:{name:'Isha',skin:SK.a,hair:'long',hc:HR,top:'#9cc77f',gar:'tee',sh:1.18}
};
let PSEED=0;
function person(id,o){const R0=R,ps=[...id].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7);seed(ps);drawPerson(id,o,ps);R=R0}
function drawPerson(id,o,ps){
 const p={...CAST[id],...(o.over||{})},{x,y,s}=o,kid=p.kid,sh=p.sh,lw=clamp(s/15,1.8,4),tilt=o.tilt||0,[lx,ly]=o.look||[0,0],flip=o.flip?-1:1;
 const ct=Math.cos(tilt),st=Math.sin(tilt);
 const Hd=(u,v)=>{const a=u*s*flip,b=(v-.9)*s;return[x+a*ct-b*st,y+.9*s+a*st+b*ct]}; // head pivots at the chin
 const hd=P=>P.map(q=>Hd(q[0],q[1]));
 const lean=o.lean||0,B=(u,v)=>[x+(u*flip+lean*(v-1.3)*.18)*s,y+v*s],bd=P=>P.map(q=>B(q[0],q[1]));
 const hair=(P,q={})=>obj(P,{fill:p.hc,w:lw,dx:s*.05,dy:s*.04,a:.95,...q});
 const neckY=kid?1.0:1.12,shY=kid?1.45:1.72;
 const hip=kid?3.6:5.1,wst=kid?2.9:4,arms=['L','R'].filter(k=>o.arms&&o.arms[k]).map(k=>({k,...o.arms[k]}));
 const full=o.only!=='arms';if(full){
 // hair behind
 if(p.hair==='long')hair(hd([[-.95,-.5],[-1.22,.4],[-1.3,1.5],[-1.12,2.45],[-.5,2.6],[.5,2.6],[1.12,2.45],[1.3,1.5],[1.22,.4],[.95,-.5],[0,-1.1]]));
 if(p.hair==='bob')hair(hd([[-1,-.5],[-1.25,.3],[-1.3,1.05],[-.8,1.2],[.8,1.2],[1.3,1.05],[1.25,.3],[1,-.5],[0,-1.2]]));
 if(p.hair==='topbun'){hair(hd(ell(.12,-1.5,.52,.44)));pen(hd([[-.1,-1.6],[.15,-1.45],[.3,-1.65]]),{w:lw*.7})}
 if(p.hair==='greybun')hair(hd(ell(.75,-.95,.5,.46)));
 if(p.hair==='lowbun')hair(hd(ell(.95,.75,.46,.42)));
 if(p.hair==='pigtails')for(const k of[-1,1])hair(hd([[k*.9,-.35],[k*1.45,-.35],[k*1.7,.25],[k*1.5,.95],[k*1.2,.6],[k*1.05,.1]]));
 arms.filter(a=>a.back).forEach(drawArm);
 // legs
  if(o.legs){const f=o.legs,ft=f.ft??(kid?6.3:9.6),lg=(k,q)=>{const a=B(k*.42*sh,hip-.3),b=[x+(q[0]*flip)*s,y+ft*s],w=.42*s*(kid?.85:1);
   if(p.gar==='frock'||p.gar==='dress')limb([a,[lerp(a[0],b[0],.5),lerp(a[1],b[1],.5)],b],w*.75,w*.5,p.skin);else limb([a,[lerp(a[0],b[0],.5),lerp(a[1],b[1],.5)],b],w*1.1,w*.85,f.col||'#8b94a6');
   obj([[b[0]-w*.7,b[1]-w*.5],[b[0]+w*.7,b[1]-w*.5],[b[0]+w*(.9+(q[1]||0)),b[1]+w*.35],[b[0]-w*(.9-(q[1]||0)),b[1]+w*.35]],{fill:f.shoe||'#8a6a55',w:lw})};
  if(p.gar!=='sari')for(const[k,q]of[[-1,f.L||[-.6,0]],[1,f.R||[.6,0]]])lg(k,q)}
 // neck
 obj(bd([[-.38,.7],[-.4,neckY+.5],[0,neckY+.75],[.4,neckY+.5],[.38,.7]]),{fill:p.skin,w:lw,line:false,dx:s*.06});
 line(B(-.4,.85),B(-.45,neckY+.42),{w:lw});line(B(.4,.85),B(.45,neckY+.42),{w:lw});
 // torso
 const end=o.cut??(p.gar==='kurta'||p.gar==='dupatta'||p.gar==='waistcoat'?hip+1.9:p.gar==='dress'?hip+2:p.gar==='frock'?hip+.9:p.gar==='sari'?9.3:hip),fl=({kurta:.3,dupatta:.3,dress:.75,frock:.85,sari:.55,waistcoat:.15,bigtee:.2})[p.gar]||0,w0=p.gar==='dress'||p.gar==='sari'?.82:.95;
 const T=bd([[-.5,neckY+.32],[-sh*.86,shY-.12],[-sh,shY+.35],[-sh*w0,wst-.6],[-sh*w0,wst],[-sh*(w0+fl*.55),lerp(wst,end,.6)],[-sh*(w0+fl),end],[0,end+.12],[sh*(w0+fl),end],[sh*(w0+fl*.55),lerp(wst,end,.6)],[sh*w0,wst],[sh*w0,wst-.6],[sh,shY+.35],[sh*.86,shY-.12],[.5,neckY+.32],[0,neckY+.62]]);
 const Q=obj(T,{fill:p.gar==='sari'?p.blouse:p.top,w:lw*1.05,dx:s*.14,dy:s*.09,shade:bd([[sh*.45,shY],[sh*1.4,shY],[sh*2,end+.2],[sh*.75,end+.2]])});
 const g=(P,q)=>pen(bd(P),{w:lw*.8,...q}),cl=(P,c,q={})=>blob(bd(P),c,{clip:Q,dx:s*.1,dy:s*.06,...q});
 if(p.gar==='kurta'){g([[0,neckY+.6],[.02,neckY+1.9]]);for(const v of[1.95,2.3,2.65])pen(ell(...B(.13,v),s*.05),{w:lw*.6,closed:true});g([[-sh*(w0+fl)*.95,end-.35],[0,end-.22],[sh*(w0+fl)*.95,end-.35]],{w:lw*.6})}
 if(p.gar==='stripe')for(let v=1.9;v<end;v+=.55)cl([[-2,v],[2,v],[2,v+.25],[-2,v+.25]],'#7f9f55');
 if(p.gar==='hoodie'){g([[-.75,neckY+.2],[-.55,neckY+.85],[0,neckY+1.05],[.55,neckY+.85],[.75,neckY+.2]],{w:lw});g([[-.2,neckY+1],[-.24,neckY+1.9]]);g([[.2,neckY+1],[.22,neckY+1.75]]);if(end>4)g([[-.8,end-.2],[-.6,end-1.2],[.6,end-1.2],[.8,end-.2]])}
 if(p.gar==='hawaii')for(const[a,b]of[[-.8,2.3],[.7,2.1],[-.2,3],[.9,3.3],[-.9,3.6],[.3,4.1]])for(let k=0;k<5;k++){const t=k*TAU/5;cl(ell(a+Math.cos(t)*.16,b+Math.sin(t)*.16,.11,.11),'#f6e3a0',{over:true,amp:.6})}
 if(p.gar==='shirt'||p.gar==='waistcoat'){g([[-.5,neckY+.3],[-.62,neckY+.75],[-.1,neckY+.72]]);g([[.5,neckY+.3],[.62,neckY+.75],[.1,neckY+.72]]);g([[0,neckY+.7],[0,Math.min(end,hip+.6)]],{w:lw*.6});for(let v=2.3;v<Math.min(end,hip);v+=.6)ink(ell(...B(.1,v),s*.045))}
 if(p.gar==='waistcoat'){const b=Math.min(end,hip+.35);for(const k of[-1,1]){cl([[k*.5,neckY+.4],[k*sh*1.1,shY-.3],[k*sh*1.1,b],[k*.12,b],[k*.12,3]],p.vest,{a:1,over:true});g([[k*.5,neckY+.4],[k*.12,3],[k*.12,b],[k*sh*.93,b]])}}
 if(p.gar==='dupatta'){const D=bd([[-sh*.95,shY+.1],[-.55,neckY+.3],[0,neckY+1.25],[.55,neckY+.3],[sh*.95,shY+.1],[sh*.8,shY+.75],[0,neckY+2.05],[-sh*.8,shY+.75]]);obj(D,{fill:p.dup,w:lw*.9});g([[-.8,shY+.35],[0,neckY+1.6],[.8,shY+.35]],{w:lw*.5})}
 if(p.gar==='sari'){const D=[[-sh*.95,shY-.1],[-sh*.3,neckY+.35],[sh*1.3,wst-.1],[sh*1.6,end+.2],[-sh*1.6,end+.2],[-sh*1.05,wst-.2],[-sh*.2,wst-.6]];cl(D,p.top,{over:true,a:1});g([[-sh*.3,neckY+.35],[.3,2.9],[sh*.95,wst-.1]]);g([[-sh*.92,shY],[-.5,2.9],[-sh*.1,wst-.6],[-sh*.8,wst-.2]]);g([[-sh*.42,neckY+.6],[.15,2.95],[sh*.9,wst+.15]],{w:lw*.5});if(end>6)for(const k of[-.4,-.1,.2,.5])g([[k,wst+.3],[k*1.6,end-.1]],{w:lw*.5})}
 if(p.gar==='dress'){g([[-sh*.8,wst],[0,wst+.12],[sh*.8,wst]]);if(end>5)for(const k of[-.6,0,.6])g([[k,wst+.3],[k*1.7,end-.2]],{w:lw*.5});g([[-.5,neckY+.32],[0,neckY+1],[.5,neckY+.32]])}
 if(p.gar==='frock'){g([[-sh*.9,wst-.3],[0,wst-.2],[sh*.9,wst-.3]]);for(const k of[-.5,0,.5])g([[k,wst],[k*1.8,end-.1]],{w:lw*.5})}
 arms.filter(a=>!a.back&&a.under).forEach(drawArm);
 head();}else for(const n in{});
 arms.filter(a=>!a.back&&!a.under).forEach(drawArm);
 function limb(P,wa,wb,col,open,sh0){const c=spline([P[0],[lerp(P[0][0],P[1][0],.55),lerp(P[0][1],P[1][1],.55)],P[1],[lerp(P[1][0],P[2][0],.45),lerp(P[1][1],P[2][1],.45)],P[2]],s*.08),n=c.length;let A=[],Z=[];
  c.forEach((q,i)=>{const a=c[Math.max(0,i-1)],b=c[Math.min(n-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1];const l=Math.hypot(dx,dy)||1,w=lerp(wa,wb,i/(n-1));const ok=e=>c.every((m,z)=>Math.abs(z-i)<3||Math.hypot(e[0]-m[0],e[1]-m[1])>w*.96),e1=[q[0]-dy/l*w,q[1]+dx/l*w],e2=[q[0]+dy/l*w,q[1]-dx/l*w];if(ok(e1))A.push(e1);if(ok(e2))Z.push(e2)});
  const F=A.concat(Z.slice().reverse()),cap=sh0?ell(P[0][0],P[0][1],wa,wa):null;occL(F);if(cap)occL(cap);blob(F,col,{dx:s*.06,dy:s*.05,over:true,a:1});if(cap)blob(cap,col,{dx:s*.05,dy:s*.04,over:true,a:1});
  const eA=A[A.length-1],eZ=Z[Z.length-1];
  if(sh0){const out=sh0*(A[0][0]-Z[0][0])>0?A:Z,inn=out===A?Z:A,a1=Math.atan2(out[0][1]-P[0][1],out[0][0]-P[0][0]),up=-Math.PI/2-sh0*.35;let d=up-a1;while(d>Math.PI)d-=TAU;while(d<-Math.PI)d+=TAU;const arc=[];for(let q=8;q>0;q--)arc.push([P[0][0]+Math.cos(a1+d*q/8)*wa,P[0][1]+Math.sin(a1+d*q/8)*wa]);
   pen(arc.concat(out),{w:lw,ta:.06,tb:.02});pen(inn.slice(Math.floor(inn.length*.3)),{w:lw,ta:.2,tb:.02})}
  else{pen(A,{w:lw,ta:.03,tb:.03});pen(Z,{w:lw,ta:.03,tb:.03})}
  if(!open)pen([eA,eZ],{w:lw*.8,ta:.02,tb:.02})}
 function drawArm(a){seed(ps+(a.k==='L'?11:23));const k=a.k==='L'?-1:1,L1=(kid?1.15:1.75)*s*(a.len||1),L2=(kid?1.05:1.6)*s*(a.len||1),S0=B(k*(sh-.2),shY+.28);let t=a.at?a.at:[x+a.to[0]*s*flip,y+a.to[1]*s];
  let dx=t[0]-S0[0],dy=t[1]-S0[1],d=Math.hypot(dx,dy);const m=(L1+L2)*.985;if(d>m){t=[S0[0]+dx/d*m,S0[1]+dy/d*m];dx=t[0]-S0[0];dy=t[1]-S0[1];d=m}
  const ca=clamp((L1*L1+d*d-L2*L2)/(2*L1*d),-1,1),base=Math.atan2(dy,dx),opt=[1,-1].map(g=>{const q=base+Math.acos(ca)*g;return[S0[0]+Math.cos(q)*L1,S0[1]+Math.sin(q)*L1]}),sc=e=>k*flip*(e[0]-S0[0])+.9*(e[1]-S0[1]),E=a.force?opt[a.force>0?0:1]:sc(opt[0])>sc(opt[1])?opt[0]:opt[1];
  const w=(kid?.27:.36)*s,short=['tee','stripe','hawaii','bigtee','frock','dress','sari'].includes(p.gar),fa=Math.atan2(t[1]-E[1],t[0]-E[0]),wr=[t[0],t[1]];
  hand(wr,a.ha??fa,a.hand||'rest',a.th||1);
  if(short){limb([S0,E,wr],w*.88,w*.55,p.skin,true);const u=p.gar==='bigtee'?.95:p.gar==='dress'?.42:.68,m2=[lerp(S0[0],E[0],u),lerp(S0[1],E[1],u)];limb([S0,[lerp(S0[0],m2[0],.5),lerp(S0[1],m2[1],.5)],m2],w*1.1,w*1.25,p.gar==='sari'?p.blouse:p.top,false,k*flip)}
  else{const c=[lerp(E[0],wr[0],.84),lerp(E[1],wr[1],.84)];limb([E,[lerp(E[0],wr[0],.7),lerp(E[1],wr[1],.7)],wr],w*.6,w*.52,p.skin,true);limb([S0,E,c],w*1.1,w*.86,p.top,false,k*flip)}}
 function hand(q,a,kind,th){if(kind==='none')return;const z=s*(kid?.5:.68),c=Math.cos(a),n=Math.sin(a),H=(u,v)=>[q[0]+(u*c-v*th*n)*z,q[1]+(u*n+v*th*c)*z],hp=P=>P.map(e=>H(e[0],e[1])),ob=(P)=>obj(hp(P),{fill:p.skin,w:lw*.9,dx:s*.06,dy:s*.04}),f=(A,q={})=>pen(hp(A),{w:lw*.65,...q});
  if(kind==='open'||kind==='stop'){const F=[[-.36,-.42,.86],[-.12,-.14,1.02],[.12,.14,.98],[.34,.4,.78]];for(const[v0,v1,l]of F)ob([[.35,v0-.13],[.4+l*.72,v1-.12],[.52+l*.72,v1],[.4+l*.72,v1+.12],[.35,v0+.13]]);ob([[.05,-.4],[.2,-.72],[.55,-.98],[.68,-.84],[.5,-.5],[.35,-.3]]);const P=hp([[-.1,-.36],[.3,-.48],[.62,-.4],[.66,.4],[.3,.48],[-.1,.36]]),Q=spline(P,2,true);occ(Q);blob(Q,p.skin,{dx:s*.06,dy:s*.04});f([[-.1,.36],[.3,.48],[.6,.42]],{w:lw*.9});f([[-.05,-.4],[.12,-.5]],{w:lw*.9});f([[.2,-.3],[.35,0],[.25,.28]],{w:lw*.5})}
  else if(kind==='point'){ob([[.4,-.42],[1.35,-.32],[1.42,-.2],[1.32,-.1],[.5,-.1]]);ob([[-.1,-.36],[.45,-.45],[.78,-.2],[.75,.3],[.4,.46],[-.1,.36]]);f([[.45,-.1],[.7,-.05]]);f([[.45,.13],[.72,.15]])}
  else if(kind==='hold'){ob([[-.1,-.34],[.3,-.48],[.72,-.44],[.95,-.15],[.9,.2],[.6,.42],[-.1,.34]]);for(const v of[-.2,.02,.22])f([[.5,v],[.9,v-.02]]);f([[.15,-.4],[.45,-.25],[.6,-.32]])}
  else{ob([[-.1,-.32],[.4,-.42],[.95,-.3],[1.18,-.05],[1,.2],[.5,.38],[-.1,.32]]);f([[.6,-.1],[1.1,-.06]]);f([[.55,.1],[1,.13]]);f([[.1,-.36],[.45,-.12],[.7,-.2]])}}
 function head(){seed(ps+5);const kd=kid?.08:0,F=hd([[0,-1.12],[.6,-.98],[.96,-.45],[.97,.12],[.86,.56+kd],[.5,.98],[0,1.16-kd],[-.5,.98],[-.86,.56+kd],[-.97,.12],[-.96,-.45],[-.6,-.98]]);
  if(p.hair!=='long'&&p.hair!=='bob')for(const k of[-1,1])obj(hd(ell(k*.98-lx*.1,.16,.17,.25)),{fill:p.skin,w:lw*.9,dx:s*.05});
  obj(F,{fill:p.skin,w:lw*1.1,dx:s*.1,dy:s*.07});
  const fx=lx*.24,fy=ly*.15,X=u=>u+fx,Y=v=>v+fy,fp=(P,q={})=>pen(P.map(e=>Hd(X(e[0]),Y(e[1]))),{w:lw*.95,wob:.4,...q});
  seed(ps+9);if(o.blush!==false)for(const k of[-1,1])blob(hd(ell(X(k*.56),Y(.52),.2,.13)),'#e79a83',{a:.36,dx:0,dy:0,amp:.6,clip:spline(F,3,true)});
  if(p.beard){const Bd=hd([[-.93,.15],[-.84,.62],[-.48,1.02],[0,1.2],[.48,1.02],[.84,.62],[.93,.15],[.72,.4],[.42,.5+fy],[.0,.46+fy],[-.42,.5+fy],[-.72,.4]]);blob(spline(Bd,2.5,true),p.hc,{a:.85,dx:1,dy:1});blob(hd(ell(X(0),Y(.74),.3,.13)),p.skin,{over:true,a:1,dx:0,dy:0,amp:.3})}
  if(p.stubble)for(let i=0;i<20;i++){const a=.6+rnd(0,Math.PI-1.2),r=rnd(.86,1.04);ink(hd(ell(Math.cos(a)*r*.82,.12+Math.sin(a)*r*.93,.018,.018,0,0,TAU,6)))}
  // eyes
  const ey=o.eyes||'open',er=kid?1.18:1;
  if(!p.shades)for(const k of[-1,1]){const u=k*.38,v=.12;
   if(ey==='closed')fp([[u-.17,v],[u,v+.08],[u+.17,v]]);else if(ey==='happy')fp([[u-.17,v+.06],[u,v-.08],[u+.17,v+.06]]);
   else{ink(ell(...Hd(X(u+lx*.05),Y(v+ly*.04)),s*.082*er*(ey==='wide'?1.1:1),s*(ey==='tired'?.085:.118)*er*(ey==='wide'?1.15:1),tilt));fp([[u-k*.17,v-(ey==='tired'?.06:.12)],[u,v-(ey==='tired'?.1:.2)],[u+k*.2,v-(ey==='tired'?.02:.09)]],{w:lw*.8});if(ey==='tired')fp([[u-.14,v+.24],[u,v+.28],[u+.14,v+.24]],{w:lw*.5,p:.7})}}
  const br={up:[-.36,-.42,-.36],flat:[-.27,-.29,-.27],worried:[-.42,-.34,-.24],angry:[-.2,-.3,-.34],calm:[-.3,-.36,-.29]}[o.brow||'calm'];
  for(const k of[-1,1])fp([[k*.2,br[0]],[k*.38,br[1]],[k*.6,br[2]]],{w:lw*(p.gar==='sari'||p.sh<1.3?1.1:1.6),tb:.4});
  fp([[.03+lx*.06,.22],[.1+lx*.12,.42],[-.03+lx*.06,.46]],{w:lw*.8});
  seed(ps+77);const m=o.mouth||'smile',my=.72;
  if(p.mous){obj(hd([[X(0),Y(.54)],[X(.3),Y(.52)],[X(.62),Y(.7)],[X(.3),Y(.74)],[X(0),Y(.68)],[X(-.3),Y(.74)],[X(-.62),Y(.7)],[X(-.3),Y(.52)]]),{fill:'#d9d4cd',w:lw*.8,dx:2,dy:1})}
  const mm=p.mous?.12:0;
  if(m==='smile')fp([[-.26,my+mm],[0,my+.12+mm],[.28,my-.02+mm]]);
  if(m==='forced'){const P=[[-.36,my-.06],[0,my-.02],[.36,my-.06],[.28,my+.15],[0,my+.2],[-.28,my+.15]].map(e=>Hd(X(e[0]),Y(e[1])));obj(P,{fill:C.white,over:true,w:lw*.85,dx:0,dy:0});fp([[-.31,my+.05],[0,my+.09],[.31,my+.05]],{w:lw*.5})}
  if(m==='grin'){const P=[[-.36,my-.06+mm],[0,my+mm],[.36,my-.06+mm],[.22,my+.22+mm],[0,my+.3+mm],[-.22,my+.22+mm]].map(e=>Hd(X(e[0]),Y(e[1])));obj(P,{fill:'#a8524a',w:lw*.85,dx:1,dy:1})}
  if(m==='flat')fp([[-.2,my+.03],[0,my+.04],[.22,my+.02]]);
  if(m==='small')fp([[-.13,my+.02],[0,my+.08],[.15,my]]);
  if(m==='sad')fp([[-.2,my+.1],[0,my+.02],[.2,my+.1]]);
  if(m==='talk')obj([[-.17,my],[.02,my-.05],[.18,my],[.1,my+.16],[-.08,my+.16]].map(e=>Hd(X(e[0]),Y(e[1]))),{fill:'#a8524a',w:lw*.8,dx:1,dy:1});
  if(p.bindi)ink(hd(ell(X(0),Y(-.32),p.bindi>1?.085:.055)));
  // hair in front
  seed(ps+41);const bk=l=>hd(l);
  const strands=L=>L.forEach(P=>pen(bk(P),{w:lw*.55,p:.8}));
  if(['lowbun','long','braid','topbun','greybun','pigtails'].includes(p.hair)){const pt=({long:.35,pigtails:0,topbun:-.1,braid:.05,lowbun:-.25,greybun:0})[p.hair],lo=p.hair==='long'?.62:.1;
   hair(bk([[0,-1.24],[.66,-1.12],[1.06,-.5],[1.06,lo],[.92,lo-.05],[.8,-.38],[pt+.25,-.72],[pt,-.86],[pt-.25,-.7],[-.8,-.38],[-.92,lo-.05],[-1.06,lo],[-1.06,-.5],[-.66,-1.12]]));
   strands([[[pt+.02,-1.2],[pt,-.88]],[[pt+.2,-1.05],[.75,-.62],[.98,-.1]],[[pt-.2,-1.05],[-.75,-.62],[-.98,-.1]]])}
  if(p.hair==='braid'){for(let i=0;i<6;i++)hair(bk(ell(-1.02+i*.04,.75+i*.42,.27-.012*i,.27)),{w:lw*.8});obj(bk(ell(-.8,3.3,.13,.2)),{fill:C.mustard,w:lw*.7})}
  if(p.hair==='pigtails')for(const k of[-1,1])obj(bk(ell(k*1.02,-.3,.15,.15)),{fill:'#e58fa6',w:lw*.7});
  if(p.hair==='bob'){hair(bk([[0,-1.26],[.7,-1.12],[1.1,-.45],[1.16,.5],[1.05,1.0],[.86,.6],[.84,-.2],[.5,-.52],[-.84,-.3],[-.86,.6],[-1.05,1.0],[-1.16,.5],[-1.1,-.45],[-.7,-1.12]]));strands([[[.45,-1.1],[.2,-.75],[-.6,-.42]],[[.55,-1.05],[.9,-.5],[1,.3]],[[-.7,-.95],[-1,-.3],[-1,.4]]])}
  if(p.hair==='short'||p.hair==='side'||p.hair==='quiff'){const q=p.hair==='quiff'?.32:p.hair==='side'?.16:.05;hair(bk([[-1.02,.02],[-1.1,-.6],[-.78,-1.16-q*.4],[-.1,-1.3-q],[.62,-1.2-q],[1.1,-.68],[1.02,.02],[.9,-.42],[.58,-.7],[-.25,-.62-q*.3],[-.74,-.6],[-.9,-.4]]));strands([[[-.5,-.72],[0,-1.05],[.6,-1.1-q*.5]],[[-.1,-.72],[.35,-.95],[.8,-.88]]])}
  if(p.hair==='messy'){hair(bk([[-1.02,.0],[-1.16,-.6],[-.95,-1.05],[-.72,-1.32],[-.4,-1.18],[-.05,-1.48],[.25,-1.2],[.65,-1.36],[.8,-1.02],[1.14,-.72],[1.02,0],[.86,-.42],[.5,-.52],[.3,-.72],[.05,-.48],[-.2,-.7],[-.5,-.45],[-.85,-.4]]))}
  if(p.hair==='curly'){const P=[];for(let i=0;i<=11;i++){const a=Math.PI*(1.02+i/11*.96)-.0,b=a+.13;P.push([Math.cos(a)*1.12,Math.sin(a)*1.22-.08],[Math.cos(b)*1.3,Math.sin(b)*1.42-.08])}P.pop();P.push([1.05,.05],[.86,-.35],[.6,-.56],[.4,-.42],[.15,-.62],[-.1,-.44],[-.35,-.62],[-.6,-.42],[-.86,-.35],[-1.05,.05]);hair(bk(P));for(const[u,v]of[[-.6,-1],[-.1,-1.15],[.45,-1.05],[-.35,-.8],[.2,-.82],[.75,-.75]])pen(bk(ell(u,v,.13,.12,0,0,4.6,12)),{w:lw*.55})}
  if(p.hair==='bald')for(const k of[-1,1])hair(bk([[k*.95,-.5],[k*1.14,-.3],[k*1.16,.12],[k*1.0,.25],[k*.93,0]]),{w:lw*.8});
  if(p.glasses||p.shades){for(const k of[-1,1]){const G=hd(ell(X(k*.39),Y(.13),.29,.26));if(p.shades)obj(G,{fill:'#5b5450',w:lw,over:true,a:1,dx:1,dy:1});else pen(G,{w:lw*.9,closed:true})}fp([[-.1,.09],[0,.05],[.1,.09]],{w:lw*.9});for(const k of[-1,1])fp([[k*.68,.08],[k*.92-lx*.2,.03]],{w:lw*.8})}
  if(p.ear)for(const k of[-1,1])if(p.ear>1)obj(hd(ell(k*1.04-lx*.1,.82,.13,.3)),{fill:C.mustard,w:lw*.8});else obj(hd(ell(k*1.0-lx*.1,.5,.08,.1)),{fill:C.mustard,w:lw*.7})
 }
}
// namaste: two palms together, drawn in front of the chest
function namaste(x,y,s,skin){const z=s*1.05;for(const k of[-1,1])obj([[k*.02,-1],[k*.14,-1.02],[k*.27,-.6],[k*.3,0],[k*.2,.35],[k*.02,.35]].map(q=>[x+q[0]*z,y+q[1]*z]),{fill:skin,w:clamp(s/16,1.6,3.6)});pen([[x-.17*z,y-.1*z],[x-.3*z,y-.3*z],[x-.2*z,y-.42*z]],{w:2})}
