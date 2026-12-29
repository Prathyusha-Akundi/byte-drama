// Nikita and the question. The building at (0,0); the family dinner on a page to its right.
const NIKITA=(()=>{
const{ease,sm,lin,mix,off,blink}=DIVYA.kit,RX=1920,DUR=41.8;
const RW0=14,RW1=15.4,ST1=13.9,ST0=7.72; // rewind: film RW0..RW1 runs story ST1 back to ST0
const V=[['aunty',.45,.12,2.28],['nikita',3.6,.08,1.9],['cousin',5,0,1.85],['nikita',7.8,2.25,3.72],['narrator',10.5,.05,2.72],['nikita',16.8,4.05,7.18],['aunty',22.6,2.78,4.82],['nikita',25.2,7.5,8.72],['aunty',29.9,5.6,7],['narrator',32.6,3.36,6.68],['narrator',37.3,7.05,10.52]];
const CAPS=[[.45,2.7,"So when are you getting married?"],[3.6,4.98,"I actually think..."],[5,6.95,"She'll marry her laptop!"],[7.8,9.5,"It's okay, Aunty."],[10.5,13.4,"And she didn't say another word all evening."],[22.6,24.8,"Fine. Don't tell me."],[25.2,26.7,"Okay, Aunty."],[29.9,31.5,"...The left one."],[32.6,36,"Nobody's said a word about marriage for eleven minutes."],[37.3,39.25,"Oh, and Kavita's back."],[39.3,41.2,"From her 'work dinner'."]];
const SRT=CAPS.concat([[16.8,18.6,"I'm not discussing that today."],[18.65,20.1,"How's your knee, Aunty?"]]).sort((a,b)=>a[0]-b[0]);
const say=(t,i)=>{const[,at,a,b]=V[i];return t>=at+.03&&t<at+b-a-.1},talkM=t=>['talk','small','talk','grin'][Math.floor(t*8)%4];
const WN=HOOK.wc(1,1);
const KEY=[[0,...WN,4.5],[.5,...WN,4.55],[1.9,RX+640,480,1.45],[2.5,RX+660,480,1.45],[3.5,RX+1180,480,1.3],[4.9,RX+1190,480,1.32],[5.6,RX+1060,480,1.18],[7,RX+1070,480,1.18],[7.7,RX+1440,450,1.65],[9.1,RX+1440,450,1.7],[10.2,RX+960,540,1],[12.3,RX+960,540,1],[13.7,RX+1130,500,1.14],[15.3,RX+960,540,1],[15.5,RX+960,540,1],[16.4,RX+1010,540,1.06],[17.4,RX+960,540,1],[20.4,RX+960,540,1],[22.2,RX+965,520,1.07],[23.2,RX+960,540,1],[24.9,RX+960,540,1],[28.6,RX+960,540,1],[29.7,RX+800,540,1.14],[31.4,RX+800,540,1.14],[32.6,RX+930,540,1.03],[36,RX+930,540,1.05],[37.7,1290,800,2.25],[DUR,1290,795,2.38]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],d=Math.hypot(a[1]-b[1],a[2]-b[2]),k=ease((t-a[0])/(b[0]-a[0]));let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k)),q=k;if(d>900){q=clamp(((1/z-1/a[3])/(1/b[3]-1/a[3]))*.55+k*.45);z*=1-.3*Math.sin(Math.PI*k)}return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]}
// ---- props
function lotus(x,y,r,rot=0){const c=Math.cos(rot),s=Math.sin(rot),P=(a,l,w,col)=>{const T=[[0,0],[w,-.35*l],[w*.8,-.72*l],[0,-l],[-w*.8,-.72*l],[-w,-.35*l]].map(([u,v])=>{const p=u*Math.cos(a)-v*Math.sin(a),q=u*Math.sin(a)+v*Math.cos(a);return[x+(p*c-q*s)*r,y+r*.45+(p*s+q*c)*r]});obj(T,{fill:col,w:r>16?2.3:1.3,dx:1.5,dy:1.5})};
 for(const a of[-1.35,1.35])P(a,1.12,.26,'#e58fa6');for(const a of[-.9,.9])P(a,1.24,.3,'#eda3b6');for(const a of[-.45,.45])P(a,1.34,.32,'#f4bccb');P(0,1.36,.33,'#fad5de');blob(ell(x,y+r*.38,r*.2,r*.13),C.mustard,{over:true,dx:0,dy:0,amp:.3})}
function ringCard(x,y,rot){const c=Math.cos(rot),s=Math.sin(rot),H=(u,v)=>[x+u*c-v*s,y+u*s+v*c];obj([H(-70,-36),H(62,-40),H(70,34),H(-64,40)],{straight:true,fill:C.white,w:2.8});pen(ell(...H(0,8),20,17),{w:3.4,closed:true});obj([H(-12,-12),H(0,-24),H(14,-14),H(2,-3)],{straight:true,fill:'#bfe3ea',w:2.2})}
function wallClock(x,y,m){obj(ell(x,y,56),{fill:C.white,w:3.8});for(let i=0;i<12;i++){const a=i*TAU/12;line([x+Math.cos(a)*45,y+Math.sin(a)*45],[x+Math.cos(a)*50,y+Math.sin(a)*50],{w:2.4})}const A=m/60*TAU-1.57,B=(9+m/60)/12*TAU-1.57;line([x,y],[x+Math.cos(B)*25,y+Math.sin(B)*25],{w:5});line([x,y],[x+Math.cos(A)*40,y+Math.sin(A)*40],{w:3.4});ink(ell(x,y,4))}
// Aunty's knee, lifted beside her to show everyone
function knee(k,T){if(k<.02)return;const y=(1-k)*190,P=Q=>Q.map(([u,v])=>[u,Math.min(v+y,850)]);
 if(k>.35)obj(P([[486,800],[500,735],[545,682],[604,664],[655,690],[680,745],[688,800]]),{fill:'#c76a92',w:4,dx:6,dy:5});if(k>.6)pen(P([[548,712],[590,700],[628,722]]),{w:2.4,p:.6});if(k>.6)pen(P([[600,760],[636,748],[660,764]]),{w:2.4,p:.55});
 if(k>.9){const p=1+.08*Math.sin(T*7);for(const a of[-1.75,-1.25,-.75,-.25]){const c=Math.cos(a),n=Math.sin(a);line([606+c*82*p,738+n*88*p],[606+c*108*p,738+n*114*p],{w:5})}}}
const W0=[[500,400],[560,300],[640,200],[860,165],[1080,215],[1290,165],[1440,235]],W1=[[800,480],[930,330],[1060,300],[1230,370],[1350,480]],TB=[[-60,850],[180,862],[420,832],[650,866],[870,828],[1090,864],[1300,826],[1470,850],[1600,828]],TB2=[[1300,850],[1420,800],[1540,815],[1640,850]];
const ROOT=[[1322,872],[1308,740],[1336,610],[1306,470],[1326,340]],ARCH=[[1392,238],[1510,200],[1640,236],[1728,330]],FL=[[1318,800,28],[1322,700,22],[1326,600,32],[1308,500,22],[1312,400,30],[1346,292,22],[1410,226,34],[1510,200,24],[1606,218,34],[1690,282,24]],FT=i=>27+i*.16;
const LINE=[["I'm",16.8],['not',17.05],['discussing',17.25],['that',17.65],['today.',17.95],["How's",18.7],['your',18.95],['knee,',19.12],['Aunty?',19.35]],FULL=LINE.map(w=>w[0]).join(' ');
function room(t,b,T){
 const k=b?0:sm(t,9.4,13.6),tr=b?sm(t,15.5,16.9)*(1-sm(t,17.6,19.6)):0,stem=b?sm(t,17,19.2):0,arch=b?sm(t,26.6,28.8):0,warm=b?sm(t,27,28.8):0;
 const chat=!b&&(t<10||t>9.9),hush=b&&t>16.9&&t<30.2,lol=!b&&t>5.9&&t<9.6,far=!b&&t>=9.6;
 seed(1000);wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],mix('#e8d5cf','#b9b0ab',k),.8);if(warm>0){seed(1001);blob(ell(1520,480,300*warm,290*warm),'#ffe9a8',{over:true,dx:0,dy:0,amp:5,a:.6})}
 seed(1002);if(b||t>2.4)capsule('Intellectual',90,96);
 // how many times she has asked
 for(let i=0;i<4;i++)line([130+i*26,225],[134+i*26,300],{w:4.6});if(b||t>2.5)line([112,286],[lerp(112,230,b?1:lin(t,2.5,2.75)),lerp(286,238,b?1:lin(t,2.5,2.75))],{w:4.6});
 if(b){seed(1005);wallClock(960,250,30+11*sm(t,31.3,33.2))}
 if(k>0)[[W0,82,0],[W1,58,.12]].forEach(([A,w,d],i)=>{const q=clamp(k*1.15-d);if(q>.02){seed(1010+i);inkArm(A,w,q)}});
 if(tr>.02){seed(1014);inkArm([[500,400],[580,300],[720,235],[880,250],[1020,300]],62,.3+.7*tr)}
 // the two cousins
 const lean=b?sm(t,30.9,31.9):0,jig=lol?Math.sin(t*21)*3.5:0,c1=!b&&say(t,2);
 const cs=b?t<15.9?{mouth:'grin',eyes:'happy',look:[1,0],brow:'up'}:t<17.4?{mouth:'smile',look:[1,0],brow:'calm'}:lean>.2?{mouth:'small',look:[-1,1],brow:'worried'}:t<22.6?{mouth:'small',look:Math.floor(t*1.3)%2?[1,0]:[-1,0],brow:'up',eyes:'wide'}:t<28.8?{mouth:'small',look:t<25.1?[-1,0]:t<27?[1,0]:[1,-.5],brow:'up'}:{mouth:'small',look:[-1,.2],brow:'up'}:c1?{mouth:talkM(t),eyes:'open',look:[1,0],brow:'up'}:t<5?{mouth:'smile',eyes:'open',look:t<2.7?[-1,0]:[1,0],brow:'up'}:{mouth:far&&Math.floor(t*3)%3===0?'talk':'grin',eyes:far?'open':'happy',look:far?[.8,0]:[1,0],brow:'up'};
 const CO={x:800-70*lean,y:400+44*lean+jig,s:72,cut:5.4,...cs,tilt:-.1*(lol||c1?1:.3)-.22*lean+(c1?.04*Math.sin(t*7):0)};person('cousin',{...CO,arms:c1?{L:{to:[-1.7,4.7]}}:{L:{to:[-1.7,4.7]},R:{to:[1.7,4.7]}}});
 person('husband',{x:1090-90*lean,y:415+50*lean-jig,s:66,cut:5.6,...cs,...(c1?{mouth:'grin',eyes:'open',look:[-1,0]}:far?{look:[-.8,0],mouth:Math.floor(t*3+1)%3===0?'talk':'grin'}:{}),tilt:-.24*lean,over:{hair:'curly',top:'#a3b89a',mous:0},arms:{L:{to:[-1.7,4.7]},R:{to:[1.7,4.7]}}});
 if(c1)person('cousin',{...CO,only:'arms',arms:{R:{to:[2.75,2.5+.1*Math.sin(t*9)],hand:'point',ha:-.12}}});
 // Aunty; when offended she turns her whole chair to the wall
 const a0=!b&&say(t,0),a1=b&&say(t,6),a2=b&&say(t,8),turn=b?sm(t,24.3,24.9)*(1-sm(t,28.9,29.6)):0,away=turn>.5;
 let af;if(!b)af=a0||c1&&0?{mouth:talkM(t),brow:'up',look:[1,0]}:t<5?{mouth:'smile',brow:'up',look:[1,0]}:lol?{mouth:'grin',brow:'up',look:[1,0],eyes:'happy'}:{mouth:Math.floor(t*4)%4<2?'talk':'smile',brow:'up',look:[.8,0]};
 else af=t<17?{mouth:'smile',brow:'up',look:[1,0]}:t<18.7?{mouth:'small',brow:'up',look:[1,0],eyes:'wide'}:t<20.2?{mouth:'small',brow:'worried',look:[.8,.5]}:t<22.6?{mouth:'flat',brow:'angry',look:[1,0]}:a1?{mouth:['talk','flat','talk','small'][Math.floor(t*8)%4],brow:'angry',look:[1,0]}:t<28.9?{mouth:'flat',brow:t>27.2?'worried':'angry',look:t>27.2&&t<28.2?[.9,.1]:[1,-.4]}:a2?{mouth:['talk','small','talk','small'][Math.floor(t*7)%4],brow:'worried',look:[.8,.4]}:t<31.6?{mouth:'small',brow:'worried',look:[.9,.2]}:{mouth:Math.floor(t*4)%4<2&&t<35?'talk':'smile',brow:'worried',look:[.9,.7]};
 const ay=400+(a1?Math.sin(t*9)*2:0),ax=430-46*turn;
 if(b){seed(1030);box(ax-120+30*turn,560,34,240,{fill:'#b88a62',w:3})}
 const kn=b?sm(t,30.1,30.8):0,AU={x:ax,y:ay,s:88,cut:4.9,flip:away,...af,eyes:af.eyes||(blink(T,1.1)?'closed':'open'),tilt:(away?-.05:0)+(a0||a2?.03*Math.sin(t*6):0)};person('aunty',{...AU,arms:away?{L:{to:[.7,3.1],hand:'rest'},R:{to:[-.7,3.3],hand:'rest'}}:kn>.05?{L:{to:[-1.9,4]}}:!b&&t<5||b&&t<17?{L:{to:[-1.9,4]},R:{to:[2.7,2.5+(a0?.12*Math.sin(t*9):0)],hand:'point',ha:-.15}}:{L:{to:[-1.9,4]},R:{to:[1.9,4]}}});if(kn>.05){seed(1032);knee(kn,T);person('aunty',{...AU,only:'arms',arms:{R:{at:[lerp(597,585,kn),lerp(752,676,kn)],hand:'rest',ha:.5}}})}
 // Nikita
 const n0=!b&&say(t,1),n1=!b&&say(t,3),n2=b&&say(t,5),n3=b&&say(t,7),sh=b?0:sm(t,10.2,13.2);let f;
 if(!b)f=t<3.4?{mouth:t<2.6?'small':'smile',brow:'up',look:[-.9,t>2.3?.7:0]}:n0?{mouth:talkM(t),brow:'calm',look:[-.7,-.3]}:t<5.9?{mouth:'talk',brow:'up',look:[-.9,0]}:t<7.75?{mouth:'small',brow:'worried',look:[-.9,0]}:n1?{mouth:['talk','grin','talk','forced'][Math.floor(t*8)%4],brow:'up',look:[-.8,0]}:t<10?{mouth:'forced',brow:'calm',look:[-.8,0]}:{mouth:t<11?'flat':'sad',brow:'worried',look:[-.2,1],eyes:'tired'};
 else f=t<15.95?{mouth:'talk',brow:'up',look:[-.8,0]}:t<16.8?{mouth:'flat',brow:'flat',look:[-.5,.9]}:n2?{mouth:talkM(t),brow:'calm',look:[-1,0]}:t<20.4?{mouth:'smile',brow:'calm',look:[-1,0]}:t<22.6?{mouth:t>21.35&&t<21.85?'talk':'flat',brow:'worried',look:t>21.2?[-.9,0]:[-.4,.6]}:t<25.2?{mouth:'flat',brow:'worried',look:[-1,0]}:n3?{mouth:talkM(t),brow:'calm',look:[-1,0]}:t<29?{mouth:'smile',brow:'calm',look:t>27?[.1,-.8]:[-.7,.4]}:{mouth:t>31.4?'grin':'smile',brow:'up',look:[-1,.4]};
 const ns=88*(1-.17*sh),ny=400+78*sh,push=b?sm(t,16.6,17.3)*(1-sm(t,18.2,18.7)):0,pt=b?sm(t,18.6,19)*(1-sm(t,20,20.6)):0,N={x:1510,y:ny+Math.sin(T*1.8)*1.3,s:ns,cut:4.9,...f,eyes:f.eyes||(blink(T,2.6)&&!n2?'closed':'open'),tilt:(n0||n2||n3?.028*Math.sin(t*5):0)+.06*sh};
 person('nikita',{...N,arms:{R:{to:[1.8,4.6]},...(push>.05||pt>.05?{}:{L:{to:[-1.8,4.6]}})}});
 // table and dinner
 seed(1040);obj([[120,775],[1810,765],[1890,890],[50,905]],{straight:true,fill:C.wood,w:3.8});const done=b&&t>31.4;
 const pl=(x,y,r)=>done?(obj(ell(x,y,r,r*.27),{fill:C.steel,w:2.8}),pen(ell(x,y,r*.74,r*.18),{w:1.7,closed:true})):plate(x,y,r);
 pl(330,835,94);pl(690,825,80);pl(1590,832,94);bowl(960,815,64,C.steel,done?'#b9bec1':'#e0a93c');bowl(840,850,44,'#b7674c',done?'#a45c44':'#c98f63');
 const inp=b?1:sm(t,2.1,3.2),back=b?sm(t,17.05,18.2):0;if(inp>.01&&!(b&&t>30)){seed(1045);ringCard(lerp(lerp(500,1204,inp),560,back),830-6*Math.sin(Math.PI*back),lerp(-.2,-.04,inp)-.1*back)}
 if(push>.05||pt>.05){seed(1046);person('nikita',{...N,only:'arms',arms:{L:pt>push?{to:[-2.5,lerp(4,2.7,pt)],hand:'point',ha:3.05,th:-1}:{at:[lerp(1400,1262,push),lerp(790,812,push)],hand:'rest',ha:3,th:-1}}})}
 if(k>.05){seed(1050);inkArm(TB,80,clamp((k-.05)*1.12));if(k>.8){seed(1051);inkArm(TB2,34,clamp((k-.8)*4.6))}}
 if(tr>.02){seed(1052);inkArm([[-60,850],[180,862],[420,832],[650,862],[840,836],[1010,850]],64,.35+.65*tr)}
 // what she was going to say, and what happened to it
 if(!b&&t>3.6){const p=lin(t,3.6,3.85),g=p*(1+.12*Math.sin(Math.PI*p))*(1-.25*sm(t,9.4,10.4));if(t<10.4){seed(1060);bubble(1300-150*g,300-110*g,300*g,110*g,[[1390,298],[1420,292],[1440,330]]);if(p>.9){text(t<3.95?'I':t<4.35?'I actually':'I actually think...',1300-130*g,300-44*g,40*g,{rot:0});if(t>5.75){const n=Math.ceil(26*lin(t,5.75,6.9));if(n>1)pen(Array.from({length:n},(_,i)=>[1300+(-135+i*11)*g,300-(i%2?82:20)*g]),{w:3.2,wob:3})}}}
  if(lol)for(const[at,s,x,y,z,r]of[[6.1,'ha ha!',905,262,44,-.12],[6.5,'ha!',1012,305,38,.1],[6.9,'ha ha ha!',610,235,50,-.06]])if(t>at)text(s,x,y+Math.sin(t*9+x)*3,z*lin(t,at,at+.15),{rot:r})}
 // her words, the stem, the vine
 if(stem>.03){const PT=ROOT.concat(ARCH),kk=lerp(.52*stem,1,arch);seed(1070);vineOn(PT,{gap:8,w:22,k:kk});const Q=resample(spline(PT,3),4),tip=Q[Math.min(Q.length-1,Math.floor(Q.length*kk))];if(kk<1){seed(1071);for(const[a,l]of[[-1.2,36],[-1.9,34],[-1.55,48]])leaf2(tip[0],tip[1],a+arch*2.2,l,'#a8c98c')}if(arch>.98){seed(1073);curl(1728,330,1.1,24,-1)}
  FL.forEach(([x,y,r],i)=>{const g=sm(t,FT(i),FT(i)+.55),o=g*(1+.16*Math.sin(Math.PI*g));if(g>.03){seed(1080+i);glow(x,y,r*o*(1+.06*Math.sin(T*2.4+i)));lotus(x,y,r*o,(i%2?.25:-.2)*(i<6?1:.6))}});
  if(t>28.8)[[1240,420],[1440,150],[1580,140],[1770,240],[1250,640]].forEach(([x,y],i)=>{const u=(T*.9+i*.37)%1;if(u<.6){seed(1100+i);spark(x,y-u*16,12*Math.sin(Math.PI*u/.6))}})}
 if(b&&t>16.8&&t<22.5){const c=LY.graph;c.font='66px CB';const full=c.measureText(FULL).width,x0=1800-full;let x=x0;seed(1110);for(const[w,at]of LINE){if(t>=at)text(w,x,118,66,{rot:-.005});x+=c.measureText(w+' ').width}const u=lin(t,16.9,19.7);if(u>.02)pen([[x0-6,141],[lerp(x0,x0+full*.5,u),137],[lerp(x0,1808,u),139]],{layer:'coral',w:6.5,ta:.03,tb:.1})}
 if(b&&t>20.8&&t<28.9){seed(1112);capsule('Stay',380,96)}
}
// ---- outside: the scooter comes home
function street(t,T){const q=ease((t-35.8)/2.6),x=lerp(1860,1545,q),y=952,on=t<39.2;if(on){seed(1150);blob([[x-52,y-52],[x-620,y-250],[x-640,y+6],[x-60,y-34]],'#fff0b8',{over:true,dx:0,dy:0,amp:2,a:.42})}
 const s=13,b=on&&t<38.3?Math.sin(t*26)*.7:0;seed(1155);for(const d of[-34,34])obj(ell(x+d,y-13,13),{fill:'#6b625d',w:2.4});
 person('kavita',{x:x+17,y:y-94+b,s,cut:4.4,look:t>38.8?[-.6,-.8]:[-1,0],mouth:t>38.8?'flat':'small',brow:t>38.8?'worried':'calm',arms:{L:{to:[-1.6,3]}}});
 person('arjun',{x:x-9,y:y-96+b,s,cut:4.6,look:[-1,t>38.8?-.6:0],mouth:'smile',brow:'calm',arms:{L:{to:[-2.4,2.9],hand:'hold'}}});
 obj([[x-46,y-60],[x-38,y-62],[x-26,y-26],[x-4,y-22],[x+4,y-40],[x+44,y-42],[x+52,y-20],[x+36,y-12],[x-36,y-12],[x-42,y-30]],{fill:'#d9705f',w:2.6});line([x-50,y-64],[x-34,y-66],{w:3.4});obj(ell(x-46,y-54,5),{fill:on?'#fff0b8':C.white,w:1.8});
 if(t<39.4)for(const[u,v,c]of[[x+17,y-98+b,'#f6e3a0'],[x-9,y-100+b,'#b3a4dc']]){const H=[];for(let i=0;i<=12;i++){const a=Math.PI+i/12*Math.PI;H.push([u+Math.cos(a)*15,v+2+Math.sin(a)*15])}obj(H.concat([[u+15,v+6],[u-15,v+6]]),{fill:c,w:2})}}
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(q){ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}
 if(t>=RW0-.1&&t<RW1){const n=Math.floor(t*6)%3;ctx.fillStyle='#43362e';for(let i=0;i<3;i++){ctx.globalAlpha=i===2-n?1:.32;const x=900+i*62,y=1002;ctx.beginPath();ctx.moveTo(x+46,y-32);ctx.lineTo(x+48,y+32);ctx.lineTo(x,y+1);ctx.closePath();ctx.fill()}ctx.globalAlpha=1}}
function draw(ctx,t){const T=Math.floor(t*12+1e-6)/12;setCam(...cam(t));seed(3);clearAll();const x0=CX-W/2/Z,x1=CX+W/2/Z;
 if(x0<1900&&(t<2.4||t>35.8)){const late=t>35.8;HOOK.building(T,id=>id==='kavita'?null:id==='divya'||id==='sameer'||id==='meera'||id==='nikita'&&late?160+T:id==='nikita'?Math.min(8.8,6+T*1.3):36+T);const s=ANU.sills();s.row(4,0,(x,y,r,i)=>morningGlory(x,y,r,i));s.row(3,1,(x,y,r,i)=>SAMEER.marigold(x,y,r,i));s.row(2,0,(x,y,r,i)=>ANU.jasmine(x,y,r,i));if(late){s.row(1,1,(x,y,r)=>lotus(x,y,r));street(t,T)}}
 if(x1>RX+30&&t>.4&&t<37.8){let st=T,b=0;if(T>=ST1&&T<RW1)st=T<RW0?ST1:lerp(ST1,ST0,ease((T-RW0)/(RW1-RW0-.1)));else if(T>=RW1)b=1;off(RX,0,()=>room(st,b,T))}
 compositeCam(ctx);chipAt(ctx,t)}
return{dur:DUR,V,CAPS,SRT,FLT:FL.map((_,i)=>FT(i)),RW:[RW0,RW1,ST1,ST0],draw,lotus,street}})();
