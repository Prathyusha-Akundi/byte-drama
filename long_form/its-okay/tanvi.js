// Tanvi and Isha. The building at (0,0); Tanvi's bedroom on the page to its right.
const TANVI=(()=>{
const{ease,sm,lin,mix,off,blink}=DIVYA.kit,RX=1920,DUR=35.5;
const RW0=14.75,RW1=16.05,ST1=14.6,ST0=4.75;
const V=[['isha',.95,.05,3.98],['tanvi',5,.1,1.9],['narrator',7,.15,7.7],['tanvi',16.5,2.5,6.25],['isha',20.35,4.55,6.65],['tanvi',22.65,6.75,11.27],['isha',27.75,7.25,8.15],['narrator',29.7,8.38,12.3]];
const CAPS=[[1.4,4.85,"And then he just... he didn't even call back."],[5,6.85,"It's okay, tell me."],[7,9.35,"Same breakup, seventh night."],[9.45,11.75,"She hasn't slept properly all week."],[11.9,14.6,"But how do you say that to a friend who's crying?"],[16.5,17.85,"Isha, wait."],[17.95,20.25,"Tell me honestly. Are you safe?"],[20.4,22.5,"Haan. Just sad."],[25.1,27.4,"Can we talk on Sunday? Properly?"],[27.8,28.9,"...Okay."],[29.7,30.95,"Isha's safe."],[31,33.7,"She's just sad, and it's one in the morning."]];
const SRT=CAPS.concat([[22.65,25,"I love you, but I can't tonight."]]).sort((a,b)=>a[0]-b[0]);
const say=(t,i)=>{const[,at,a,b]=V[i];return t>=at+.05&&t<at+b-a-.1},talk=(t,k=7)=>['talk','small','talk','flat'][Math.floor(t*k)%4];
const WT=HOOK.wc(0,0);
const KEY=[[0,...WT,4.4],[.2,...WT,4.45],[1.45,RX+960,540,1],[6.9,RX+965,540,1.03],[8.1,RX+1350,570,1.5],[9.3,RX+1360,570,1.53],[10.5,RX+960,540,1],[12,RX+955,540,1.03],[13.2,RX+850,530,1.55],[14.75,RX+845,530,1.62],[15.9,RX+960,540,1],[17,RX+970,535,1.03],[19.8,RX+1030,500,1.2],[22.6,RX+1035,500,1.22],[23.7,RX+960,540,1],[28.9,RX+965,538,1.03],[29.9,RX+1330,450,1.45],[30.8,RX+1335,450,1.47],[31.9,RX+960,540,1],[33.5,RX+955,540,1.02],[35.1,960,540,1],[DUR,960,540,1]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],d=Math.hypot(a[1]-b[1],a[2]-b[2]),k=ease((t-a[0])/(b[0]-a[0]));let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k)),q=k;if(d>900&&Math.abs(a[3]-b[3])>1){q=clamp(((1/z-1/a[3])/(1/b[3]-1/a[3]))*.55+k*.45);z*=1-.3*Math.sin(Math.PI*k)}return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]}
function hibiscus(x,y,r,rot=0){for(let i=0;i<5;i++){const a=rot+i*TAU/5,c=Math.cos(a),s=Math.sin(a);obj([[0,0],[.42,-.44],[.86,-.42],[1.06,0],[.86,.42],[.42,.44]].map(([u,v])=>[x+(u*c-v*s)*r,y+(u*s+v*c)*r*.92]),{fill:i%2?'#ee9ab3':'#e986a4',w:r>16?2.2:1.3,dx:1.5,dy:1.5})}
 blob(ell(x,y,r*.27,r*.25),'#a63a5c',{over:true,dx:0,dy:0,amp:.4});const a=rot-.6,p=[x+Math.cos(a)*r*.78,y+Math.sin(a)*r*.78];line([x,y],p,{w:r>16?3:1.6});blob(ell(...p,r*.13),C.mustard,{over:true,dx:0,dy:0,amp:.3})}
const VP=[[1122,735],[1140,640],[1106,520],[1100,400],[1050,292],[950,226],[830,204],[700,224],[606,300],[570,420],[556,550],[540,690]];
const FL=[[1134,650,36,29],[1098,470,34,29.3],[1066,306,38,29.6],[930,214,34,29.9],[800,204,38,30.2],[660,244,34,30.5],[580,386,38,30.8],[552,560,34,31.1],[1112,560,24,29.4],[862,196,22,30],[598,312,22,30.6]];
function sky(d){ // night to sunrise
 const x=120,y=210,w=270,h=350;box(x,y,w,h,{fill:mix(C.night,'#f8c98f',d),w:3.4});clipTo(rect(x,y,w,h,0),()=>{if(d<.75){const my=y+76+d*430;blob(ell(x+198,my,24),C.white,{over:true,dx:0,dy:0});pen(ell(x+198,my,24),{w:2,closed:true})}if(d>.3){const s=(d-.3)/.7,sy=y+h+50-150*s;blob(ell(x+100,sy,86),'#fbe3a8',{over:true,dx:0,dy:0,a:.7});blob(ell(x+100,sy,46),C.mustard,{over:true,dx:0,dy:0});pen(ell(x+100,sy,46),{w:2.4,closed:true})}});
 line([x+w/2,y],[x+w/2,y+h],{w:2.6});line([x,y+h*.45],[x+w,y+h*.45],{w:2.6});box(x-14,y+h,w+28,15,{fill:C.wood,w:2.6})}
const MUG=['#e58fa6','#9cc3e6','#f1c04f','#a9c79a','#d8b46a','#b3a4dc','#93bfd8','#e9a27c'];
function mugs(n8){[[1520,680],[1600,680],[1680,680],[1760,680],[1560,612],[1642,612],[1722,612],[1601,544]].forEach(([x,y],i)=>{if(i===7){if(n8<=0)return;y-=20*(1-n8)}seed(1520+i);pen(ell(x+50,y-32,12,14,0,-1.6,1.6),{w:2.6});obj([[x,y-60],[x+48,y-60],[x+44,y-2],[x+4,y-2]],{straight:true,fill:MUG[i],w:2.8})})}
function room(t,b,T){const k=b?0:sm(t,7.2,13.8),day=b?0:sm(t,9.6,12.8),dark=b&&t>31.55,call=b?1-sm(t,28.75,29.15):1,down=b?sm(t,28.7,29.3):0,sleep=b?sm(t,31,31.8):0;
 const WALL=[[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]];
 seed(1500);wash(WALL,mix(mix('#a7b3c8','#d9c9b8',day),'#9c9aa0',k*.7),.8);
 if(!dark){seed(1501);blob(spline(ell(640,430,470,360),6,true),'#f1d8b8',{over:true,dx:0,dy:0,amp:7,a:.85-.45*k})}
 capsule('Emotional',90,96);seed(1503);sky(day);
 // wall lamp
 seed(1506);line([452,262],[452,300],{w:3});obj([[430,300],[474,300],[496,366],[408,366]],{straight:true,fill:dark?'#8f8a86':C.mustard,w:3});
 seed(1508);box(520,300,860,420,{fill:'#b88a62',w:4});obj([[600,520],[640,430],[900,410],[960,470],[950,600],[620,610]],{fill:C.white,w:3});
 // Isha, on the other end
 if(call>.04){const q0=!b&&say(t,0),q1=b&&say(t,4),q2=b&&say(t,6),cx=1290,cy=440;let f;
  if(!b)f=q0?{mouth:talk(t,6),eyes:Math.floor(t*1.3)%3?'closed':'open',look:[-.6,.6],brow:'worried'}:{mouth:t>5&&t<7?'sad':talk(t,5),eyes:t>5&&t<7?'open':'closed',look:[-1,.3],brow:'worried'};
  else f=q1?{mouth:talk(t,6),look:[-.5,.6],brow:'worried'}:q2?{mouth:'talk',look:[-1,0],brow:'calm'}:t<17.8?{mouth:'sad',look:[-1,.2],brow:'worried',eyes:t<16.9?'closed':'open'}:t<20.4?{mouth:'small',look:[-1,0],brow:t>19.1?'up':'worried',eyes:t>19.1&&t<19.8?'wide':'open'}:t<25?{mouth:t<23.6?'small':'sad',look:[-1,0],brow:'worried'}:t<27.8?{mouth:'small',look:t<26.6?[-.3,.7]:[-1,0],brow:'worried'}:{mouth:'smile',look:[-1,0],brow:'calm'};
  const Q=spline(ell(cx,cy,165*call,152*call),6,true);seed(1540);occ(Q);blob(Q,'#d5e7bd',{over:true,dx:0,dy:0,a:1});clipTo(Q,()=>{const sob=!b?3*Math.sin(t*9)*(q0?1:.6):0,s1=1540;person('isha',{x:cx+10,y:cy-35+sob,s:52,cut:8,tilt:-.08,...f,eyes:f.eyes||(blink(T,2.2)?'closed':'open'),arms:{L:{to:[-1.12,.5],hand:'hold',ha:-1.4,th:-1}}});phone(cx-54,cy-29+sob,74,-.12);
   const wet=b?1-sm(t,18.5,19.5):1;if(wet>.3)for(const[x,o]of[[cx-18,0],[cx+36,.5]]){const u=(t*.75+o)%1;seed(s1+3);if(u<.85){const y=cy-12+u*30+sob;obj([[x,y],[x+7,y+16],[x,y+23],[x-7,y+16]],{fill:'#a8d5e8',w:1.6})}}});seed(1549);pen(Q,{w:3,closed:true})}
 // the stem, then the arch over her
 if(b){const stem=sm(t,23.5,25.6),grow=sm(t,28.7,31);if(stem>.03){const kk=lerp(.33*stem,1,grow);seed(1550);if(t>30&&!dark)blob(ell(830,430,330,270),'#ffe9a8',{over:true,dx:0,dy:0,amp:5,a:.4*sm(t,30,31)});vineOn(VP,{gap:9,w:20,k:kk});if(kk<1){const Q=resample(spline(VP,3),4),n=Math.max(8,Math.floor(Q.length*kk)),tip=Q[Math.min(Q.length-1,n)],q=Q[n-6>0?n-6:0],a=Math.atan2(tip[1]-q[1],tip[0]-q[0]);seed(1551);for(const[e,l]of[[.35,34],[-.35,32],[0,44]])leaf2(tip[0],tip[1],a+e,l,'#a8c98c')}
   FL.forEach(([x,y,r,at],i)=>{const g=sm(t,at,at+.55),o=g*(1+.16*Math.sin(Math.PI*g));if(g>.03){seed(1560+i);if(!dark)glow(x,y,r*o);hibiscus(x,y,r*o,i*.5)}})}}
 // Tanvi
 const s0=!b&&say(t,1),s1=b&&say(t,3),s2=b&&say(t,5);let f;
 const nod=b?0:sm(t,9.4,10.9)*(1-sm(t,11,11.2))+sm(t,12.6,13.8);
 if(!b)f=t<4.7?{mouth:'small',look:Math.floor(t)%3?[.7,.1]:[.4,.6],brow:'worried'}:t<5?{mouth:'small',look:[.6,.2],brow:'worried'}:s0?{mouth:['talk','forced','talk','smile'][Math.floor(t*6)%4],look:[.7,0],brow:'worried'}:t<9.4?{mouth:'forced',look:[.6,.2],brow:'worried'}:{mouth:nod>.6?'small':'forced',look:[.5,.3],brow:'worried',eyes:nod>.5?'closed':t>11&&t<11.7?'open':'tired'};
 else f=t<16.45?{mouth:'small',look:[-.3,.6],brow:'worried',eyes:t>16.1&&t<16.4?'closed':'tired'}:s1?{mouth:talk(t),look:[.9,0],brow:t<18?'calm':'worried',eyes:'open'}:t<22.65?{mouth:t>21.8?'smile':'small',look:t>22.2?[.3,.6]:[.9,0],brow:t>21.8?'calm':'worried',eyes:'open'}:s2?{mouth:talk(t),look:t<23.4?[.9,0]:t<25?[.5,.3]:[.9,0],brow:t<25?'worried':'calm',eyes:'open'}:t<27.8?{mouth:'small',look:[.9,0],brow:'worried',eyes:'open'}:t<28.7?{mouth:'smile',look:[.9,0],brow:'calm',eyes:'open'}:t<31?{mouth:t<29.6?'small':'smile',look:t<29.3?[.5,.8]:t<29.7?[0,0]:[1,-.2],brow:t<29.6?'worried':'calm',eyes:'tired'}:{mouth:'smile',look:[0,0],brow:'calm',eyes:'closed'};
 if(f.eyes!=='closed'&&blink(T,.9)&&!(s1||s2))f.eyes='closed';
 const sit=b?sm(t,16.3,16.9)*(1-sleep):0,px=830,py=430-20*sit+26*nod+34*sleep+Math.sin(T*1.7)*1.5,ti=-.07+.05*sit-.13*nod-.1*sleep;
 person('tanvi',{x:px,y:py,s:94,cut:5,tilt:ti,...f,eyes:f.eyes||'tired',arms:{L:{to:[-1.2,3.4]},R:down>.5?{to:[1.3,3.4]}:{to:[1.12,.5],hand:'hold',ha:-1.75}}});
 seed(1580);if(down<=.5)phone(px+120,py+10,124,.12);
 // blanket
 seed(1585);obj([[470,905],[490,740],[640,690],[830,720],[1040,690],[1270,720],[1420,760],[1440,910]],{fill:'#c9b7dd',w:3.8});for(const x of[600,1010,1250])pen([[x,736],[x+32,818],[x,890]],{w:2.2});
 if(down>.5)phone(1050,lerp(700,792,sm(t,29,29.35)),112,1.42);
 // table, mugs, calendar
 seed(1510);box(1490,680,330,225,{fill:C.wood,w:3.6});mugs(b?0:sm(t,10.9,11.35));
 seed(1530);box(1540,250,230,210,{fill:C.white,w:3.2});blob(rect(1540,250,230,48,0),'#8fb0d6');text('Sunday',1655,390,56,{al:'center'});
 if(b){const c=lin(t,29.55,30.4);if(c>.03){seed(1535);pen(ell(1655,372,92,46,-.05,0,TAU*1.08*c),{layer:'coral',w:7})}}
 // her nights fill with someone else's
 if(k>.03){const kk=(d,q=1)=>clamp((k-d)*q*1.1);seed(1590);inkArm([[950,455],[1050,560],[1010,668],[860,690],[720,650],[600,600],[520,520]],78,kk(0));if(k>.12){seed(1591);inkArm([[950,430],[1075,365],[1060,270],[950,240],[850,262]],50,kk(.1))}if(k>.16){seed(1592);inkArm([[1050,600],[1130,690],[1260,690],[1380,790],[1470,750]],66,kk(.14))}if(k>.25){seed(1593);inkArm([[1040,650],[960,760],[800,800],[650,760],[540,840]],74,kk(.22,1.2))}if(k>.45){seed(1594);inkArm([[640,640],[560,560],[570,440],[630,350]],52,kk(.42,1.6))}seed(1580);phone(px+120,py+10,124,.12)}
 // light off
 if(dark){seed(1595);blob(WALL,'#27304a',{over:true,dx:0,dy:0,amp:6,a:.56})}
 if(b&&t>=22.7&&t<31.55){seed(1597);const L="I love you, but I can't tonight.",n=t<23.55?11:L.length,c=LY.graph;c.font='82px CB';const w=c.measureText(L).width,x=1400-w/2;text(L.slice(0,n),x,160,82,{rot:-.005});pen([[x-6,184],[lerp(x,x+w+10,lin(t,22.8,24.7)),182]],{layer:'coral',w:8,ta:.03,tb:.1})}
}
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(q){ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}
 if(t>=RW0-.1&&t<RW1){const n=Math.floor(t*6)%3;ctx.fillStyle='#43362e';for(let i=0;i<3;i++){ctx.globalAlpha=i===2-n?1:.32;const x=900+i*62,y=1002;ctx.beginPath();ctx.moveTo(x+46,y-32);ctx.lineTo(x+48,y+32);ctx.lineTo(x,y+1);ctx.closePath();ctx.fill()}ctx.globalAlpha=1}}
// all six windows dark, then eyes open one by one
const EY=[[0,0,35.3],[3,1,35.55],[2,1,35.7],[1,1,35.85],[4,0,36],[2,0,36.15]];
function eyes(t){EY.forEach(([f,c,at],i)=>{if(t<at)return;const[x,y]=HOOK.cell(f,c),ex=x+165,ey=y+72,sh=(t-at)<.12||blink(t,i*.7+.2);seed(1610+i);for(const d of[-21,21]){if(sh)pen([[ex+d-13,ey],[ex+d,ey+4],[ex+d+13,ey]],{w:3});else{blob(ell(ex+d,ey,15,16),C.white,{over:true,dx:0,dy:0,amp:.3});blob(ell(ex+d+3*Math.sin(t*2+i),ey,6.5),'#2c2a2a',{over:true,dx:0,dy:0,amp:.2})}}})}
function draw(ctx,t){const T=Math.floor(t*12+1e-6)/12;setCam(...cam(t));seed(3);clearAll();const x0=CX-W/2/Z,x1=CX+W/2/Z;
 if(x0<1900&&(t<1.6||t>33.4)){const late=t>33;HOOK.building(T,id=>late?null:id==='tanvi'?8+(T%4):160+T);const s=ANU.sills();s.row(4,0,(x,y,r,i)=>morningGlory(x,y,r,i));s.row(3,1,(x,y,r,i)=>SAMEER.marigold(x,y,r,i));s.row(2,0,(x,y,r,i)=>ANU.jasmine(x,y,r,i));s.row(1,1,(x,y,r)=>NIKITA.lotus(x,y,r));s.row(2,1,(x,y,r,i)=>KAVITA.lily(x,y,r,i));if(late){s.row(0,0,(x,y,r,i)=>hibiscus(x,y,r,i))}}
 let st=T,b=0;if(T>=ST1&&T<RW1)st=T<RW0?ST1:lerp(ST1,ST0,ease((T-RW0)/(RW1-RW0-.1)));else if(T>=RW1)b=1;
 if(x1>RX+30&&t>.2&&t<35.1)off(RX,0,()=>room(st,b,T));
 compositeCam(ctx);chipAt(ctx,t)}
return{dur:DUR,V,CAPS,SRT,FLT:FL.map(f=>f[3]),RW:[RW0,RW1,ST1,ST0],draw,hibiscus,eyes}})();
