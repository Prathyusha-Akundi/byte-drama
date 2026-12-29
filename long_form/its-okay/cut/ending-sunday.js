// Sunday. Tanvi's table at (0,0); Sameer's front door at (DX,0); the building in daylight at (BX,0).
const ENDING=(()=>{
const{ease,sm,lin,mix,off,blink}=DIVYA.kit,DX=2000,BX=4000,DUR=36.6;
const V=[['tanvi',1.2,.4,3.12],['isha',4,1.1,3.36],['ishaan',7.5,.08,2.7],['sameer',10.85,.04,1.75],['ishaan',12.95,3.5,4.85],['sameer',14.6,2.5,3.28],['ishaan',15.6,5.2,6.08],['narrator',17.3,.15,7.2],['narrator',24.55,7.75,15.28]];
const CAPS=[[1.25,4,"Okay. Tell me everything."],[4.05,6.3,"I slept, finally."],[7.5,10.1,"Sameer bhaiya, can I borrow your charger?"],[12.95,14.4,"And your headphones?"],[15.6,16.6,"Okay!"],[17.35,18.55,"One sentence each."],[18.6,20.5,"That's all any of them said."],[20.6,22.2,"You can change your mind, too."],[22.25,24.35,"And smiling through it isn't a yes."],[24.6,27.85,"If somebody still won't listen, or you're scared of them,"],[27.95,29.35,"stop explaining."],[29.4,32.2,"Get somewhere safe, and call someone you trust."]];
const SRT=CAPS.concat([[10.85,12.6,"It's okay. Take it."],[14.6,15.45,"No."]]).sort((a,b)=>a[0]-b[0]);
const say=(t,i)=>{const[,at,a,b]=V[i];return t>=at+.04&&t<at+b-a-.1},talk=(t,k=7)=>['talk','small','talk','grin'][Math.floor(t*k)%4];
const c=(f,q)=>{const[x,y]=HOOK.cell(f,q);return[BX+x+165,y+70]};
const KEY=[[0,960,530,1.12],[1.6,970,535,1.03],[6.1,975,535,1.05],[7.3,DX+960,540,1],[10.1,DX+960,540,1.03],[11,DX+900,530,1.12],[14.3,DX+900,530,1.14],[16.2,DX+930,535,1.08],[18,BX+960,868,2.6],[18.9,BX+960,866,2.62],[19.7,...c(4,0),3.1],[20.6,...c(4,0),3.15],[21.3,...c(2,0),3.1],[22,...c(2,0),3.15],[22.7,...c(1,1),3.1],[23.4,...c(1,1),3.15],[24,...c(0,0),3.1],[24.7,...c(0,0),3.12],[26.6,BX+960,540,1],[31.8,BX+960,535,1.02],[33.2,BX+960,255,1],[DUR,BX+960,250,1.02]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],k=ease((t-a[0])/(b[0]-a[0]));let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k));if(a[3]>3&&b[3]>3&&Math.hypot(a[1]-b[1],a[2]-b[2])>60)z*=1-.25*Math.sin(Math.PI*k);let q=k;if(a[3]>2&&b[3]<1.1)q=(1/z-1/a[3])/(1/b[3]-1/a[3]);return[lerp(a[1],b[1],q),lerp(a[2],b[2],q),z]}
// ---- Tanvi, rested
function table(t,T){const up=sm(t,.15,.75),cg=lin(t,.35,1.7),got=t>.8;NIGHT.sunday(40,T,got?2:0);
 // she sits down behind the table; everything below the edge is hidden
 const py=lerp(1040,440,up),s0=say(t,0),s1=say(t,1);clipTo([[0,-200],[1900,-200],[1900,792],[0,798]],()=>{person('tanvi',{x:800,y:py+Math.sin(T*1.8)*1.5+(t>4.4&&t<5.6?3*Math.sin(t*14):0),s:86,cut:5,look:t<.9?[.5,.9]:[.7,0],mouth:s0?talk(t):t>4.6?'grin':'smile',eyes:t>4.7&&t<5.7?'happy':blink(T,.8)?'closed':'open',brow:'calm',tilt:s0?.03*Math.sin(t*5):-.03,arms:{L:{to:[-1.4,4.4]},R:got?{to:[1.12,.5],hand:'hold',ha:-1.75}:{to:[1.6,4]}}});if(got){seed(2001);phone(910,py+10,114,.12)}});
 // the scribble leaves for good
 if(cg<1)NIGHT.guilt(730-cg*1100,872,1.5,T,{s:1702,walk:cg>.02?1:0,dir:cg>.02?-1:1,lx:.6});
 const b=sm(t,3.6,3.95);if(b>.05){const cx=1640,cy=330,Q=spline(ell(cx,cy,175*b,165*b),6,true);seed(2005);occ(Q);blob(Q,'#d5e7bd',{over:true,dx:0,dy:0,a:1});clipTo(Q,()=>{person('isha',{x:cx+12,y:cy-36,s:56,cut:8,look:[-1,0],mouth:s1?talk(t,6):'smile',brow:'calm',eyes:t>5.4&&t<6.2?'happy':blink(T,2)?'closed':'open',tilt:-.06,arms:{L:{to:[-1.12,.5],hand:'hold',ha:-1.4,th:-1}}});phone(cx-57,cy-30,80,-.12)});seed(2006);pen(Q,{w:3,closed:true})}}
// ---- Sameer's front door
const VP=[[396,912],[384,760],[402,600],[380,430],[400,250],[450,120],[600,78],[760,92],[890,110],[930,230],[914,370],[926,480]],FL=[[388,700,36],[396,520,30],[386,340,38],[424,170,34],[540,88,38],[690,82,30],[830,98,38],[926,190,32],[916,320,36],[394,840,28]];
const plug=(x,y)=>{pen([[x-24,y+4],[x-50,y+58],[x+4,y+96],[x-40,y+150],[x+6,y+186]],{w:3.4});obj(rrect(x-24,y-22,48,44,8),{fill:C.white,w:3});line([x+23,y-9],[x+38,y-9],{w:4});line([x+23,y+7],[x+38,y+7],{w:4})};
function door(t,T){const op=sm(t,7,7.4);seed(2100);wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],'#fbe7b4',.75);
 box(420,120,470,785,{fill:'#a9764f',w:4});box(462,162,386,743,{fill:'#dfe6cc',w:3});line([60,905],[1860,905],{w:3.6});
 const s3=say(t,3),s5=say(t,5),out=sm(t,10,10.6),gv=sm(t,12.1,12.6),back=sm(t,12.45,12.85),run=lin(t,16.2,18),neck=[680,300];
 if(op>.02){const f=t<10.05?{mouth:'smile',look:[1,.7],brow:'up'}:t<10.8?{mouth:'small',look:[.7,.9],brow:'calm'}:s3?{mouth:talk(t),look:[1,.7],brow:'calm'}:t<13.6?{mouth:'smile',look:[1,.7],brow:'calm'}:t<14.6?{mouth:'small',look:t<14.2?[.1,1]:[1,.7],brow:'up'}:s5?{mouth:'talk',look:[1,.7],brow:'calm'}:{mouth:t>15.8?'grin':'smile',look:t>16.8?[1,.1]:[1,.7],brow:'calm'};
  const tx=lerp(lerp(790,925,out),790,back),ty=lerp(lerp(640,565,out),640,back),touch=sm(t,14.25,14.5)*(1-sm(t,15.7,16));
  const dx=lerp(848,486,op),him=fn=>op<1?clipTo([[dx,100],[1100,100],[1100,1000],[dx,1000]],fn):fn();him(()=>{person('sameer',{x:680,y:300+Math.sin(T*1.8)*1.3,s:66,legs:{},...f,eyes:blink(T,.6)?'closed':'open',tilt:s3||s5?.03*Math.sin(t*5):t>14&&t<14.6?-.04:0,arms:{L:touch>.05?{to:[lerp(-1.5,-.75,touch),lerp(5.1,2.1,touch)],hand:'hold',ha:lerp(1.5,-1,touch)}:{to:[-1.5,5.1]},R:out>.05&&back<.95?{at:[tx,ty],hand:'hold',ha:.1}:{to:[1.5,5.1]}}});
  // headphones round his neck
  seed(2110);pen([[632,388],[640,418],[680,432],[720,418],[728,388]],{w:9});for(const q of[-1,1])obj(rrect(680+q*50-15,376,30,46,12),{fill:C.mustard,w:3})})}
 seed(2115);if(op<1){const px=lerp(848,486,op),d=op*22;obj([[462,162],[px,162+d],[px,905-d*.4],[462,905]],{straight:true,fill:'#c08a5f',w:3.4});if(op<.1){text('301',655,300,50,{al:'center',rot:0});pen(ell(655,365,7),{w:2.4,closed:true});for(const v of[430,660])pen([[510,v],[800,v],[800,v+180],[510,v+180],[510,v]],{w:2,p:.5,straight:true})}}
 seed(2120);vineOn(VP,{gap:9,w:18});FL.forEach(([x,y,r],i)=>{seed(2130+i);SAMEER.marigold(x,y,r*(1+.03*Math.sin(T*2+i)),i*.6)});seed(2119);box(966,470,34,52,{fill:C.white,w:2.6});blob(ell(983,496,8),C.coral,{over:true,dx:0,dy:0});
 // Divya down the corridor
 const wv=t<9.5||t>16.6;person('divya',{x:1640,y:400,s:52,legs:{},look:t>16.8&&run<.8?[-.6,.6]:[-1,0],mouth:'smile',eyes:blink(T,2.6)?'closed':wv?'happy':'open',arms:{L:wv?{to:[-2.4,.4+.16*Math.sin(t*9)],hand:'open',ha:-1.75+.15*Math.sin(t*9),th:-1}:{to:[-1.45,5.15]},R:{to:[1.45,5.15]}}});
 // Ishaan, with a dead tablet
 if(run<1){const x=1190+1150*run*run*.6+460*run,wk=run>0?Math.sin(t*17):0,a=say(t,2),b=say(t,4),d=say(t,6),y=590-Math.abs(wk)*9;const f=a||b?{mouth:talk(t,8),look:b?[-1,-.7]:[-1,-.6],brow:'up'}:t<7.4?{mouth:'smile',look:[-1,-.3],brow:'up'}:d?{mouth:'talk',look:[-1,-.6],brow:'up'}:t<12.1?{mouth:'smile',look:[-1,t>10.4?-.1:-.6],brow:'up'}:t<14.7?{mouth:'grin',look:[-1,-.6],brow:'up'}:t<15.6?{mouth:'small',look:[-1,-.6],brow:'up'}:{mouth:'grin',look:run>0?[1,0]:[-1,-.4],brow:'calm'};
  let L={to:[-1.45,3.9]};const bell=1-sm(t,7,7.3),pt=sm(t,12.9,13.15)*(1-sm(t,14.6,14.9));if(bell>.1)L={at:[lerp(1100,990,bell),lerp(700,505,bell)],hand:'point',ha:-2.7,th:-1};else if(t<9.9&&t>7.5)L={to:[-2,1.4],hand:'open',ha:-2.7+.1*Math.sin(t*6),th:-1};else if(t>11.8&&t<12.95){const g2=sm(t,12.5,12.9);L={at:[lerp(lerp(1100,985,sm(t,11.8,12.2)),x-10,g2),lerp(610,y+130,g2)],hand:'hold',ha:-2.8,th:-1}}else if(pt>.1)L={to:[-2.1,lerp(3,.9,pt)],hand:'point',ha:-2.6,th:-1};
  person('ishaan',{x,y,s:58,legs:run>0?{L:[-.4+wk*.9,.3],R:[.4-wk*.9,.3]}:{},...f,eyes:blink(T,1.5)?'closed':'open',tilt:a||b?.05*Math.sin(t*6):0,arms:{L}});seed(2150);box(x+62,y+116,104,72,{fill:'#7b8794',w:3});pen(rrect(x+88,y+140,42,20,4),{w:2.4,closed:true});line([x+134,y+146],[x+134,y+154],{w:3});line([x+94,y+144],[x+94,y+156],{w:4,layer:'coral'});person('ishaan',{x,y,s:58,only:'arms',arms:{R:{at:[x+72,y+162],hand:'hold',ha:.1}}});
  // the charger changes hands
  if(out>.25){const hx=lerp(790,925,out)+33,hy=lerp(640,565,out)-3;seed(2160);const g1=sm(t,12.15,12.4),g2=sm(t,12.5,12.9);plug(lerp(lerp(hx,972,g1),x+96,g2),lerp(lerp(hy,606,g1),y+106,g2))}}
 if(t>=10.9&&t<13){const n=t<11.75?10:19;seed(2170);text("It's okay. Take it.".slice(0,n),990,170,92,{rot:-.005});pen([[984,196],[lerp(984,1560,lin(t,11,12.2)),194]],{layer:'coral',w:8,ta:.03,tb:.1})}
 if(t>=14.68&&t<17){seed(2171);text('No.',990,176,120,{rot:-.005});pen([[984,204],[lerp(984,1160,lin(t,14.7,15.1)),202]],{layer:'coral',w:9,ta:.03,tb:.1})}}
// ---- the building, awake
const FLOWER=[(x,y,r,q)=>morningGlory(x,y,r,q),(x,y,r,q)=>SAMEER.marigold(x,y,r,q),(x,y,r,q)=>ANU.jasmine(x,y,r,q),(x,y,r)=>NIKITA.lotus(x,y,r),(x,y,r,q)=>KAVITA.lily(x,y,r,q),(x,y,r,q)=>TANVI.hibiscus(x,y,r,q)];
const LV=[[448,955],[462,800],[440,640],[460,470],[440,300],[456,150],[520,44],[680,30],[840,44]],RV=[[1472,955],[1458,800],[1480,640],[1460,470],[1480,300],[1464,150],[1400,44],[1240,30],[1080,44]];
const TAG=[['Time',4,0],['Material',3,1],['Physical',2,0],['Sexual',2,1],['Intellectual',1,1],['Emotional',0,0]];
function scaled(x,y,k,fn){for(const n in LY){LY[n].save();LY[n].translate(x,y);LY[n].scale(k,k)}fn();for(const n in LY)LY[n].restore()}
function home(t,T){const nt=C.night;C.night='#bcdfe8';HOOK.building(T,id=>id==='kavita'?null:600+T);C.night=nt;
 seed(2200);occ(ell(250,190,56));blob(ell(250,190,56),'#bcdfe8',{over:true,dx:0,dy:0,a:1});blob(ell(180,118,72),'#fbe6b0',{over:true,dx:0,dy:0,a:.8});blob(ell(180,118,42),C.mustard,{over:true,dx:0,dy:0});pen(ell(180,118,42),{w:2.6,closed:true});
 for(const[f,q]of[[0,1],[1,0],[3,0],[4,1],[2,1]]){const[x,y]=HOOK.cell(f,q);seed(2210+f*3+q);box(x,y,330,128,{fill:'#d5e9ec',w:3});line([x+165,y],[x+165,y+128],{w:2.2})}
 const s=ANU.sills();s.row(4,0,FLOWER[0]);s.row(3,1,FLOWER[1]);s.row(2,0,FLOWER[2]);s.row(1,1,FLOWER[3]);s.row(2,1,FLOWER[4]);s.row(0,0,FLOWER[5]);
 // the front door stands open, and two people are having breakfast on the steps
 seed(2230);box(884,776,152,176,{fill:'#a9764f',w:3.2});box(900,792,120,160,{fill:'#fbe3a4',w:2.6});obj([[900,792],[868,806],[868,962],[900,952]],{straight:true,fill:'#c08a5f',w:2.6});
 for(const[x,y,w]of[[850,950,220],[828,970,264],[806,990,308]])box(x,y,w,22,{fill:'#d9cbb8',w:2.6});
 if(CZ()>0)scaled(960,712,.335,()=>{const bite=Math.floor(t*1.5)%3;KAVITA.sit('kavita',-112,{look:[1,0],mouth:bite?'grin':'smile',brow:'calm',eyes:blink(T,.3)?'closed':'open',tilt:.03*Math.sin(t*3),arms:{L:{to:[-.9,5.2]},R:{to:[.7,3.3],hand:'hold',ha:-.6}}})();KAVITA.sit('arjun',124,{look:[-1,0],mouth:bite===1?'talk':'grin',brow:'up',eyes:blink(T,1.7)?'closed':'open',arms:{L:{to:[-.7,3.3],hand:'hold',ha:-2.4},R:{to:[1.1,5.2]}}},'#8b94a6')();
  for(const[x,c]of[[-62,'#f1c04f'],[76,'#e58fa6']]){seed(2240);obj([[x-17,505],[x+17,505],[x+13,550],[x-13,550]],{straight:true,fill:c,w:4});for(const d of[-6,6])pen([0,1,2,3].map(i=>[x+d+Math.sin(i*1.6-t*3)*5,496-i*15]),{w:4,p:.6})}});
 // vines up both sides
 const g=sm(t,24.6,29);if(g>.02){for(const[P,o]of[[LV,0],[RV,3]]){seed(2300+o);vineOn(P,{gap:8,w:14,k:g});const Q=resample(spline(P,3),4);for(let i=0;i<15;i++){const u=(i+.6)/15.4,at=24.6+4.4*(.15+u*.85),k=sm(t,at,at+.5);if(k>.05){const p=Q[Math.floor(u*(Q.length-1))];seed(2320+i+o*20);FLOWER[(i+o)%6](p[0]+(i%2?9:-9),p[1],(i%2?17:23)*k*(1+.15*Math.sin(Math.PI*k)),i*.7)}}}}
 TAG.forEach(([n,f,q],i)=>{const at=25.9+i*.28,k=lin(t,at,at+.2);if(k<=0)return;const[,y]=HOOK.cell(f,q),c=LY.graph;c.font='40px CB';const w=c.measureText(n).width+44,x=q?1512:408-w,yy=y+84;seed(2400+i);blob(rrect(x+w/2*(1-k),yy-40*k,w*k,56*k,14),C.mustard,{dx:0,dy:0,over:true,a:1});if(k>.9)text(n,x+22,yy,40,{rot:0})});
 if(t>31.6){const L='Which window is yours?',c=LY.graph;c.font='132px CB';const w=c.measureText(L).width,x=960-w/2,n=Math.ceil(L.length*lin(t,32.7,33.7));seed(2450);if(n>0)text(L.slice(0,n),x,-96,132,{rot:0});const u=lin(t,33.6,34.2);if(u>.02)pen([[x,-58],[lerp(x,960,u),-64],[lerp(x,x+w,u),-59]],{layer:'coral',w:10,ta:.03,tb:.08})}}
const CZ=()=>1;
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(q){ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}}
function draw(ctx,t){const T=Math.floor(t*12+1e-6)/12;setCam(...cam(t));seed(3);clearAll();const x0=CX-W/2/Z,x1=CX+W/2/Z;
 if(x0<1900)table(T,T);if(x1>DX+20&&x0<DX+1900&&t<18)off(DX,0,()=>door(T,T));
 if(x1>BX+20){const ox=CX;CX-=BX;off(BX,0,()=>home(T,T));CX=ox}
 compositeCam(ctx);chipAt(ctx,t)}
return{dur:DUR,V,CAPS,SRT,FLT:[],RW:[],draw}})();
