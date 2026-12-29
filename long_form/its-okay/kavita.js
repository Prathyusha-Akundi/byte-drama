// Kavita and Arjun. The building at (0,0); her front door and the corridor to its right, her sofa on the page below.
const KAVITA=(()=>{
const{ease,sm,lin,mix,off,blink}=DIVYA.kit,RX=1920,YS=1180,DUR=36; // everything below is written in story time; WARP says when each moment plays in the film
const RW0=20.3,RW1=22.3,ST1=20.2,ST0=6.1; // rewind, slower than the others
const WARP={N:[0,1.2,5.05,5.3,7.8,7.95,8.95,10.15,11.65,11.85,15.2,16.2,16.3,17.5,18.1,19.25,19.65,21.6,22.1,24.05,24.35,26.09,26.4,27.74,28.5,30.7,36.7],S:[0,1.7,5.55,6.3,8.8,9,10.2,12.3,13.8,14.3,17.65,19.4,20.3,22.3,23.4,24.55,26.8,28.75,30.3,32.25,33.4,35.14,36.1,37.44,38.9,41.9,47.9]};
const mapT=(A,B,t)=>{let i=0;while(i<A.length-2&&t>=A[i+1])i++;return B[i]+(t-A[i])/(A[i+1]-A[i])*(B[i+1]-B[i])},warp=t=>mapT(WARP.N,WARP.S,t),film=t=>mapT(WARP.S,WARP.N,t);
const V=[['arjun',1.7,.02,3.9],['kavita',6.3,.05,2.55],['narrator',12.3,.1,1.6],['narrator',14.3,1.9,5.25],['kavita',23.4,3.35,4.5],['arjun',26.8,4.45,6.4],['kavita',30.3,5.1,7.05],['arjun',33.4,7.2,8.94],['kavita',36.1,7.6,8.94],['narrator2',41.9,8,12.75]];
const CAPS=[[1.7,3.8,"This was so nice."],[3.9,5.9,"So... shall I come in?"],[6.3,9,"Um... it's okay. Come."],[12.3,14,"She's not comfortable."],[14.3,16.2,"She's moved away twice now."],[16.3,17.9,"He should've noticed."],[26.8,29,"Oh. I thought tonight..."],[30.3,32.6,"I know. Not tonight."],[33.4,35.4,"Okay. Goodnight."],[36.1,37.7,"Text me when you reach!"],[41.9,43.45,"One window left."],[43.5,46.8,"And this one's tricky, because nobody's being mean."]];
const SRT=CAPS.concat([[23.4,24.9,"Not tonight."]]).sort((a,b)=>a[0]-b[0]);
const say=(t,i)=>{const[,at,a,b]=V[i];return t>=at+.03&&t<at+b-a-.1},talkM=t=>['talk','small','talk','grin'][Math.floor(t*8)%4],talkS=t=>['talk','small','talk','flat'][Math.floor(t*7)%4];
const WK=HOOK.wc(2,1),WT=HOOK.wc(0,0);
const KEY=[[0,1290,795,2.38],[.12,1290,795,2.38],[1.8,RX+960,540,1],[9,RX+950,540,1.02],[10.2,RX+960,YS+540,1],[17,RX+950,YS+540,1.05],[18.1,RX+560,YS+470,1.65],[20.4,RX+555,YS+468,1.74],[22,RX+960,540,1],[38.3,RX+960,540,1],[39.9,RX+760,510,1.14],[42.1,RX+745,508,1.18],[43.9,...WT,4.1],[47.8,...WT,4.4]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],d=Math.hypot(a[1]-b[1],a[2]-b[2]),k=ease((t-a[0])/(b[0]-a[0]));let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k)),q=k;if(d>900&&Math.abs(a[3]-b[3])>1){q=clamp(((1/z-1/a[3])/(1/b[3]-1/a[3]))*.55+k*.45);z*=1-.3*Math.sin(Math.PI*k)}return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]}
// ---- props
function lily(x,y,r,rot=0){const c=Math.cos(rot),s=Math.sin(rot),P=(a,l,w,col)=>{const T=[[0,0],[w,-.4*l],[w*.62,-.8*l],[0,-l],[-w*.62,-.8*l],[-w,-.4*l]].map(([u,v])=>{const p=u*Math.cos(a)-v*Math.sin(a),q=(u*Math.sin(a)+v*Math.cos(a))*.8;return[x+(p*c-q*s)*r,y+(p*s+q*c)*r]});obj(T,{fill:col,w:r>16?2.2:1.3,dx:1.5,dy:1.5})};
 for(let i=0;i<8;i++)P(i*TAU/8+.39,1.18,.25,'#b9cdf0');for(let i=0;i<8;i++)P(i*TAU/8,.86,.23,'#e6edfb');blob(ell(x,y,r*.3,r*.25),C.mustard,{over:true,dx:0,dy:0,amp:.4});if(r>16)pen(ell(x,y,r*.3,r*.25),{w:1.3,p:.6,closed:true})}
function hang(x,on,y=300){obj([[x-35,y],[x+35,y],[x+27,y+72],[x-27,y+72]],{straight:true,fill:on?C.mustard:'#8f8a86',w:3});line([x,y-(y===300?60:200)],[x,y],{w:2.6})}
const VP=[[782,912],[794,760],[762,590],[796,420],[764,250],[706,104],[520,64],[336,100],[270,230],[288,420],[258,610],[284,780]];
const FL=[[790,700,38,39.1],[772,500,36,39.4],[786,320,40,39.7],[650,84,40,40.1],[410,74,40,40.5],[272,270,42,40.9],[284,430,24,41.1],[266,570,36,41.3],[520,62,24,40.3],[766,196,22,39.9],[778,832,24,39],[278,730,24,41.5]];
function thought(x,y,k){if(k<.05)return;const L={w:2.4,p:.62};seed(1240);pen(ell(x-165,y+90,15*k),{...L,closed:true});pen(ell(x-192,y+115,8*k),{...L,closed:true});const B=ell(x,y,190*k,108*k);blob(B,C.white,{over:true,dx:0,dy:0,a:.8});pen(B,{...L,closed:true});if(k<.95)return;
 for(const q of[x-100,x-20]){pen([[q,y-10],[q+6,y+37],[q+48,y+37],[q+54,y-10],[q,y-10]],{...L,straight:true});pen(ell(q+60,y+11,11,13,0,-1.5,1.5),L);pen([[q+20,y-23],[q+14,y-37],[q+24,y-49]],L)}pen(ell(x+80,y-33,20),{...L,closed:true});for(let i=0;i<8;i++){const a=i*TAU/8;line([x+80+Math.cos(a)*27,y-33+Math.sin(a)*27],[x+80+Math.cos(a)*37,y-33+Math.sin(a)*37],L)}}
// ---- the front door and the corridor
function door(t,b,T){const shut=b?sm(t,37.8,38.7):0;
 seed(1200);wash([[60,130],[900,70],[1860,110],[2900,80],[4000,120],[4180,540],[4120,930],[3000,915],[1850,935],[900,945],[70,930],[40,500]],'#a9b6c9',.72);
 seed(1201);blob(spline([[250,160],[760,140],[1120,320],[1180,900],[180,905],[160,500]],5,true),'#f3dfae',{a:.9,dx:0,dy:0,amp:7,over:true});
 seed(1210);line([60,905],[4120,905],{w:3.6});
 box(300,130,440,775,{fill:'#a9764f',w:4});box(340,170,360,735,{fill:'#f6e2b4',w:3});hang(185,true);capsule('Sexual',90,96);
 // Kavita in her doorway
 const k0=!b&&say(t,1),k1=b&&say(t,4),k2=b&&say(t,6),k3=b&&say(t,8);let f,arms={L:{to:[-1.5,5.1]},R:{to:[1.5,5.1]}};
 if(!b)f=t<3.9?{mouth:Math.floor(t*4)%3?'grin':'smile',eyes:t<3?'happy':'open',look:[1,0],brow:'up'}:t<5.6?{mouth:t<4.7?'smile':'small',look:[1,0],brow:t<4.7?'up':'worried'}:t<6.3?{mouth:'small',look:[-.5,.7],brow:'worried'}:k0?{mouth:t<7.3?talkS(t):['talk','grin','talk','forced'][Math.floor(t*8)%4],look:t<7.2?[.2,.7]:[1,0],brow:'worried'}:{mouth:'forced',look:[.9,0],brow:'worried'};
 else{f=t<22.7?{mouth:'small',look:[-.5,.7],brow:'worried'}:t<23.15?{mouth:'small',eyes:'closed',look:[0,0],brow:'calm'}:k1?{mouth:talkS(t),look:[1,0],brow:'calm'}:t<28.9?{mouth:t<26.8?'small':'small',look:[1,0],brow:t>28.2?'worried':'calm'}:t<29.6?{mouth:'forced',look:[1,0],brow:'worried'}:k2?{mouth:talkS(t),look:[1,0],brow:'calm'}:t<33.4?{mouth:'smile',look:[1,0],brow:'calm'}:k3?{mouth:talkM(t),look:[1,0],brow:'up'}:{mouth:'smile',look:[1,0],brow:'calm'};
  const h=sm(t,23,23.4)*(1-sm(t,25.9,26.5))+sm(t,30.2,30.6)*(1-sm(t,32.3,32.8)),w=sm(t,35.9,36.2)*(1-sm(t,37.5,37.8));if(h+w>.03)arms.R={to:[lerp(1.5,2.55+w*(.12*Math.sin(t*11)),h+w),lerp(5.1,2.2-w*.6,h+w)],hand:h+w>.5?'stop':'rest',ha:lerp(1.5,-1.35,h+w)}}
 const shake=b&&t>29.6&&t<31.2?Math.sin((t-29.6)*9)*.06:0,kx=!b?545-26*sm(t,7.9,8.7):545;
 if(shut<1)person('kavita',{x:kx,y:310+(b?5*Math.sin(Math.PI*lin(t,22.4,23.2))-34*sm(t,37.4,37.9):0),s:65,legs:{},...f,eyes:f.eyes||(blink(T,1.4)&&!k1?'closed':'open'),tilt:shake+(k0?.03*Math.sin(t*5):0),arms});
 // the door: the only handle is on her side
 seed(1215);const px=lerp(388,700,shut),dy=(1-shut)*26;obj([[340,170],[px,170+dy],[px,905-dy*.4],[340,905]],{straight:true,fill:'#c08a5f',w:3.4});if(shut<.9)box(px-24,540,12,54,{fill:C.steel,w:2});else{text('203',520,330,50,{al:'center',rot:0});pen(ell(520,400,7),{w:2.4,closed:true});for(const v of[470,700])pen([[385,v],[655,v],[655,v+170],[385,v+170],[385,v]],{w:2,p:.5,straight:true})}
 // Arjun
 if(!(b&&t>39)){const a0=!b&&say(t,0),a1=b&&say(t,5),a2=b&&say(t,7),go=b?sm(t,35.1,38.8):0,st=b?sm(t,34.5,35.2):0,ax=1270+50*st+900*go,wk=go>0&&go<1?Math.sin(t*9):0,think=b?sm(t,27.5,28)*(1-sm(t,32.6,32.9)):0;let g;
  if(!b)g=a0?{mouth:talkM(t),look:[-1,0],brow:'up',eyes:t<3?'happy':'open'}:t<6.3?{mouth:'smile',look:[-1,0],brow:'up'}:{mouth:t>8.4?'grin':'smile',look:[-1,0],brow:'calm'};
  else g=t<23.6?{mouth:'smile',look:[-1,0],brow:'up'}:t<26.8?{mouth:t<24.6?'smile':'small',look:[-1,0],brow:'up',eyes:t>24.4&&t<25.4?'wide':'open'}:a1?{mouth:talkS(t),look:t<27.4?[-1,0]:[.7,-.7],brow:'worried'}:t<30.3?{mouth:'small',look:[-1,.2],brow:'worried'}:t<32.5?{mouth:'small',look:[-1,0],brow:'worried'}:t<33.4?{mouth:'small',look:[-.4,.8],brow:'calm'}:a2?{mouth:talkM(t),look:[-1,0],brow:'calm'}:go<.12?{mouth:'smile',look:[-1,0],brow:'calm'}:{mouth:t<37.9?'smile':'grin',look:t>36.3&&t<37.6?[-1,0]:[1,0],brow:'up'};
  const nod=b&&t>32.8&&t<33.5?5*Math.sin((t-32.8)/.7*TAU):0,rub=b?sm(t,27,27.5)*(1-sm(t,32.3,32.8)):0,wv=b?sm(t,34.2,34.5)*(1-sm(t,35,35.3)):0,A={L:{to:[-1.45,5.15]},R:{to:[1.45,5.15]}};
  if(!b&&t>4&&t<6)A.L={to:[-2.45,2.5],hand:'open',ha:-2.8};if(rub>.05)A.R={to:[lerp(1.45,1.1,rub),lerp(5.15,.95,rub)],hand:'rest',ha:lerp(1.5,-2.3,rub)};if(wv>.05)A.L={to:[lerp(-1.45,-2.3,wv),lerp(5.15,1.9,wv)],hand:wv>.5?'stop':'rest',ha:lerp(1.5,-1.7,wv)};
  person('arjun',{x:ax,y:300+nod-Math.abs(wk)*5,s:66,legs:go>0&&go<1?{L:[-.4+wk*.8,.3],R:[.4-wk*.8,.3]}:{L:[-.8,-.3],R:[.5,.1]},...g,eyes:g.eyes||(blink(T,2.9)?'closed':'open'),tilt:a0||a1||a2?.03*Math.sin(t*5):0,arms:A});thought(1610,215,think)}
 // her words, the stem, then all the way round the door
 if(b){const stem=sm(t,23.4,24.7),grow=sm(t,38.6,41.2);if(stem>.03){const k=lerp(.33*stem,1,grow);seed(1250);if(t>41)blob(ell(520,480,330,440),'#ffe9a8',{over:true,dx:0,dy:0,amp:5,a:.18});vineOn(VP,{gap:9,w:21,k});const Q=resample(spline(VP,3),4),tip=Q[Math.min(Q.length-1,Math.floor(Q.length*k))],q=Q[Math.max(0,Math.floor(Q.length*k)-6)],a=Math.atan2(tip[1]-q[1],tip[0]-q[0]);if(k<1){seed(1251);for(const[e,l]of[[.35,36],[-.35,34],[0,48]])leaf2(tip[0],tip[1],a+e,l,'#a8c98c')}else curl(284,780,1.4,22,1);
   FL.forEach(([x,y,r,at],i)=>{const g=sm(t,at,at+.6),o=g*(1+.16*Math.sin(Math.PI*g));if(g>.03){seed(1260+i);glow(x,y,r*o*(1+.06*Math.sin(T*2.2+i)));lily(x,y,r*o,i*.4)}});
   if(t>41)[[850,300],[840,640],[210,520],[600,30],[220,840]].forEach(([x,y],i)=>{const u=(T*.8+i*.37)%1;if(u<.6){seed(1280+i);spark(x,y-u*16,12*Math.sin(Math.PI*u/.6))}})}
  if(t>=23.4&&t<38.6){seed(1290);const c=LY.graph;c.font='104px CB';const w=c.measureText('Not tonight.').width,x=985-w/2;text(t<23.62?'Not':'Not tonight.',x,175,104,{rot:-.005});pen([[x-6,199],[lerp(x,x+w+10,lin(t,23.5,24.3)),198]],{layer:'coral',w:8,ta:.03,tb:.1})}
  }}
// ---- her sofa
function sit(id,x,o,tr){const s=62,y=o.y||345,h=y+5.1*s,F=tr||CAST[id].skin,col=tr||CAST[id].top;
 person(id,{...o,x,y,s,cut:5.35,arms:{}});for(const q of[-1,1]){const a=x+q*.62*s;obj([[a-.3*s,h+.6*s],[a+.3*s,h+.6*s],[a+.24*s,h+3.05*s],[a-.24*s,h+3.05*s]],{fill:F,w:3.2,dx:4,dy:3});obj([[a-.34*s,h+2.95*s],[a+.34*s,h+2.95*s],[a+.5*s,h+3.45*s],[a-.5*s,h+3.45*s]],{fill:'#8a6a55',w:3.2})}
 obj([[x-1.12*s,h-.5*s],[x+1.12*s,h-.5*s],[x+1.42*s,h+.9*s],[x+1.2*s,h+1.15*s],[x-1.2*s,h+1.15*s],[x-1.42*s,h+.9*s]],{fill:col,w:3.8,dx:6,dy:4});line([x,h+.1*s],[x+.03*s,h+1.05*s],{w:2.4,p:.6});return()=>person(id,{...o,x,y,s,only:'arms',arms:o.arms})}
function sofa(t,T){const k=sm(t,13.9,18.8),a1=sm(t,10.7,11.7),m1=sm(t,11.2,12),a2=sm(t,13.2,14.2),m2=sm(t,13.35,14.15),K=lerp(lerp(880,690,m1),510,m2),A=lerp(lerp(1400,1160,a1),950,a2),near=sm(t,16.2,17.2);
 seed(1400);wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],mix('#ecdcc0','#b7b1a8',k),.85);line([60,868],[1860,868],{w:3.2});
 nightWindow(1480,170,230,270,true);{const m=t<18.9?t:18.9;obj(ell(960,200,52),{fill:C.white,w:3.6});for(let i=0;i<12;i++){const a=i*TAU/12;line([960+Math.cos(a)*41,200+Math.sin(a)*41],[960+Math.cos(a)*46,200+Math.sin(a)*46],{w:2.2})}line([960,200],[960+22*Math.cos(-.4),200+22*Math.sin(-.4)],{w:4.6});line([960,200],[960+36*Math.cos(1.9),200+36*Math.sin(1.9)],{w:3.2});const a=Math.floor(m)*TAU/12;line([960,200],[960+38*Math.cos(a),200+38*Math.sin(a)],{w:1.8});}
 // sofa
 seed(1410);obj(rrect(372,420,1196,300,46),{fill:'#8fa9bd',w:4});line([965,425],[968,690],{w:2.4,p:.6});obj(rrect(340,676,1260,154,30),{fill:'#9bb4c6',w:4});for(const x of[318,1560])obj(rrect(x,560,62,270,28),{fill:'#7f9cb2',w:4});line([360,752],[1580,752],{w:2.6,p:.6});for(const x of[400,1530])box(x,828,26,38,{fill:C.wood,w:2.6});
 if(k>.03){seed(1420);inkArm([[960,560],[900,440],[800,400],[700,440],[600,395],[470,425]],70,k);seed(1422);inkArm([[950,560],[1040,430],[1180,400],[1330,440],[1500,395]],62,k);seed(1424);inkArm([[960,790],[860,735],[770,790],[700,740],[640,700]],74,clamp((k-.05)*1.1));seed(1426);inkArm([[950,790],[1100,740],[1260,790],[1420,745],[1530,780]],62,k)}
 // Arjun shifts closer; he's smiling and he hasn't noticed
 const back=sm(t,13.2,14.1),R=sit('arjun',A,{look:[-1,0],mouth:t<11?'smile':Math.floor(t*3)%4===0?'talk':'smile',brow:'up',eyes:blink(T,.4)?'closed':'open',tilt:-.05-.05*a2,arms:{L:{to:[lerp(-1.1,-2.35,back),lerp(5.2,1.95,back)],hand:'rest',ha:lerp(1.5,2.9,back)},R:{to:[1.15,5.2]}}},'#8b94a6');R();
 const hug=sm(t,14.5,15.3),F=t<11?{mouth:'smile',look:[.8,0],brow:'calm'}:t<13?{mouth:'forced',look:t<12.2?[1,.2]:[.8,0],brow:'worried'}:t<17.6?{mouth:'forced',look:t<14.2?[1,.1]:t<16?[.4,.8]:[1,0],brow:'worried'}:{mouth:'forced',look:t<19?[-.3,.8]:[0,0],brow:'worried'};
 const ks=sit('kavita',K,{y:345+6*hug,...F,eyes:F.eyes||(blink(T,1.9)?'closed':'open'),tilt:-.05*m2,arms:hug>.05?{L:{to:[-.55,4.15-.0*hug],hand:'rest',ha:.4},R:{to:[.55,4.4],hand:'rest',ha:2.7}}:{L:{to:[-.9,5.2]},R:{to:[.9,5.2]}}});
 if(hug>.05){seed(1430);const y=lerp(760,612,hug);obj(spline([[K-104,y-82],[K,y-70],[K+104,y-82],[K+96,y],[K+106,y+86],[K,y+74],[K-106,y+86],[K-94,y]],3,true),{fill:C.mustard,w:3.6,dx:5,dy:4});pen([[K-70,y-50],[K-60,y+46]],{w:1.8,p:.5})}ks();
 if(t>18){seed(1441);inkArm([[700,820],[640,790],[600,730],[618,680]],34,sm(t,18,19.4))}}
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(q){ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}
 if(t>=RW0-.1&&t<RW1){const n=Math.floor(film(t)*6)%3;ctx.fillStyle='#43362e';for(let i=0;i<3;i++){ctx.globalAlpha=i===2-n?1:.32;const x=900+i*62,y=1002;ctx.beginPath();ctx.moveTo(x+46,y-32);ctx.lineTo(x+48,y+32);ctx.lineTo(x,y+1);ctx.closePath();ctx.fill()}ctx.globalAlpha=1}}
function draw(ctx,ft){const t=warp(ft),T=warp(Math.floor(ft*12+1e-6)/12);setCam(...cam(t));seed(3);clearAll();const x0=CX-W/2/Z,x1=CX+W/2/Z,y1=CY+H/2/Z;
 if(x0<1900&&(t<2.2||t>41.9)){const late=t>41.9;HOOK.building(T,id=>id==='kavita'?(late?160+T:null):id==='tanvi'?8+(T%4):160+T);const s=ANU.sills();s.row(4,0,(x,y,r,i)=>morningGlory(x,y,r,i));s.row(3,1,(x,y,r,i)=>SAMEER.marigold(x,y,r,i));s.row(2,0,(x,y,r,i)=>ANU.jasmine(x,y,r,i));s.row(1,1,(x,y,r)=>NIKITA.lotus(x,y,r));if(!late)NIKITA.street(NIKITA.dur,T);if(late)s.row(2,1,(x,y,r,i)=>lily(x,y,r,i))}
 let st=T,b=0;if(T>=ST1&&T<RW1)st=T<RW0?ST1:lerp(ST1,ST0,ease((T-RW0)/(RW1-RW0-.1)));else if(T>=RW1)b=1;
 if(x1>RX+30&&t>.35&&t<44.2&&!(t>10.4&&t<20.2))off(RX,0,()=>door(b?T:Math.min(st,9),b,T));
 if(t>8.9&&t<22.2&&y1>YS)off(RX,YS,()=>sofa(Math.max(st,10),T));
 compositeCam(ctx);chipAt(ctx,t)}
return{dur:DUR,V:V.map(([n,a,...q])=>[n,film(a),...q]),CAPS,SRT:SRT.map(([a,b,c])=>[film(a),film(b),c]),FLT:FL.map(f=>film(f[3])),RW:[RW0,RW1,ST1,ST0].map(film),draw,lily,sit}})();
