// "Why they say it" + Divya's dinner. One page: the building (0,0), a row of people to its right, Divya's dining room below.
const DIVYA=(()=>{
const ease=x=>{x=clamp(x);return x*x*x*(x*(x*6-15)+10)},sm=(t,a,b)=>ease((t-a)/(b-a)),lin=(t,a,b)=>clamp((t-a)/(b-a));
const mix=(a,b,k)=>{const A=hex(a),B=hex(b);return'#'+A.map((v,i)=>Math.round(lerp(v,B[i],k)).toString(16).padStart(2,'0')).join('')};
const off=(dx,dy,fn)=>{for(const n in LY){LY[n].save();LY[n].translate(dx,dy)}fn();for(const n in LY)LY[n].restore()};
const lerpP=(A,B,k)=>A.map((p,i)=>[lerp(p[0],B[i][0],k),lerp(p[1],B[i][1],k)]);
const blink=(t,o)=>(t+o)%3.7>3.55;
// voice: file, start in the film, clip in/out
const V=[['narrator',.5,.05,6.35],['narrator',7.7,6.86,10.3],['narrator',12.5,10.67,12.35],['boss',18.3,0,1.9],['okay',20.94,.015,1.2],['narrator',26.9,12.72,14.35],['narrator',33.1,14.69,15.45],['narrator',34.1,15.52,16.3],['divya',39.2,0,3.52],['boss',43.5,2.62,4.4],['narrator',47,16.69,19.75],['narrator',52.3,20.08,24.48]];
const say1=(t,i)=>{const[,at,a,b]=V[i];return t>=at+.03&&t<at+b-a-.1};
const talkM=(t,a='talk',b='small')=>[a,b,a,'grin'][Math.floor(t*8)%4];
const CAPS=[[.7,2.9,"To be fair, it does work."],[3.1,7.1,"You say 'it's okay', and everyone thinks you're so sweet."],[7.7,9.55,"And no just feels rude, doesn't it?"],[9.65,11.3,"Kind of selfish."],[12.5,14.4,"But then your stomach does this."],[18.3,20.3,"Divya, quick one. Two minutes?"],[21,22.4,"It's okay!"],[26.9,28.9,"It was not two minutes."],[33.1,34,"Okay, wait."],[34.1,35.2,"Let's go back."],[43.5,45.4,"Okay. Tomorrow is fine."],[47,48.25,"That's a boundary."],[48.3,50.6,"She just told him what she's going to do."],[52.3,54.75,"And upstairs, it's noodles for dinner."],[54.85,57.2,"It's been noodles since March, actually."]];
const SRT=CAPS.concat([[39.2,42.9,"I'm having dinner. I'll look at it first thing tomorrow morning."]]).sort((a,b)=>a[0]-b[0]);
const RX=1920,DY=1180,DUR=58.4,RW0=33.95,RW1=36.6,ST1=32.9,ST0=20.75; // rewind: film time RW0..RW1 runs story time ST1 back to ST0
const KEY=[[0,960,543,1.04],[2.9,960,500,1.22],[4,RX+960,520,1],[11.2,RX+960,540,1.05],[12.6,1130,DY+590,2.05],[14.7,1130,DY+600,2.15],[16.1,960,DY+520,1],[23,960,DY+520,1],[30,985,DY+525,1.05],[36.7,985,DY+525,1.05],[38.4,962,DY+520,1.01],[43.2,962,DY+520,1.01],[45.4,960,DY+520,1],[50.9,960,DY+520,1],[52.5,...HOOK.wc(4,0),3.3],[53.6,...HOOK.wc(3,1),4.3],[DUR,...HOOK.wc(3,1),4.6]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],d=Math.hypot(a[1]-b[1],a[2]-b[2]),k=ease((t-a[0])/(b[0]-a[0]));let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k));if(d>900)z*=1-.22*Math.sin(Math.PI*k);
 let x=lerp(a[1],b[1],k),y=lerp(a[2],b[2],k);if(i===13){const q=(1/z-1/a[3])/(1/b[3]-1/a[3]);x=lerp(a[1],b[1],clamp(q*.5+k*.5));y=lerp(a[2],b[2],clamp(k))}return[x,y,z]}
// ---- page 2: everyone else, delighted, then not
const heart=(x,y,r,a=0)=>{const P=[];for(let i=0;i<26;i++){const q=i/26*TAU,u=16*Math.sin(q)**3/17,v=-(13*Math.cos(q)-5*Math.cos(2*q)-2*Math.cos(3*q)-Math.cos(4*q))/17;P.push([x+(u*Math.cos(a)-v*Math.sin(a))*r,y+(u*Math.sin(a)+v*Math.cos(a))*r])}obj(P,{fill:'#e58fa6',w:2.4,dx:3,dy:2})};
function row(t){const no=t>=7.75,d=sm(t,7.6,8.8);seed(40);wash([[60,150],[900,90],[1860,140],[1885,560],[1850,900],[900,935],[70,900],[40,500]],mix('#f3ddb0','#cfc6bb',d),.85);
 const W5=[['aunty',300,372,72],['boss',630,350,70],['uncle',975,352,74],['isha',1310,372,70],['vicky',1625,356,72]];
 const ik=lin(t,8.4,11.6);if(ik>0){seed(61);inkArm([[1010,900],[1100,700],[1010,520],[1130,330],[1080,170]],86,ik);seed(62);inkArm([[560,900],[470,720],[480,520],[420,360],[470,190]],78,clamp(ik*1.1-.1));seed(63);inkArm([[1500,900],[1470,700],[1480,480],[1420,300]],70,clamp(ik*1.2-.2))}
 W5.forEach(([id,x,y,s],i)=>{const f=t>=7.75+i*.13,hop=f?0:-Math.abs(Math.sin(t*4.2+i*1.3))*9*lin(t,3.4,4);
  person(id,{x,y:y+hop,s,cut:6,look:f?[0,.1]:[(2-i)*.25,.2],mouth:f?(i%2?'flat':'sad'):(i%2?'smile':'grin'),brow:f?'angry':'up',eyes:f?(blink(t,i*.7)?'closed':'open'):(i===0||i===3?'happy':blink(t,i)?'closed':'open'),tilt:f?0:.06*Math.sin(t*2.4+i*2),
   arms:f?{L:{to:[.72,3.25],hand:'rest',ha:-.25},R:{to:[-.72,3.05],hand:'rest',ha:3.3,th:-1}}:{L:{to:[-.28,2.95],hand:'rest',ha:-.7},R:{to:[.3,2.95],hand:'rest',ha:-2.4,th:-1}}})});
 seed(77);obj([[60,742],[1860,736],[1872,905],[50,912]],{straight:true,fill:C.wood,w:3.8});for(let i=1;i<9;i++)line([60+i*203,741],[58+i*203,908],{w:2,p:.6});line([56,775],[1864,769],{w:2.2});
 if(ik>0){seed(66);inkArm([[1000,1130],[980,980],[880,850],[700,800],[420,850],[190,800]],70,clamp(ik*1.1-.05));seed(67);inkArm([[1020,1130],[1040,980],[1140,840],[1330,815],[1560,860],[1760,810]],70,clamp(ik*1.1-.05))}
 for(let i=0;i<13;i++){const t0=4+i*.24,x=230+(i*397%1480),q=t-t0;if(q<0)continue;const drop=Math.max(0,t-7.75-i*.03),y=330-Math.min(q,1.6)*95*(1-Math.min(q,1.6)*.2)+Math.sin(t*2+i)*6+drop*drop*900,r=17+(i*7%14);if(y>1000)continue;seed(200+i);heart(x+Math.sin(t*1.6+i*2)*8,y-(i%3)*20,r*sm(q,0,.3),.2*Math.sin(t*2+i))}}
// ---- page 3: the dining room
const BB=[[1475,250],[1600,170],[1840,180],[1885,420],[1850,690],[1680,760],[1510,690],[1460,470]],BO=[[1405,260],[1580,150],[1870,150],[1905,420],[1885,740],[1690,825],[1450,760],[1385,480]],BC=[[1300,430]];
const steam2=(x,y,h,t,p)=>{if(p<.05)return;for(const k of[-26,0,26])pen([0,1,2,3].map(i=>[x+k+Math.sin(i*1.9-t*2.6+k)*9,y-h*i/3*p]),{w:2.4,p:.8*p,tb:.5})};
function clock(x,y,r,h){obj(ell(x,y,r),{fill:C.white,w:3.4});for(let i=0;i<12;i++){const a=i*TAU/12;line([x+Math.sin(a)*r*.78,y-Math.cos(a)*r*.78],[x+Math.sin(a)*r*.9,y-Math.cos(a)*r*.9],{w:2.2})}const a=h*TAU/12,m=(h%1)*TAU;line([x,y],[x+Math.sin(a)*r*.48,y-Math.cos(a)*r*.48],{w:5});line([x,y],[x+Math.sin(m)*r*.72,y-Math.cos(m)*r*.72],{w:3.2});ink(ell(x,y,4))}
function knot(x,y,k,sz){const P=[],n=Math.floor(150*k);if(n<4)return;for(let i=0;i<n;i++){const a=i*.47,r=sz*(.45+.55*vn(i*.21,3))*(.6+.4*Math.sin(i*.13));P.push([x+Math.cos(a)*r*1.15,y+Math.sin(a*1.13+.5)*r])}pen(P,{w:3.4,ta:.01,tb:.02,wob:.5})}
const ARMS=[[[1500,400],[1410,300],[1320,215],[1130,190],[930,235],[760,205],[690,215]],[[1500,620],[1330,560],[1240,640],[1130,600],[960,640]],[[1530,220],[1380,150],[1220,120],[1090,140]]];
const FL=[[1392,742,36,.2],[1410,650,27,.4],[1366,584,44,.7],[1432,520,28,.5],[1404,440,38,0],[1366,380,28,.1],[1330,296,50,.4],[1262,262,27,.2],[1196,226,40,.9],[1124,196,28,.8],[1050,214,46,.1],[926,254,36,.6]];
function dinner(t,b,T){ // t: story time, b: 0 before the rewind, 1 after it; T: film time, for small living movement
 const ink=b?0:sm(t,22,29.8)*.999,try1=b?sm(t,36.8,38.7)*(1-.62*sm(t,40,41))*(1-sm(t,44.6,45.6)):0,ring=b?sm(t,36.9,37.9)*(1-sm(t,44.6,45.8)):sm(t,21.9,23.3);
 const boss=b?1:sm(t,17.5,18.1),stem=b?sm(t,39.35,41.7):0,arch=b?sm(t,45.1,48.3):0,done=b&&t>45.2,pick=b?1-sm(t,45.2,45.8):sm(t,17,17.5)*(1-sm(t,30.6,31.2)),asleep=!b&&t>=26.4,cold=b?0:sm(t,23.5,27.5),warm=b?sm(t,45.6,47.4):0;
 seed(300);wash([[60,130],[900,70],[1860,120],[1880,560],[1850,900],[900,930],[70,900],[40,500]],mix(C.wall,'#c4bbb1',ink),.85);
 if(warm>0){seed(301);blob(ell(1120,480,330*warm,310*warm),'#ffe9a8',{over:true,dx:0,dy:0,amp:5,a:.55})}
 seed(302);if(t>17.4||b)capsule('Time',90,96);nightWindow(130,220,250,300,true);
 seed(303);clock(575,205,56,b?9.1:9.08+sm(t,22.6,30.2)*1.18+ .02*lin(t,14,22));
 if(ink>0)ARMS.forEach((A,i)=>{const k=clamp(ink*1.15-i*.08);if(k>.02){seed(310+i);inkArm(A,[92,96,44][i],k)}});
 if(try1>.02){seed(315);inkArm([[1520,330],[1425,270],[1330,210],[1200,200]],70,.3+.7*try1);seed(316);inkArm([[1520,620],[1430,610],[1330,650],[1240,620]],70,.3+.7*try1)}
 // boss, in his own cloud
 if(boss>.01){const ctr=[1690,470],g=P=>P.map(p=>[lerp(ctr[0],p[0],boss),lerp(ctr[1],p[1],boss)]),B=spline(g(BB),5,true);seed(320);if(ring>.01)blob(spline(g(lerpP(BB,BO,ring)),5,true),INK,{over:true,dx:0,dy:0,amp:7,a:1});seed(321);blob(B,mix('#a9c4e2','#6f86a8',ring),{dx:0,dy:0,amp:5,a:.95,over:true});
  const gone=!b&&t>30.8;clipTo(B,()=>{const sp=b?say1(T,9):(say1(t,3)||(t>23&&t<30.2));if(!gone){person('boss',{x:1685,y:365+Math.sin(T*2)*1.5,s:62,cut:8,look:[-1,0],mouth:sp?talkM(t):b&&t>45.4?'smile':'small',brow:b&&t>39&&t<43.4?'up':sp?'up':'calm',eyes:b&&t>40&&t<43.2?'wide':blink(T,.4)?'closed':'open',tilt:sp?.03*Math.sin(t*5):0,arms:{L:b&&t>45.5?{to:[-1.6,5.1]}:{to:[-1.12,.5],hand:'hold',ha:-1.4,th:-1},R:{to:[1.6,5.1]}}});seed(322);if(!(b&&t>45.5))phone(1608,372,86,-.12)}})}
 // husband
 person('husband',{x:520,y:430+Math.sin(T*1.7)*1.2,s:74,cut:4.6,look:[b&&t>45?.9:t<17&&t>14.4?1:.9,t<17?.3:0],mouth:b?(t>45?'smile':'small'):t>23?'sad':t>17?'flat':'small',brow:b?(t>40?'up':'worried'):t>17?'worried':'calm',eyes:blink(T,1.1)?'closed':(!b&&t>27)?'tired':'open',arms:{L:{to:[-1.5,4.2]},R:{to:[1.5,4.2]}}});
 // ishaan
 if(!asleep){const sad=!b&&t>15.9,nod=!b?sm(t,24,26.3):0,up=b?t>46.2:!sad;const hy=b?t:0;person('ishaan',{x:752,y:560+nod*34+Math.sin(T*2.1)*1,s:62,cut:3.6-nod*.4,look:b&&t>38&&t<46?[1,-.4]:t>14.6&&t<17&&!b?[1,.5]:[1,-.3],mouth:b?(t>45.6?'grin':'small'):sad?'sad':'smile',brow:sad&&!b?'worried':'up',tilt:nod*.32,eyes:nod>.55?'closed':nod>.2?'tired':blink(T,2.2)?'closed':b&&t>40&&t<45?'wide':'open',arms:{L:{to:[-1,2.6]},R:up?{to:[1.5,1.9],hand:'hold',ha:-1.2}:{to:[1.35,3],hand:'rest',ha:.6}}});seed(330);if(up){line([848,640],[862,560],{w:5});obj(ell(865,542,12,20,.15),{fill:C.steel,w:2.6})}}
 // divya
 const sp0=!b&&say1(t,4),sp1=b&&say1(T,8),bob=Math.sin(T*2)*1.2,long=!b&&t>23.2&&t<30.4,dx=b?lerp(1100,1110,1):1100;
 let f;if(!b){if(t<14.4)f={mouth:'forced',brow:'worried',look:[0,.3]};else if(t<17)f={mouth:'small',brow:'worried',look:[.9,.9]};else if(t<20.35)f={mouth:'flat',brow:'worried',look:[.7,0]};else if(t<21.03)f={mouth:'talk',brow:'worried',look:[.6,0]};else if(sp0)f={mouth:['talk','grin','talk','forced'][Math.floor(t*8)%4],brow:'up',look:[.5,0]};else if(long)f={mouth:['forced','forced','talk','forced'][Math.floor(t*1.6)%4],brow:'worried',look:t>27?[-.7,.6]:[.4,.2],eyes:t>26?'tired':'open'};else if(t<30.4)f={mouth:'forced',brow:'calm',look:[.4,0]};else f={mouth:'sad',brow:'worried',eyes:'tired',look:[-1,.8]}}
 else{if(t<37.35)f={mouth:'talk',brow:'worried',look:[.6,0]};else if(t<37.9)f={mouth:'flat',brow:'worried',look:[.6,.1]};else if(t<38.85)f={mouth:'small',brow:'calm',look:[-1,.7]};else if(sp1)f={mouth:talkM(t,'talk','small'),brow:'calm',look:[.7,0]};else if(t<45.2)f={mouth:'flat',brow:t>44.6?'calm':'up',look:[.8,0]};else f={mouth:t>48.6&&Math.floor(t*3)%2?'small':'smile',brow:'calm',look:t>48.4&&t<49.5?[.1,.9]:[-.8,.3]}}
 if(!f.eyes)f.eyes=blink(T,0)&&!sp0&&!sp1&&!(b&&t<37.3)?'closed':'open';if(b&&t<37.35)f.eyes='wide';
 const eat=b&&t>47.8?.5-.5*Math.cos((t-47.8)*2.7):0,R=pick>.02?{to:[lerp(1.5,1.12,pick),lerp(3.8,.45,pick)],hand:'hold',ha:lerp(.2,-1.75,pick)}:b&&t>47.8?{to:[lerp(1.15,.62,eat),lerp(4,2.0,eat)],hand:'hold',ha:lerp(-2.6,-2.3,eat)}:{to:[1.45,3.8]};
 person('divya',{x:dx,y:400+(done?14:0)+bob,s:84,cut:5,...f,tilt:sp0||sp1?.025*Math.sin(t*5):long?.04:0,arms:{L:{to:[-1.45,3.8]},R}});
 seed(340);const ph=[lerp(1265,dx+106,pick),lerp(812,415+bob,pick),lerp(66,112,pick),lerp(1.45,.14,pick)];if(pick>.02)phone(...ph);
 if(b&&t>47.8){const hx=dx+R.to[0]*84,hy=414+bob+R.to[1]*84;line([hx-14,hy-10],[hx-46,hy-30],{w:5});obj(ell(hx-56,hy-37,17,11,.55),{fill:C.steel,w:2.4})}
 const kn=(b?1-sm(t,40,41.2):sm(t,12.5,14.2)),ks=b?52:t<18?46:46+sm(t,22,30)*22;if(kn>.02){seed(341);clipTo(rect(dx-104,565,208,182,0),()=>knot(dx,672,kn,ks))}
 if(!b&&t>13.2&&t<17.4){seed(342);const a=sm(t,13.2,13.6);clipTo(rect(1310,440,320*a,90,0),()=>{capsule('Notice',1330,500)});pen([[1350,524],[1310,590],[1196,652]],{w:3.4});pen([[1222,622],[1194,653],[1232,656]],{w:3.4})}
 if(ink>.25){seed(343);inkArm([[1236,470],[1290,560],[1230,640],[1180,745]],40,clamp((ink-.25)*1.6))}
 seed(350);DIV.table();
 if(ink>.05){seed(351);inkArm([[1640,790],[1500,800],[1330,840],[1190,772],[1010,850],[850,800],[690,842],[560,826]],78,clamp(ink*1.1-.05))}
 if(try1>.02){seed(352);inkArm([[1640,790],[1520,806],[1440,826],[1330,796]],56,.2+.7*try1)}
 seed(353);plate(430,808,92);seed(354);if(!asleep)plate(790,806,76);seed(355);plate(1080+(b?20:0),804,98);seed(356);bowl(615,795,62,C.steel,mix('#e0a93c','#a98a58',cold));
 if(pick<=.02){const buzz=!b&&t>14.6&&t<17?(Math.floor(t*12)%2?3:-3)*((t-14.6)%1.2<.75):0;seed(357);phone(1265+buzz,812,66,1.45,!b&&t>14.6&&t<17?{face:'#dff0fa'}:{});if(buzz)for(const[x,y,a]of[[1222,776,-2.5],[1312,778,-.6],[1268,764,-1.57]])pen([[x,y],[x+Math.cos(a)*16,y+Math.sin(a)*16]],{w:3,straight:true})}
 if(!b&&t>15.95){seed(359);if(!asleep){line([835,838],[905,826],{w:5});obj(ell(921,823,18,10,-.15),{fill:C.steel,w:2.4})}}
 steam2(615,770,120,T,1-cold);steam2(1080,780,90,T,1-cold);
 if(ink>.6){seed(358);inkArm([[1210,830],[1150,790],[1080,812],[1030,796]],34,clamp((ink-.6)*2.5))}
 if(asleep){const br=Math.sin(T*2.2)*2.5;clipTo(rect(640,540,360,256,0),()=>person('ishaan',{x:800,y:712+br*.5,s:62,cut:1.45,tilt:.5,mouth:'small',brow:'calm',eyes:'closed',arms:{}}));seed(360);obj([[690,800],[720,762-br*.4],[800,770-br*.4],[880,752],[930,790],[900,818],[720,822]],{fill:'#a9c77c',w:3})}
 // the vine
 const ST=[[1384,866],[1402,740],[1368,600],[1394,450],[1352,320]],AR=[[1240,238],[1090,212],[950,236],[872,312]];
 if(stem>.03){const full=.5,k=lerp(full*stem,1,arch);seed(370);vineOn(ST.concat(AR),{gap:arch>0?8:8,w:22,k});
  const Q=resample(spline(ST.concat(AR),3),4),tip=Q[Math.min(Q.length-1,Math.floor(Q.length*k))];if(k<1){seed(371);for(const[a,l]of[[-1.2,34],[-1.9,32],[-1.55,44]]){const g=arch>.02?Math.PI*-.5*0:0;leaf2(tip[0],tip[1],a-arch*1.5+g,l,'#a8c98c')}}
  if(arch>.45){seed(372);vineOn([[1376,640],[1440,560],[1424,440],[1450,350]],{w:10,gap:9,k:sm(arch,.35,1)})}
  if(arch>.98){seed(373);curl(872,312,1.9,26,1);curl(1450,350,-1.3,20,1)}
  FL.forEach(([x,y,r,q],i)=>{const g=sm(t,45.9+i*.2,46.5+i*.2),o=g*(1+.18*Math.sin(Math.PI*g));if(g>.03){seed(380+i);glow(x,y,r*o*(1+.06*Math.sin(T*2.4+i)));morningGlory(x,y,r*o,q-(1-g)*1.6)}});
  const sk=t<43?[[1330,250],[1424,300],[1320,690],[1440,560]]:[[1290,420],[1000,290],[1270,190],[850,250],[1320,680],[1130,280]];sk.forEach(([x,y],i)=>{const u=(T*.9+i*.37)%1;if(u<.6&&(t<43?stem>.6:t>47)){seed(395+i);spark(x,y-u*16,12*Math.sin(Math.PI*u/.6))}})}
 if(b&&t>39.2&&t<45.7){const words=[["I'm",39.3],['having',39.5],['dinner.',39.85],["I'll",40.55],['look',40.8],['at',40.95],['it',41.05],['first',41.3],['thing',41.6],['tomorrow',41.85],['morning.',42.2]];const c=LY.graph;c.font='60px CB';let x=250,y=112;seed(399);const full=words.map(w=>w[0]).join(' '),wd=c.measureText(full).width;for(const[w,at]of words){if(t>=at)text(w,x,y,60,{rot:-.006});x+=c.measureText(w+' ').width}const u=lin(t,39.3,42.7);if(u>.02)pen([[244,y+22],[lerp(244,250+wd*.5,u),y+18],[lerp(244,258+wd,u),y+20]],{layer:'coral',w:6,ta:.03,tb:.1})}}
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(q){ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}
 if(t>=RW0-.1&&t<RW1){const n=Math.floor(t*6)%3;ctx.fillStyle='#43362e';for(let i=0;i<3;i++){ctx.globalAlpha=i===2-n?1:.32;const x=1530+i*62,y=1002;ctx.beginPath();ctx.moveTo(x+46,y-32);ctx.lineTo(x+48,y+32);ctx.lineTo(x,y+1);ctx.closePath();ctx.fill()}ctx.globalAlpha=1}}
// pacing: story time (everything above) -> film time. Speech keeps its speed; each silent stretch [from, to, new length] is squeezed.
const GAPS=[[0,.7,.35],[7.05,7.7,.35],[11.14,12.5,.8],[14.18,18.3,2.6],[20.2,21,.45],[22.15,26.9,2.7],[28.53,33.1,2.4],[34.88,36.6,1.3],[36.6,39.2,1.5],[42.72,43.5,.4],[45.28,47,.9],[50.06,52.3,1.2],[56.7,DUR,.9]];
const WARP=(()=>{const O=[0],N=[0];const push=(o,n)=>{if(o>O[O.length-1]+1e-6){O.push(o);N.push(n)}};for(const[a,b,l]of GAPS){push(a,N[N.length-1]+a-O[O.length-1]);push(b,N[N.length-1]+l)}return{O,N}})();
const story=u=>{const{O,N}=WARP;let i=0;while(i<N.length-2&&u>=N[i+1])i++;return O[i]+(u-N[i])*(O[i+1]-O[i])/(N[i+1]-N[i])};
function draw(ctx,u){const t=story(u),T=story(Math.floor(u*12+1e-6)/12);setCam(...cam(t));seed(3);clearAll();const x0=CX-W/2/Z,x1=CX+W/2/Z,y0=CY-H/2/Z,y1=CY+H/2/Z;
 if(x0<1900&&y0<1060&&(t<4.2||t>50.8)){const ord=['tanvi','nikita','kavita','meera','sameer','divya'],tm=t<20?id=>T>=.35+ord.indexOf(id)*.13?17+T:36+T:id=>id==='divya'||id==='sameer'?100+T:36+T;HOOK.building(T,tm);if(t>50.8){const[x,y]=HOOK.cell(4,0);for(let i=0;i<7;i++){seed(420+i);leaf2(x+22+i*48,y+134,-1.57+(i%2?.7:-.7),20)}for(let i=0;i<7;i++){seed(430+i);morningGlory(x+22+i*48,y+132-(i%2)*5,i%2?9:12,i)}}}
 if(x1>RX+20&&y0<1000&&t>2.8&&t<13)off(RX,0,()=>row(T));
 if(y1>DY+60&&t>11&&t<53){let st=T,b=0;if(T>=ST1&&T<RW1){st=T<RW0?ST1:lerp(ST1,ST0,ease((T-RW0)/(RW1-RW0-.12)))}else if(T>=RW1)b=1;off(0,DY,()=>dinner(st,b,T))}
 compositeCam(ctx);chipAt(ctx,t)}
return{dur:WARP.N[WARP.N.length-1],WARP,V,CAPS,SRT,FLT:FL.map((_,i)=>45.9+i*.2),draw,kit:{ease,sm,lin,mix,off,lerpP,blink,steam2,heart}}})();
