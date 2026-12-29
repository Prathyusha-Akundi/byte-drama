// Ink (no boundary) and vine (boundary). Everything takes a growth value 0..1 so it can be animated later.
const INK='#2c3145';
function ribbon(P,w0,w1,k=1,wave=0){const Q=resample(spline(P,3),4),n=Math.max(3,Math.floor(Q.length*k)),A=[],B=[],sd=rnd(0,99);for(let i=0;i<n;i++){const a=Q[Math.max(0,i-1)],b=Q[Math.min(Q.length-1,i+1)];let x=b[0]-a[0],y=b[1]-a[1];const l=Math.hypot(x,y)||1,s=i/(n-1),r=lerp(w0,w1,Math.pow(s,.8))/2*(1+wave*(vn(i/9,sd)-.5)*2);A.push([Q[i][0]-y/l*r,Q[i][1]+x/l*r]);B.push([Q[i][0]+y/l*r,Q[i][1]-x/l*r])}return{poly:A.concat(B.reverse()),Q:Q.slice(0,n)}}
function inkArm(P,w,k=1){
 // every random choice is made up front, so thorns and drops stay put while the arm grows
 const R=Array.from({length:60},()=>[rnd(18,30),rnd(.9,1.5)]),DR=Array.from({length:6},()=>[rnd(.35,1),rnd(-40,40),rnd(-30,30),rnd(2.5,7)]),s0=Math.floor(rnd(0,1e6));
 seed(s0);const N=resample(spline(P,3),4),r=ribbon(P,w,w*.12,k,.35),col=INK,O={over:true,dx:0,dy:0,amp:1.6,a:1};occL(r.poly);blob(r.poly,col,O);const n=r.Q.length;
 for(let i=16,j=0;i<n-6;i+=Math.round(R[j%60][0]),j++){seed(s0+j+1);const g=clamp((n-6-i)/26),p=r.Q[i],q=r.Q[i+1],d=j%2?1:-1,a0=Math.atan2(q[1]-p[1],q[0]-p[0])+d*.45,L=((w*(1-.7*i/N.length))*R[j%60][1]+16)*lerp(.25,1,g),C1=[];let x=p[0],y=p[1],a=a0;for(let m=0;m<=14;m++){C1.push([x,y]);x+=Math.cos(a)*L*.13;y+=Math.sin(a)*L*.13;a+=d*(.05+.035*m)}
  const t=ribbon(C1,(w*(1-i/N.length)*.42+5)*lerp(.4,1,g),2,1,.15);occL(t.poly);blob(t.poly,col,{...O,amp:.8})}
 DR.forEach(([u,dx,dy,rr],i)=>{seed(s0+90+i);const j=Math.floor(u*(N.length-1)),p=N[j];if(j<n)blob(ell(p[0]+dx,p[1]+dy,rr),col,{...O,amp:.5})})}
function leaf2(x,y,a,l,col=C.leaf){const c=Math.cos(a),s=Math.sin(a),T=P=>P.map(([u,v])=>[x+(u*c-v*s)*l,y+(u*s+v*c)*l]);obj(T([[0,0],[.16,-.3],[.45,-.36],[1,0],[.45,.36],[.16,.3]]),{fill:col,w:2.1,dx:3,dy:2});pen(T([[.02,0],[.4,.03],[.84,0]]),{w:1.3,p:.7})}
function curl(x,y,a,r,d=1){const P=[];for(let i=0;i<=16;i++){const t=i/16,q=a+d*t*5.6,rr=r*(1-t*.82);P.push([x+Math.cos(a-d*1.57)*-r+Math.cos(q-d*1.57)*rr,y+Math.sin(a-d*1.57)*-r+Math.sin(q-d*1.57)*rr])}pen(P,{layer:'coral',w:3.4,ta:.02,tb:.4})}
function glow(x,y,r){for(const[k,a]of[[1.9,.16],[1.45,.22],[1.12,.3]])blob(ell(x,y,r*k),'#fff0b8',{over:true,dx:0,dy:0,amp:1,a})}
function morningGlory(x,y,r,rot=0,col='#7f86d8'){const P=[];for(let i=0;i<40;i++){const a=i/40*TAU;P.push([x+Math.cos(a+rot)*r*(1+.09*Math.cos(5*a)),y+Math.sin(a+rot)*r*.92*(1+.09*Math.cos(5*a))])}obj(P,{fill:col,w:2.6,dx:3,dy:3});
 for(let i=0;i<5;i++){const a=rot+i*TAU/5;blob([[x+Math.cos(a+.22)*r*.2,y+Math.sin(a+.22)*r*.2],[x+Math.cos(a)*r*.9,y+Math.sin(a)*r*.83],[x+Math.cos(a-.22)*r*.2,y+Math.sin(a-.22)*r*.2]],'#d9dcf8',{over:true,dx:0,dy:0,amp:.6})}
 blob(ell(x,y,r*.32),'#fdf3cf',{over:true,dx:0,dy:0,amp:.6});pen(ell(x,y,r*.32),{w:1.3,p:.6,closed:true});blob(ell(x,y,r*.12),C.mustard,{over:true,dx:0,dy:0,amp:.3})}
function bud(x,y,a,l){leaf2(x,y,a,l,'#7f86d8')}
function vineOn(P,o={}){const k=o.k??1,w=o.w||17,m=ribbon(P,w,5,k,.12);
 // green partner that winds around the coral stem
 const Q=m.Q,n=Q.length,G=[];for(let i=0;i<n;i+=5){const a=Q[Math.max(0,i-1)],b=Q[Math.min(n-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,f=Math.sin(i/11)*w*.95;G.push([Q[i][0]-(b[1]-a[1])/l*f,Q[i][1]+(b[0]-a[0])/l*f])}
 const at=(i)=>{const p=Q[i],q=Q[Math.min(n-1,i+1)];return[p[0],p[1],Math.atan2(q[1]-p[1],q[0]-p[0])]};
 const LR=Array.from({length:90},()=>[rnd(.75,1.25),rnd(48,74)]),s0=Math.floor(rnd(0,1e6));
 if(o.leaves!==false)for(let i=12,j=0;i<n-10;i+=(o.gap||13),j++){seed(s0+j);const[x,y,a]=at(i),sd=j%2?1:-1;leaf2(x,y,a+sd*LR[j%90][0],LR[j%90][1]*(1-.3*i/n)*(k<1?clamp((n-i)/45,.12,1):1),j%3?C.leaf:'#a8c98c')}
 if(n>=16){const g=ribbon(G,w*.62,3,1,.1);occ(g.poly);blob(g.poly,C.leafDk,{over:true,dx:0,dy:0,amp:.5});pen(g.poly,{w:1.5,closed:true,p:.8})}
 occL(m.poly);blob(m.poly,C.coral,{over:true,dx:0,dy:0,amp:.6,a:1});const c=LY.coral;c.globalAlpha=.9;c.fillStyle='#000';path(c,m.poly);c.fill();c.globalAlpha=1;
 return at}
function spark(x,y,r){for(const a of[0,Math.PI/2])pen([[x-Math.cos(a)*r,y-Math.sin(a)*r],[x+Math.cos(a)*r,y+Math.sin(a)*r]],{layer:'coral',w:2.4,straight:true,ta:.5,tb:.5});blob(ell(x,y,r*.35),C.mustard,{over:true,dx:0,dy:0,amp:.3})}

const DIV={
 room(dull){wash([[60,130],[900,70],[1860,120],[1880,560],[1850,900],[900,930],[70,900],[40,500]],dull?'#cfc6bb':C.wall,.85);capsule('Time',90,96);nightWindow(130,220,250,300,true)},
 boss(ink,o={}){const BB=spline([[1475,250],[1600,170],[1840,180],[1885,420],[1850,690],[1680,760],[1510,690],[1460,470]],5,true);
  if(ink)blob(spline([[1405,260],[1580,150],[1870,150],[1905,420],[1885,740],[1690,825],[1450,760],[1385,480]],5,true),INK,{over:true,dx:0,dy:0,amp:7,a:1});
  blob(BB,ink?'#6f86a8':'#a9c4e2',{dx:0,dy:0,amp:5,a:.95,over:true});
  clipTo(BB,()=>{person('boss',{x:1685,y:365,s:62,cut:8,look:[-1,0],mouth:'talk',brow:'up',...o,arms:{L:{to:[-1.12,.5],hand:'hold',ha:-1.4,th:-1},R:{to:[1.6,5.1]}}});phone(1608,372,86,-.12)})},
 table(){obj([[150,760],[1480,745],[1560,860],[80,880]],{straight:true,fill:C.wood,w:3.8})}};
const LINE="I'm having dinner. I'll look at it tomorrow morning.";
// ---- 10 no boundary: an hour later
sc(10,()=>{DIV.room(true);
 inkArm([[1500,400],[1410,300],[1320,215],[1130,190],[930,235],[760,200],[640,250]],92,1);inkArm([[1500,620],[1330,560],[1240,640],[1130,600],[960,640]],96,1);inkArm([[1530,220],[1380,150],[1220,120],[1090,140]],44,1);
 DIV.boss(true); person('husband',{x:520,y:430,s:74,cut:4.6,look:[1,0],mouth:'sad',brow:'worried',arms:{L:{to:[-1.5,4.2]},R:{to:[1.5,4.2]}}});
 person('divya',{x:1100,y:400,s:84,cut:5,look:[-.7,.6],mouth:'forced',brow:'worried',eyes:'tired',arms:{L:{to:[-1.9,3.9]},R:{to:[1.12,.45],hand:'hold',ha:-1.75}}});phone(1206,415,112,.14);
 inkArm([[1236,470],[1290,560],[1230,640],[1180,745]],40,1);
 DIV.table();
 inkArm([[1640,790],[1500,800],[1330,840],[1190,772],[1010,850],[850,800],[690,842],[560,826]],78,1);
 plate(430,808,92);bowl(615,795,62,C.steel,'#b98f4c');plate(1080,804,98);inkArm([[1210,830],[1150,790],[1080,812],[1030,796]],34,1);
 clipTo(rect(640,560,360,236,0),()=>person('ishaan',{x:800,y:712,s:62,cut:1.45,tilt:.5,mouth:'small',brow:'calm',eyes:'closed',arms:{}}));
 obj([[690,800],[720,762],[800,770],[880,752],[930,790],[900,818],[720,822]],{fill:'#a9c77c',w:3})},"It's okay!");
// ---- 11 the words: the stem shoots up
sc(11,()=>{DIV.room();
 inkArm([[1450,330],[1432,250],[1470,190]],60,1);inkArm([[1450,600],[1424,640],[1452,700]],60,1);
 DIV.boss(true,{mouth:'small',eyes:'wide'}); person('husband',{x:520,y:430,s:74,cut:4.6,look:[1,0],mouth:'small',brow:'up',arms:{L:{to:[-1.5,4.2]},R:{to:[1.5,4.2]}}});
 person('ishaan',{x:752,y:560,s:62,cut:3.6,look:[1,-.4],mouth:'small',brow:'up',eyes:'wide',arms:{L:{to:[-1,2.6]},R:{to:[1.5,1.9],hand:'hold',ha:-1.2}}});line([848,640],[862,560],{w:5});obj(ell(865,542,12,20,.15),{fill:C.steel,w:2.6});
 person('divya',{x:1110,y:400,s:84,cut:5,look:[.8,0],mouth:'talk',brow:'calm',arms:{L:{to:[-1.9,3.9]},R:{to:[1.12,.45],hand:'hold',ha:-1.75}}});phone(1216,415,112,.14);
 DIV.table();inkArm([[1560,800],[1480,826],[1440,800]],50,1);plate(430,808,92);plate(790,806,76);plate(1100,804,98);bowl(615,795,62,C.steel,'#e0a93c');steam(615,770,120);steam(1100,780,90);
 const at=vineOn([[1384,866],[1396,740],[1366,600],[1392,450],[1368,310],[1378,205]],{gap:17});
 for(const[a,l]of[[-1.2,44],[-1.9,40],[-1.55,54]])leaf2(1378,212,a,l,'#a8c98c');for(const[x,y]of[[1330,250],[1424,170],[1320,690],[1340,170]])spark(x,y,11);
 say(LINE,1440,104,66,{al:'right'})});
// ---- 12 boundary set: the vine arches over her, open towards her family
sc(12,()=>{DIV.room();blob(ell(1120,480,330,310),'#ffe9a8',{over:true,dx:0,dy:0,amp:5,a:.55});DIV.boss(false,{mouth:'smile'});
 person('husband',{x:520,y:430,s:74,cut:4.6,look:[1,0],mouth:'smile',arms:{L:{to:[-1.5,4.2]},R:{to:[1.5,4.2]}}});
 person('ishaan',{x:752,y:560,s:62,cut:3.6,look:[1,-.4],mouth:'grin',brow:'up',arms:{L:{to:[-1,2.6]},R:{to:[1.5,1.9],hand:'hold',ha:-1.2}}});line([848,640],[862,560],{w:5});obj(ell(865,542,12,20,.15),{fill:C.steel,w:2.6});
 person('divya',{x:1110,y:420,s:84,cut:5,look:[-.8,.3],mouth:'smile',brow:'calm',arms:{L:{to:[-1.45,3.8]},R:{to:[1.45,3.8]}}});
 DIV.table();plate(430,808,92);plate(790,806,76);plate(1100,804,98);phone(1265,812,66,1.45);bowl(615,795,62,C.steel,'#e0a93c');steam(615,770,120);steam(1100,780,90);
 vineOn([[1384,866],[1402,740],[1368,600],[1394,450],[1352,320],[1240,238],[1090,212],[950,236],[872,312]],{gap:8,w:22});vineOn([[1376,640],[1440,560],[1424,440],[1450,350]],{w:10,gap:9});
 curl(872,312,1.9,26,1);curl(1450,350,-1.3,20,1);curl(1330,300,2.4,18,-1);
 for(const[x,y,r,q]of[[1392,742,36,.2],[1366,584,44,.7],[1404,440,38,0],[1330,296,50,.4],[1196,226,40,.9],[1050,214,46,.1],[926,254,36,.6],[1432,520,28,.5],[1262,262,27,.2],[1124,196,28,.8],[1410,650,27,.4],[1366,380,28,.1]]){glow(x,y,r);morningGlory(x,y,r,q)}
 for(const[x,y]of[[1290,420],[1000,290],[1270,210],[870,250],[1320,680],[1130,280]])spark(x,y,10)},"That's a boundary. She just told him what she's going to do.");
