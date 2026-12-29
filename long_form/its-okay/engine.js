// Tablet-sketch engine for "It's Okay". World = 1920x1080 units, drawn into 2x buffers.
// Layers: paper > colour blocks (multiply, shifted off the line) > light pencil > graphite > coral.
const W=1920,H=1080,S=2,BW=W*S,BH=H*S,TAU=Math.PI*2;
const C={paper:'#f3eadb',graphite:'#43362e',light:'#a8998a',coral:'#dc6a4c',mustard:'#f1c04f',
 night:'#8d9db5',nightDk:'#6f82a0',glow:'#f7d88a',wall:'#efdcbc',wood:'#c89b6c',leaf:'#8fb47c',leafDk:'#5f8f5a',white:'#fbf6ec',steel:'#c9cdcf'};
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t;
function mulberry(a){return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
let Z=1,CX=W/2,CY=H/2,MK=1,DET=1; // camera zoom and centre, mark scale, step detail
function setCam(x,y,z){CX=x;CY=y;Z=z;MK=1/Math.sqrt(z);DET=z>1?.55:1}
let R=mulberry(7);const seed=n=>{R=mulberry(n)},rnd=(a=0,b=1)=>a+(b-a)*R();
function h2(x,y){let n=Math.imul(x|0,374761393)+Math.imul(y|0,668265263);n=Math.imul(n^(n>>>13),1274126177);return((n^(n>>>16))>>>0)/4294967296}
function vn(x,y){const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g),a=h2(i,j),b=h2(i+1,j),c=h2(i,j+1),d=h2(i+1,j+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const LY={};for(const n of['fill','light','graph','coral']){const c=mk(BW,BH);LY[n]=c.getContext('2d',{willReadFrequently:true})}
function clearAll(){for(const n in LY){LY[n].setTransform(1,0,0,1,0,0);LY[n].globalCompositeOperation='source-over';LY[n].clearRect(0,0,BW,BH);LY[n].setTransform(S*Z,0,0,S*Z,S*(W/2-CX*Z),S*(H/2-CY*Z))}}
let GR,MO;
function buildGrain(){GR=new Float32Array(BW*BH);MO=new Float32Array(BW*BH);
 for(let y=0;y<BH;y++)for(let x=0;x<BW;x++){const gx=x*.75,gy=y*.75,i=y*BW+x;
  GR[i]=clamp(.5+(.5*vn(gx/1.3,gy/1.3)+.32*vn(gx/2.6+gy*.12,gy/1.9)+.18*vn(gx/7,gy/7)-.5)*1.15);MO[i]=vn(gx/90,gy/90)*.6+vn(gx/23,gy/23)*.4}}
// ---- geometry
function spline(P,step=2.5,closed=false){if(P.length<3&&!closed)return P;const n=P.length,o=[],g=i=>closed?P[(i+n)%n]:P[clamp(i,0,n-1)];
 for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),m=Math.max(1,Math.ceil(Math.hypot(c[0]-b[0],c[1]-b[1])/step));
  for(let k=0;k<m;k++){const t=k/m,t2=t*t,t3=t2*t;o.push([0,1].map(q=>.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t2+(3*b[q]-a[q]-3*c[q]+d[q])*t3)))}}
 if(!closed)o.push(P[n-1]);return o}
function resample(P,step){const o=[P[0]];let acc=0;for(let i=1;i<P.length;i++){let[x,y]=P[i-1];const[u,v]=P[i];let d=Math.hypot(u-x,v-y);while(acc+d>=step){const t=(step-acc)/d;x+=(u-x)*t;y+=(v-y)*t;o.push([x,y]);d=Math.hypot(u-x,v-y);acc=0}acc+=d}if(o.length<2)o.push(P[P.length-1]);return o}
const ell=(cx,cy,rx,ry=rx,rot=0,a0=0,a1=TAU,n=36)=>Array.from({length:n+1},(_,i)=>{const a=a0+(a1-a0)*i/n,x=rx*Math.cos(a),y=ry*Math.sin(a),c=Math.cos(rot),s=Math.sin(rot);return[cx+x*c-y*s,cy+x*s+y*c]});
const rect=(x,y,w,h,j=1.5)=>[[x+rnd(-j,j),y+rnd(-j,j)],[x+w+rnd(-j,j),y+rnd(-j,j)],[x+w+rnd(-j,j),y+h+rnd(-j,j)],[x+rnd(-j,j),y+h+rnd(-j,j)]];
const rrect=(x,y,w,h,r)=>{const o=[];[[x+w-r,y+r,-Math.PI/2],[x+w-r,y+h-r,0],[x+r,y+h-r,Math.PI/2],[x+r,y+r,Math.PI]].forEach(([a,b,s])=>{for(let i=0;i<=6;i++){const t=s+i/6*Math.PI/2;o.push([a+r*Math.cos(t),b+r*Math.sin(t)])}});return resample(o.concat([o[0]]),7)};
const path=(c,P)=>{c.beginPath();c.moveTo(P[0][0],P[0][1]);for(let i=1;i<P.length;i++)c.lineTo(P[i][0],P[i][1]);c.closePath()};
// ---- marks
function pen(P,o={}){ // variable-width pencil line
 const c=LY[o.layer||'graph'],w=(o.w??3)*1.08*MK,sd=rnd(0,999),wob=(o.wob??.9)*MK;let Q=o.straight?P:spline(P,2.5*DET,o.closed);if(o.closed)Q=Q.concat(Q.slice(0,4));Q=resample(Q,2.2*DET);const n=Q.length,A=[],B=[];
 const ta=o.ta??.12,tb=o.tb??.16;
 for(let i=0;i<n;i++){const a=Q[Math.max(0,i-1)],b=Q[Math.min(n-1,i+1)];let tx=b[0]-a[0],ty=b[1]-a[1];const l=Math.hypot(tx,ty)||1;tx/=l;ty/=l;const s=i/(n-1||1);
  const t=Math.pow(clamp(s/ta),.6)*Math.pow(clamp((1-s)/tb),.6),r=w/2*(.3+.7*t)*(.84+.32*vn(i*DET/11,sd)),off=wob*((vn(i*DET/17,sd+4)-.5)*2+(vn(i*DET/5,sd+9)-.5)*.5);
  const x=Q[i][0]-ty*off,y=Q[i][1]+tx*off;A.push([x-ty*r,y+tx*r]);B.push([x+ty*r,y-tx*r])}
 c.globalAlpha=(o.p??1)*.86;c.fillStyle='#000';path(c,A.concat(B.reverse()));c.fill();c.globalAlpha=1}
const line=(a,b,o={})=>pen([a,[(a[0]+b[0])/2+rnd(-1,1),(a[1]+b[1])/2+rnd(-1,1)],b],o);
function ink(P,o={}){const c=LY[o.layer||'graph'];c.globalAlpha=.86;c.fillStyle='#000';path(c,P);c.fill();c.globalAlpha=1}
function rough(P,amp=1.5){const sd=rnd(0,999),D=resample(P.concat([P[0]]),3*DET),n=D.length;return D.map((p,i)=>{const a=D[(i-1+n)%n],b=D[(i+1)%n];let x=b[0]-a[0],y=b[1]-a[1];const l=Math.hypot(x,y)||1,f=amp*MK*((vn(i*DET/10,sd)-.5)*2+(vn(i*DET/1.6,sd+5)-.5)*1.1);return[p[0]-y/l*f,p[1]+x/l*f]})}
function blob(P,col,o={}){ // flat colour, shifted off the line
 const c=LY.fill,Q=rough(P.map(([x,y])=>[x+(o.dx??6*MK),y+(o.dy??4*MK)]),o.amp??1.5);c.save();c.globalCompositeOperation=o.over?'source-over':'multiply';c.globalAlpha=o.a??.94;c.fillStyle=col;
 if(o.clip){path(c,o.clip);c.clip()}path(c,Q);c.fill();c.restore()}
function occ(P){for(const n in LY){const c=LY[n];c.save();c.globalCompositeOperation='destination-out';c.fillStyle='#000';path(c,P);c.fill();c.restore()}}
// a drawn object: clears what is behind it, colours, outlines
function obj(P,o={}){let Q=o.straight?P:spline(P,2.5*DET,true);if(o.occ!==false)occ(Q);if(o.fill)blob(Q,o.fill,o);if(o.shade)blob(o.shade,o.shadeCol||'#b9a08c',{a:.4,dx:4,dy:3,clip:Q});
 if(o.line!==false){if(o.straight){const Z=Q.concat([Q[0]]);for(let i=0;i<Z.length-1;i++)line(Z[i],Z[i+1],{w:o.w??3,ta:.04,tb:.04,layer:o.layer,p:o.p})}else pen(P,{w:o.w??3,closed:true,ta:.03,tb:.03,layer:o.layer,p:o.p})}return Q}
const box=(x,y,w,h,o={})=>obj(rect(x,y,w,h),{straight:true,...o});
function text(s,x,y,size,o={}){const c=LY[o.layer||'graph'];c.save();c.translate(x,y);c.rotate(o.rot??-.012);c.font=`${size}px ${o.f||'CB'}`;c.textAlign=o.al||'left';c.fillStyle='#000';c.globalAlpha=o.p??.86;c.fillText(s,0,0);const w=c.measureText(s).width;c.restore();return w}
// type name in a capsule, key sentence with coral underline
function capsule(n,x,y){const c=LY.graph;c.font='46px CB';const w=c.measureText(n).width+56;blob(rrect(x,y-44,w,62,14),C.mustard,{dx:0,dy:0,over:true,a:1});text(n,x+28,y,46)}
function say(s,x,y,size=78,o={}){const w=text(s,x,y,size,o),x0=o.al==='center'?x-w/2:o.al==='right'?x-w:x;pen([[x0-6,y+24],[x0+w*.5,y+19],[x0+w+10,y+23]],{layer:'coral',w:6,ta:.03,tb:.1})}
function composite(ctx){const g=n=>LY[n].getImageData(0,0,BW,BH).data,f=g('fill'),L=[[g('light'),hex(C.light),.6],[g('graph'),hex(C.graphite),.96],[g('coral'),hex(C.coral),.98]];
 const out=mk(BW,BH),ox=out.getContext('2d'),id=ox.createImageData(BW,BH),d=id.data,p=hex(C.paper);
 for(let i=0,k=0;i<BW*BH;i++,k+=4){const gr=GR[i],m=.985+(MO[i]-.5)*.05+(gr-.5)*.05;let r=p[0]*m,q=p[1]*m,b=p[2]*m;const a=f[k+3]/255*(.97-(gr-.5)*.16);
  if(a>0){r=lerp(r,r*f[k]/250,a);q=lerp(q,q*f[k+1]/245,a);b=lerp(b,b*f[k+2]/236,a)}
  for(const[D,col,al]of L){const cv=D[k+3]/255;if(cv>.02){const v=clamp((cv*(.92+.3*(MO[i]-.5))-gr*.85+.32)*2.1)*al*clamp(cv*3);r=lerp(r,col[0],v);q=lerp(q,col[1],v);b=lerp(b,col[2],v)}}
  d[k]=r;d[k+1]=q;d[k+2]=b;d[k+3]=255}
 ox.putImageData(id,0,0);ctx.imageSmoothingQuality='high';ctx.drawImage(out,0,0,W,H);
 const v=ctx.createRadialGradient(W/2,H/2,H*.6,W/2,H/2,W*.66);v.addColorStop(0,'rgba(80,55,35,0)');v.addColorStop(1,'rgba(80,55,35,.13)');ctx.fillStyle=v;ctx.fillRect(0,0,W,H)}

function occL(P){for(const n of['light','graph','coral']){const c=LY[n];c.save();c.globalCompositeOperation='destination-out';c.fillStyle='#000';path(c,P);c.fill();c.restore()}}

function clipTo(P,fn){for(const n in LY){const c=LY[n];c.save();path(c,P);c.clip()}fn();for(const n in LY)LY[n].restore()}

// ---- camera version of composite: grain is tied to the page, so it doesn't swim when the camera moves
const GT=2048;let GA,GB;
function buildWorldGrain(){const h=(x,y,p)=>h2(((x%p)+p)%p+p*7,((y%p)+p)%p),pn=(x,y,p)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return lerp(lerp(h(i,j,p),h(i+1,j,p),u),lerp(h(i,j+1,p),h(i+1,j+1,p),u),v)};
 GA=new Float32Array(GT*GT);GB=new Float32Array(GT*GT);for(let y=0,i=0;y<GT;y++)for(let x=0;x<GT;x++,i++){const n=q=>pn(x*q/GT,y*q/GT,q);GA[i]=(.5*n(1182)+.32*n(591)+.18*n(219)-.5)*1.15;GB[i]=.6*n(17)+.4*n(67)-.5}}
let OUT;
function compositeCam(ctx){const g=n=>LY[n].getImageData(0,0,BW,BH).data,f=g('fill'),L=[[g('light'),hex(C.light),.6],[g('graph'),hex(C.graphite),.96],[g('coral'),hex(C.coral),.98]];
 OUT=OUT||mk(BW,BH);const ox=OUT.getContext('2d'),id=ox.createImageData(BW,BH),d=id.data,p=hex(C.paper),k=Math.log2(Z),k0=Math.floor(k),fr=k-k0,nr=1/Math.hypot(fr,1-fr),M=GT-1;
 const ix=(n,c,o,a)=>Int32Array.from({length:n},(_,i)=>Math.floor(((i/S-o)/Z+c+4000)*S*a)&M),a0=2**k0,X0=ix(BW,CX,W/2,a0),X1=ix(BW,CX,W/2,a0*2),Y0=ix(BH,CY,H/2,a0),Y1=ix(BH,CY,H/2,a0*2),XM=ix(BW,CX,W/2,1),YM=ix(BH,CY,H/2,1),wa=(1-fr)*nr,wb=fr*nr;
 for(let y=0,k=0;y<BH;y++){const r0=Y0[y]*GT,r1=Y1[y]*GT,rm=YM[y]*GT;for(let x=0;x<BW;x++,k+=4){const gr=clamp(.5+GA[r0+X0[x]]*wa+GA[r1+X1[x]]*wb),mo=GB[rm+XM[x]],m=.985+mo*.05+(gr-.5)*.05;let r=p[0]*m,q=p[1]*m,b=p[2]*m;const a=f[k+3]/255*(.97-(gr-.5)*.16);
  if(a>0){r+=(r*f[k]/250-r)*a;q+=(q*f[k+1]/245-q)*a;b+=(b*f[k+2]/236-b)*a}
  for(let j=0;j<3;j++){const cv=L[j][0][k+3]/255;if(cv>.02){const v=clamp((cv*(.92+.3*mo)-gr*.85+.32)*2.1)*L[j][2]*clamp(cv*3),c=L[j][1];r+=(c[0]-r)*v;q+=(c[1]-q)*v;b+=(c[2]-b)*v}}
  d[k]=r;d[k+1]=q;d[k+2]=b;d[k+3]=255}}
 ox.putImageData(id,0,0);ctx.imageSmoothingQuality='high';ctx.drawImage(OUT,0,0,W,H);
 const v=ctx.createRadialGradient(W/2,H/2,H*.6,W/2,H/2,W*.66);v.addColorStop(0,'rgba(80,55,35,0)');v.addColorStop(1,'rgba(80,55,35,.13)');ctx.fillStyle=v;ctx.fillRect(0,0,W,H)}
