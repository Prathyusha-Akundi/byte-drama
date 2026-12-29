// Anu's namaste. The building at (0,0); Meera's front door on a page to its left, seen mostly from a child's height.
const ANU=(()=>{
const{ease,sm,lin,mix,off,blink}=DIVYA.kit,LX=-1920,DUR=40.4;
const RW0=12.6,RW1=14,ST1=12.5,ST0=4.02; // rewind: film RW0..RW1 runs story ST1 back to ST0
const V=[['uncle',.5,0,2.4],['meera',4.1,.95,2.88],['guest',6.05,.6,2.35],['narr0',10,.1,1.36],['anu',19.75,.15,1.9],['uncle',22.2,2.95,4.7],['meera',24.75,4.15,5.55],['narrator',32,2.03,4.3],['narrator',34.6,4.75,7.45],['aunty',37.49,.04,2.05]];
const CAPS=[[.5,2.85,"Come, come! Big hug!"],[4.1,6.05,"It's okay, she's shy."],[6.2,7.9,"Go, na. Go."],[10,11.7,"Nobody asked her."],[22.2,24,"Arre, just one!"],[24.75,26.5,"She said namaste."],[32,33.4,"Her mum backed her up."],[33.45,34.4,"I like that."],[34.6,37.45,"And upstairs, somebody is..."],[37.55,39.7,"Twenty-nine already!"]];
const SRT=CAPS.concat([[19.75,21.7,"I'll do namaste."]]).sort((a,b)=>a[0]-b[0]);
const say=(t,i)=>{const[,at,a,b]=V[i];return t>=at+.03&&t<at+b-a-.1},talkM=t=>['talk','small','talk','grin'][Math.floor(t*8)%4];
const WM=HOOK.wc(2,0),WN=HOOK.wc(1,1);
const KEY=[[0,...WM,4.35],[.5,...WM,4.4],[1.9,LX+900,735,1.62],[2.9,LX+960,715,1.55],[3.9,LX+960,540,1],[8.1,LX+960,540,1],[9.5,LX+860,640,1.55],[12.3,LX+850,640,1.62],[13.7,LX+960,540,1],[14.3,LX+960,540,1],[15.2,LX+600,650,1.9],[17.1,LX+600,620,1.9],[17.9,LX+640,560,1.4],[18.6,LX+650,560,1.4],[19.5,LX+960,540,1],[26.6,LX+960,540,1],[31.1,LX+975,550,1.04],[32,LX+800,690,1.6],[34.4,LX+810,690,1.64],[36.2,LX+790,680,1.6],[37.6,...WN,4.3],[DUR,...WN,4.5]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],d=Math.hypot(a[1]-b[1],a[2]-b[2]),k=ease((t-a[0])/(b[0]-a[0]));let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k)),q=k;if(d>900){q=clamp(((1/z-1/a[3])/(1/b[3]-1/a[3]))*.55+k*.45);z*=1-.32*Math.sin(Math.PI*k)}return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]}
// ---- props
function jasmine(x,y,r,rot){for(let i=0;i<5;i++){const a=rot+i*TAU/5,c=Math.cos(a),s=Math.sin(a),T=P=>P.map(([u,v])=>[x+(u*c-v*s)*r,y+(u*s+v*c)*r]);obj(T([[.05,0],[.4,-.3],[.8,-.26],[1.06,0],[.8,.26],[.4,.3]]),{fill:'#fffdf6',w:r>16?2.2:1.3,dx:1.5,dy:1.5})}blob(ell(x,y,r*.2),C.mustard,{over:true,dx:0,dy:0,amp:.3})}
function specs(x,y,r,a){const c=Math.cos(a),s=Math.sin(a),H=(u,v)=>[x+(u*c-v*s)*r,y+(u*s+v*c)*r];for(const k of[-1,1]){const[u,v]=H(k*1.25,0);obj(ell(u,v,r,r*.92),{fill:'#e8f0f2',w:3})}line(H(-.3,-.1),H(.3,-.1),{w:3});line(H(2.2,-.1),H(3.4,-.5),{w:3})}
function sandal(x,y,c){obj([[x-46,y],[x-40,y-13],[x+30,y-11],[x+48,y-3],[x+44,y+7],[x-42,y+7]],{fill:c,w:3});pen([[x-6,y-10],[x+10,y-30],[x+30,y-9]],{w:6})}
function lift(t){const on=t>31.55&&t<34;box(780,170,400,732,{fill:'#c9a27a',w:4});box(820,208,320,694,{fill:'#dfe4e2',w:3});seed(811);box(872,318,216,582,{fill:'#aebbc2',w:3.2});line([980,320],[980,898],{w:3});box(938,256,84,42,{fill:on?C.mustard:'#f4efe4',w:2.8});text('2',972,290,36,{rot:0});if(on)for(const[a,b]of[[-1,.2],[-.6,-.9],[.6,-.9],[1,.2]])line([980+a*58,277+b*34],[980+a*80,277+b*50],{w:3.4});box(1104,560,20,48,{fill:'#f4efe4',w:2.2});line([60,900],[1860,900],{w:3.6})}
const UP0=[[985,520],[1130,380],[1090,240],[900,150],[720,165],[560,120]],UP1=[[1010,470],[1230,330],[1420,260],[1560,130]],FL0=[[1020,915],[900,940],[780,925],[640,947],[500,925],[330,942]],FL1=[[900,915],[1100,940],[1300,925],[1520,942]];
const ROOT=[[874,908],[892,820],[862,730],[882,640]],ARCH=[[852,560],[770,508],[680,496],[590,520]],JS=[[884,850,20],[874,780,27],[868,712,20],[884,655,28],[868,590,20],[826,540,27],[770,508,19],[718,496,27],[664,498,20],[612,512,25]],FT=i=>27.3+i*.15;
function room(t,b,T){
 const k=b?0:sm(t,8.8,12.3),tr=b?sm(t,14.2,16.8)*(1-sm(t,20,21.4)):0,hug=b?0:sm(t,7.3,8.4),stem=b?sm(t,19.9,21.5):0,arch=b?sm(t,26.7,29):0,warm=b?sm(t,27,28.8):0;
 seed(800);wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],mix('#ecd9c4','#bdb6ae',k),.85);if(warm>0){seed(801);blob(ell(690,720,270*warm,230*warm),'#ffe9a8',{over:true,dx:0,dy:0,amp:5,a:.6})}
 seed(802);if(b||t>3)capsule('Physical',90,96);seed(810);lift(b?t:0);
 if(k>0){seed(820);blob(ell(930,925,560*k,46*k),INK,{over:true,dx:0,dy:0,amp:5,a:1});[[UP0,86,0],[UP1,60,.1],[FL0,74,0],[FL1,66,0]].forEach(([A,w,d],i)=>{const q=clamp(k*1.1-d);if(q>.02){seed(821+i);inkArm(A,w,q)}})}
 if(tr>.02){seed(826);inkArm([[1500,915],[1330,938],[1160,915],[1000,938],[930,920]],64,.35+.65*tr);seed(827);inkArm([[1470,560],[1330,420],[1250,300],[1120,250]],58,.3+.7*tr)}
 seed(890);sandal(1016,922,'#c76a92');
 // who is doing what
 const ub=b?sm(t,28.2,29)*(1-sm(t,30.3,30.9)):0,fold=b?sm(t,26.9,27.6):0,ux=lerp(1470,968,hug)-50*ub,uy=lerp(225,425,hug)+95*ub+Math.sin(T*1.7)*1.6;
 const push=b?0:sm(t,6.8,7.8),out=b?sm(t,18.4,19.1):0,ax=b?lerp(592,688,out):lerp(592,772,push),bow=b?Math.max(sm(t,32.1,32.5)*(1-sm(t,32.9,33.2)),sm(t,33.5,33.9)*(1-sm(t,34.4,34.7))):0,ay=612+bow*16-Math.abs(Math.sin(b?out*9.4:push*12.5))*5;
 const lifts=b?sm(t,15.7,16.7):0,gh=b?1:sm(t,3.2,3.9),rel=Math.max(lifts,b?0:sm(t,7.2,7.8)),gx=lerp(ax+46,715,rel),gy=lerp(704,600,rel);
 const all=b&&t>35.7; // the thump upstairs
 // guest, behind
 const gs=!b&&say(t,2);person('isha',{x:628,y:298+Math.sin(T*1.5)*1.3,s:62,over:{gar:'sari',hair:'lowbun',hc:HR,top:'#7fb39a',blouse:'#4d7f6d',skin:'#c98f63',ear:2,bindi:1},look:all?[.2,-1]:[b&&t>16?-.4:.5,b&&t>19?.6:.8],mouth:gs?talkM(t):b&&t>16.2&&t<20?'small':t>29.4&&b?'grin':'smile',brow:b&&t>16&&t<20?'up':gs?'up':'calm',eyes:blink(T,2)?'closed':'open',arms:{L:{to:[-1.3,4.5]},...(gh>.02&&rel<1?{}:{R:{to:[1.4,4.6]}})}});
 const pushing=!b&&t>6.9,guestArm=()=>{if(gh>.02&&rel<1){seed(860);person('isha',{x:628,y:298,s:62,over:{gar:'sari',top:'#7fb39a',blouse:'#4d7f6d',skin:'#c98f63'},only:'arms',arms:{R:{at:[lerp(715,gx,gh),lerp(583,gy,gh)],hand:'rest',ha:lerp(1.6,2.3,gh*(1-rel)),len:1.3}}})}};if(pushing)guestArm(); // a push comes from behind her back
 // uncle
 const us=!b&&say(t,0)||b&&say(t,5),wv=Math.sin(T*3)*.12,near=hug>.85,sp=b&&t>29.15&&t<32.2;
 const UA=ub>.02||fold>.6?{L:{at:[ux-14,uy+262],hand:'none'},R:{at:[ux+14,uy+262],hand:'none'}}:near?{}:{L:{to:[lerp(-4,-1.6,fold),lerp(1.7,3.4,fold)+wv],hand:'open',ha:-2.8,th:-1},R:{to:[lerp(4,1.6,fold),lerp(1.5,3.4,fold)-wv],hand:'open',ha:-.35}};
 const U={x:ux,y:uy,s:74,legs:{L:[-.7+.8*ub,-.2],R:[.7+.8*ub,.2],ft:(935-uy)/74},look:all?[-.3,-1]:[-1,b&&t<27?.8:.9],mouth:us?['talk','grin','talk','grin'][Math.floor(t*8)%4]:b&&t>21.4&&t<22.2||b&&t>26&&t<27.3?'small':'grin',brow:'up',eyes:near&&!b?'happy':sp&&t>30.2?'happy':blink(T,1)?'closed':b&&t>19.8&&t<21.4?'wide':'open',lean:lerp(-.3,1.1,ub),tilt:-.5*ub+(us?.03*Math.sin(t*6):0),over:sp?{glasses:0}:{},arms:UA};
 seed(830);person('uncle',U);if(fold>.6)namaste(ux-4,uy+236,74,CAST.uncle.skin);
 // anu
 const na=b?sm(t,19.1,19.5):0,as=b&&say(t,4),stiff=!b&&t>8.1;
 const A={x:ax,y:ay,s:52,legs:{L:[-.6,-.2],R:[.42,.2],ft:(940-ay)/52},tilt:.32*bow+(as?.03*Math.sin(t*7):!b&&push>0&&push<1?-.12:0),look:all?[.3,-1]:stiff?[-1,-.75]:b&&t>16.8&&t<18.4?[-.7,-1]:bow>.3?[1,.8]:[1,-.5],mouth:as?talkM(t):b?t>29.3&&!all?'grin':t>24.9?'smile':t>17.6?'small':'sad':stiff?'sad':'flat',brow:b?t>24.9?'up':'worried':'worried',eyes:b&&t>29.4&&t<31.2?'happy':stiff||!b&&t<7.5?'wide':all?'wide':blink(T,3)?'closed':'open'};
 if(near){seed(831);person('uncle',{...U,only:'arms',arms:{L:{at:[ax-40,ay+128],hand:'rest',ha:2.6,len:1.12}}})}
 const chest=[ax+bow*16,ay+122],body=()=>{seed(840);person('anu',{...A,arms:na>.4?{L:{at:[chest[0]-9,chest[1]+16],hand:'none'},R:{at:[chest[0]+9,chest[1]+16],hand:'none'}}:stiff?{L:{to:[-1.05,3.6]},R:{to:[1.05,3.6]}}:{L:{to:[-1,3.4]}}});if(na>.4)namaste(chest[0],chest[1],52,CAST.anu.skin)};
 const behind=b?out<.35:push<.35;if(behind)body();
 // meera
 const m0=!b&&say(t,1),m1=b&&say(t,6),nod=b&&t>17.7&&t<18.5?Math.sin((t-17.7)/.8*TAU)*.07:0;let f;
 if(!b)f=t<4.1?{mouth:'forced',brow:'calm',look:[.8,0]}:m0?{mouth:['talk','grin','talk','forced'][Math.floor(t*8)%4],brow:'up',look:[.8,.1]}:t<8.8?{mouth:'forced',brow:'calm',look:[.7,.3]}:t<10.6?{mouth:'forced',brow:'worried',look:[1,.4]}:{mouth:'sad',brow:'worried',look:[1,.6]};
 else f=t<14.5?{mouth:'talk',brow:'up',look:[.8,.1]}:t<15.3?{mouth:'small',brow:'worried',look:[.4,.9]}:t<17.6?{mouth:'flat',brow:t>15.8?'flat':'worried',look:[.6,.9]}:t<19.7?{mouth:'smile',brow:'calm',look:[.6,1]}:t<24.3?{mouth:t>21.6?'flat':'smile',brow:t>21.6?'flat':'calm',look:t>21.6?[1,-.1]:[.7,.8]}:m1?{mouth:['talk','small','talk','smile'][Math.floor(t*8)%4],brow:'calm',look:[1,-.1]}:t<27.5?{mouth:'smile',brow:'calm',look:[1,-.1]}:{mouth:'smile',brow:'calm',look:[.9,.6]};
 if(all)f={mouth:'small',brow:'up',look:[.4,-1]};if(blink(T,.3)&&!m0&&!m1)f.eyes='closed';
 const sh=b?sm(t,24,24.7):0,pu=b?sm(t,15.4,15.9)*(1-sm(t,16.9,17.4)):0,ma=sh>0?null:pu>.01?{at:[lerp(516,646,pu),lerp(548,512,pu)],hand:pu>.5?'stop':'rest',ha:pu>.5?-1.15:2.7}:{at:[516,548],hand:'rest',ha:2.7};
 seed(850);const M={x:470,y:310+Math.sin(T*1.6)*1.2,s:64,legs:{ft:9.6},...f,tilt:nod+(m0||m1?.025*Math.sin(t*5):0)};person('meera',{...M,arms:{L:{to:[-1.5,5.15]}}});
 // the small hand holding on to her kurta
 const grip=b?t<18.3:push<.1;if(grip){seed(842);person('anu',{...A,only:'arms',arms:{R:{at:[552,752+Math.sin(T*2.2)*1.5],hand:'hold',ha:3,force:1}}});for(const d of[0,12])pen([[540-d,742+d],[520-d,722+d*1.4],[514-d,700+d*2]],{w:2,p:.7})}
 if(!behind)body();
 if(!pushing)guestArm();
 if(ma){seed(851);person('meera',{...M,only:'arms',arms:{R:ma}})}else{seed(851);person('meera',{...M,only:'arms',arms:{R:{at:[lerp(516,ax-52,sh),lerp(548,ay+88,sh)],hand:'rest',ha:lerp(2.7,.1,sh),len:1.12}}})}
 // the hug
 if(near){seed(831);person('uncle',{...U,only:'arms',arms:{R:{at:[ax+22,ay+158],hand:'rest',ha:3,len:1.32}}})}
 if(k>.3){[[[[850,962],[800,925],[838,884],[806,846],[826,806]],24],[[[742,962],[790,930],[764,890],[790,858]],20]].forEach(([A,w],i)=>{const q=clamp((k-.3)*1.5);seed(870+i);inkArm(A,w,q)})}
 // glasses
 if(sp){const q=t-29.15,X=ux-60-q*40,G=Math.min(q,.42);let y=lerp(uy+20,905,(G/.42)**2),a=-.5-q*4;if(q>.42){const h=clamp((q-.42)/.3);y=905-46*Math.sin(Math.PI*h);a=-2.2+h*2.4}const xs=q>.72?1326:lerp(1360,1326,q/.72);seed(880);specs(xs,y,19,q>.72?.18:a)}
 // her words, the stem, the vine
 if(stem>.03){const kk=lerp(.5*stem,1,arch),PT=ROOT.concat(ARCH);seed(900);vineOn(PT,{gap:8,w:17,k:kk});const Q=resample(spline(PT,3),4),tip=Q[Math.min(Q.length-1,Math.floor(Q.length*kk))];if(kk<1){seed(901);for(const[a,l]of[[-1.2,28],[-1.9,26],[-1.55,38]])leaf2(tip[0],tip[1],a-arch*1.5,l,'#a8c98c')}if(arch>.98){seed(903);curl(590,520,1.9,20,1)}
  JS.forEach(([x,y,r],i)=>{const g=sm(t,FT(i),FT(i)+.5),o=g*(1+.18*Math.sin(Math.PI*g));if(g>.03){seed(910+i);glow(x,y,r*o*(1+.06*Math.sin(T*2.4+i)));jasmine(x,y,r*o,i*.8-(1-g))}});
  if(t>29)[[930,560],[640,470],[800,460],[930,740],[720,455]].forEach(([x,y],i)=>{const u=(T*.9+i*.37)%1;if(u<.6){seed(930+i);spark(x,y-u*14,10*Math.sin(Math.PI*u/.6))}})}
 if(b&&t>19.7&&t<26.8){const c=LY.graph;c.font='84px CB';const full=c.measureText("I'll do namaste.").width;let x=1000-full/2;seed(940);for(const[w,at]of[["I'll",19.75],['do',20.25],['namaste.',20.8]]){if(t>=at)text(w,x,112,84,{rot:-.006});x+=c.measureText(w+' ').width}const u=lin(t,19.9,21.5);if(u>.02)pen([[1000-full/2-8,136],[lerp(1000-full/2,1000,u),131],[lerp(1000-full/2,1000+full/2+8,u),134]],{layer:'coral',w:8,ta:.03,tb:.1});if(t>21.7){seed(941);capsule('Say',600,96)}}}
// what the earlier stories left on the windowsills
function sills(){const row=(f,c,fn)=>{const[x,y]=HOOK.cell(f,c);for(let i=0;i<7;i++){seed(420+i+f*20);leaf2(x+22+i*48,y+134,-1.57+(i%2?.7:-.7),20)}for(let i=0;i<7;i++){seed(430+i+f*20);fn(x+22+i*48,y+132-(i%2)*5,i%2?9:12,i)}};return{row}}
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(q){ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}
 if(t>=RW0-.1&&t<RW1){const n=Math.floor(t*6)%3;ctx.fillStyle='#43362e';for(let i=0;i<3;i++){ctx.globalAlpha=i===2-n?1:.32;const x=900+i*62,y=1002;ctx.beginPath();ctx.moveTo(x+46,y-32);ctx.lineTo(x+48,y+32);ctx.lineTo(x,y+1);ctx.closePath();ctx.fill()}ctx.globalAlpha=1}}
function draw(ctx,t){const T=Math.floor(t*12+1e-6)/12;setCam(...cam(t));seed(3);clearAll();const x0=CX-W/2/Z,x1=CX+W/2/Z;
 if(x1>20&&(t<2.6||t>35)){const late=t>35;HOOK.building(T,id=>id==='divya'||id==='sameer'||id==='meera'&&late?160+T:id==='meera'?Math.min(5.98,5.25+T*.6):id==='nikita'&&late?(t<37.5?8.9:t<39.4?6+(T-37.5)*.9:8.9):36+T);const s=sills();s.row(4,0,(x,y,r,i)=>morningGlory(x,y,r,i));s.row(3,1,(x,y,r,i)=>SAMEER.marigold(x,y,r,i));if(late)s.row(2,0,(x,y,r,i)=>jasmine(x,y,r,i))}
 if(x0<-20&&t>.4&&t<38){let st=T,b=0;if(T>=ST1&&T<RW1)st=T<RW0?ST1:lerp(ST1,ST0,ease((T-RW0)/(RW1-RW0-.1)));else if(T>=RW1)b=1;off(LX,0,()=>room(st,b,T))}
 compositeCam(ctx);chipAt(ctx,t)}
return{dur:DUR,V,CAPS,SRT,FLT:JS.map((_,i)=>FT(i)),RW:[RW0,RW1,ST1,ST0],draw,jasmine,sills}})();
