const SCENES=[];
// ---- props
function wash(P,col,a=.75){blob(spline(P,6,true),col,{dx:0,dy:0,amp:5,a})}
function nightWindow(x,y,w,h,moon){box(x,y,w,h,{fill:C.night,w:3.4});line([x+w/2,y],[x+w/2,y+h],{w:2.6});line([x,y+h*.45],[x+w,y+h*.45],{w:2.6});if(moon){blob(ell(x+w*.74,y+h*.22,24),C.white,{over:true,dx:0,dy:0});pen(ell(x+w*.74,y+h*.22,24),{w:2,closed:true})}box(x-14,y+h,w+28,15,{fill:C.wood,w:2.6})}
function lamp(x,y0,y1){line([x,y0],[x,y1],{w:2.4});blob(ell(x,y1+90,150,105),C.glow,{a:.4,dx:0,dy:0,amp:5});obj([[x-22,y1],[x+22,y1],[x+66,y1+58],[x-66,y1+58]],{straight:true,fill:C.mustard,w:3})}
function phone(x,y,h,rot=0,o={}){const w=h*.5,c=Math.cos(rot),s=Math.sin(rot),tr=P=>P.map(([a,b])=>[x+a*c-b*s,y+a*s+b*c]);obj(tr(rrect(-w/2,-h/2,w,h,w*.16)),{straight:false,fill:o.col||'#6b625d',w:2.6,dx:3,dy:2});if(o.face)blob(tr(rrect(-w*.4,-h*.42,w*.8,h*.84,w*.08)),o.face,{over:true,dx:0,dy:0,amp:.8})}
function steam(x,y,h=90){for(const k of[-26,0,26])pen([[x+k,y],[x+k-10,y-h*.33],[x+k+9,y-h*.66],[x+k-3,y-h+rnd(-12,12)]],{w:2.4,p:.8,tb:.5})}
function bowl(x,y,r,col,food){obj([[x-r,y],[x+r,y],[x+r*.62,y+r*.62],[x-r*.62,y+r*.62]],{fill:col,w:2.8});obj(ell(x,y,r,r*.24),{fill:food,w:2.6})}
function plate(x,y,r){obj(ell(x,y,r,r*.27),{fill:C.steel,w:2.8});pen(ell(x,y,r*.74,r*.18),{w:1.7,closed:true});blob(ell(x-r*.2,y-2,r*.36,r*.12),C.white,{over:true});blob(ell(x+r*.3,y,r*.24,r*.1),'#dda63a',{over:true})}
function leafAt(x,y,a,l=30){const c=Math.cos(a),s=Math.sin(a);obj([[0,0],[l*.5,-l*.28],[l,0],[l*.5,l*.28]].map(([u,v])=>[x+u*c-v*s,y+u*s+v*c]),{fill:C.leaf,w:1.8,dx:3,dy:2,occ:false})}
function flower(x,y,r,col,n=6,cc=C.mustard){for(let i=0;i<n;i++){const a=i*TAU/n+.2;obj(ell(x+Math.cos(a)*r*.62,y+Math.sin(a)*r*.62,r*.46,r*.3,a),{fill:col,w:1.8,dx:2,dy:2})}obj(ell(x,y,r*.27),{fill:cc,w:1.7,dx:1,dy:1})}
function vine(P,flw){const Q=spline(P,4);pen(P,{layer:'coral',w:5,tb:.2});for(let i=14;i<Q.length-6;i+=17){const a=Math.atan2(Q[i+1][1]-Q[i][1],Q[i+1][0]-Q[i][0]);leafAt(Q[i][0],Q[i][1],a+(i%2?1:-1)*.8,36)}if(flw)flw()}
function bubble(x,y,w,h,tail,o={}){obj(rrect(x,y,w,h,Math.min(34,h/2.2)).concat(),{w:3,fill:o.fill||C.white,dx:5,dy:4});const[a,b,c]=tail;occ([a,b,c]);pen([a,c],{w:2.8,straight:true});pen([b,c],{w:2.8,straight:true})}
const chip=t=>c=>{c.font='42px CM';const w=c.measureText(t).width+64,x=90,y=978;c.fillStyle='#8a7a68';c.fillRect(x+7,y+7,w,62);c.fillStyle='#fdf8ee';c.fillRect(x,y,w,62);c.fillStyle='#43362e';c.textAlign='left';c.fillText(t,x+32,y+44)};
function sc(i,f,sub){SCENES[i]=f;if(sub)f.after=chip(sub)}
// ---- 0 character sheet
sc(0,()=>{say("It's Okay: the people",70,92,70);
 const H={divya:{L:{to:[-1.5,5.15]},R:{to:[1.05,.55],hand:'hold',ha:-1.7}},sameer:{L:{to:[-1.7,5.15]},R:{to:[.8,3],hand:'hold',ha:-1.2}},meera:{L:{to:[-1.5,5.15]},R:{to:[1.9,4.2],ha:1.2}},anu:{},nikita:{L:{to:[-1.5,5.15]},R:{to:[2.75,1.7],hand:'open',ha:-.9}},kavita:{L:{to:[-1.55,5.2]},R:{to:[1.35,3.6],hand:'rest',ha:2.7}},tanvi:{L:{to:[.55,3.7],hand:'rest'},R:{to:[-.5,3.45],hand:'rest'}}};
 const row=[['divya','Time'],['sameer','Material'],['meera','Physical'],['anu',''],['nikita','Intellectual'],['kavita','Sexual'],['tanvi','Emotional']],xs=[165,435,700,905,1160,1435,1715];
 row.forEach(([id,ty],i)=>{const k=CAST[id].kid,s=k?37:42,x=xs[i],y=k?348:225;if(id==='divya')0;person(id,{x,y,s,legs:{},mouth:id==='tanvi'?'small':'smile',eyes:id==='tanvi'?'tired':'open',arms:k?{L:{at:[x-7,y+98],hand:'none'},R:{at:[x+7,y+98],hand:'none'}}:H[id]});
  if(k)namaste(x,y+86,s,CAST.anu.skin);if(id==='divya')phone(x+50,y+8,56,.12);if(id==='sameer')phone(x+42,y+100,54,.1,{face:'#cfe0ea'});
  text(CAST[id].name,x,694,46,{al:'center'});if(ty)text(ty,x,728,32,{al:'center',f:'CM'})});
 ['husband','ishaan','vicky','uncle','aunty','cousin','arjun','isha'].forEach((id,i)=>{const x=150+i*232;person(id,{x,y:836,s:40,cut:3.7,mouth:id==='uncle'||id==='cousin'||id==='vicky'?'grin':'smile'});occ(rect(x-115,984,230,90,0));text(CAST[id].name,x,1040,40,{al:'center'})})});
// ---- 1 hook: the building
sc(1,()=>{wash([[90,60],[960,30],[1830,70],[1870,520],[1840,1000],[960,1030],[80,1000],[50,520]],C.night,.8);
 for(let i=0;i<34;i++){const x=rnd(110,1800),y=rnd(70,560);if(x>430&&x<1490&&y>40)continue;blob(ell(x,y,rnd(2,4)),C.white,{over:true,dx:0,dy:0,amp:.2})}
 blob(ell(250,190,46),C.white,{over:true,dx:0,dy:0});pen(ell(250,190,46),{w:2.4,closed:true});
 const bx=470,bw=980,fy=[90,262,434,606,778],fh=172,sx=880,sw=160;
 box(bx-30,58,bw+60,34,{fill:C.wood});box(bx,90,bw,862,{fill:'#d9cbb8',w:4});
 fy.forEach((y,f)=>{if(f)line([bx,y],[bx+bw,y],{w:3.4});});
 line([sx,90],[sx,950],{w:3});line([sx+sw,90],[sx+sw,950],{w:3});
 ['DO','STAY','SAY','NAME','NOTICE'].forEach((n,f)=>{const y=fy[f];for(let i=0;i<6;i++){const a=f%2?1:-1,x=a>0?sx+14+i*22:sx+sw-14-i*22;pen([[x,y+fh-10-i*13],[x+a*22,y+fh-10-i*13],[x+a*22,y+fh-23-i*13]],{w:2,straight:true,p:.8})}});
 const cells=[[0,0,'tanvi'],[0,1,''],[1,0,'nikita'],[1,1,''],[2,0,'meera'],[2,1,'kavita'],[3,0,'sameer'],[3,1,''],[4,0,'divya'],[4,1,'']];
 for(const[f,cx,id]of cells){const x=cx?sx+sw+40:bx+40,y=fy[f]+20,w=330,h=128;if(!id){box(x,y,w,h,{fill:'#8292aa',w:3});line([x+w/2,y],[x+w/2,y+h],{w:2.2});continue}
  const clipP=rect(x,y,w,h,0);occ(clipP);blob(clipP,C.glow,{dx:0,dy:0,a:1});const s=25,py=y+48,m='forced';
  const put=()=>{if(id==='divya'){person('ishaan',{x:x+265,y:py+18,s:20,mouth:'flat',look:[-1,0]});person('divya',{x:x+130,y:py,s,mouth:m,arms:{R:{to:[1.05,.5],hand:'hold',ha:-1.7}}});phone(x+162,py+6,34,.1)}
   if(id==='sameer'){person('sameer',{x:x+160,y:py,s,mouth:m,arms:{L:{to:[-.6,3.1]},R:{to:[.5,2.7],hand:'hold',ha:-1.3}}});phone(x+172,py+58,36,.1,{face:'#cfe0ea'})}
   if(id==='meera'){person('uncle',{x:x+255,y:py-4,s:26,mouth:'grin',look:[-1,0],arms:{L:{to:[-2.7,1.2],hand:'open',ha:-2.3,th:-1},R:{to:[2.7,1.1],hand:'open',ha:-.8}}});person('meera',{x:x+80,y:py,s,mouth:m,look:[.8,0]});person('anu',{x:x+128,y:py+34,s:18,mouth:'flat',look:[1,-.5]})}
   if(id==='nikita'){person('cousin',{x:x+55,y:py+4,s:23,mouth:'grin',look:[1,0]});person('aunty',{x:x+140,y:py+4,s:24,mouth:'talk',look:[1,0],arms:{R:{to:[2.2,1.4],hand:'point',ha:-.2}}});person('nikita',{x:x+252,y:py,s,mouth:m,look:[-.6,0]})}
   if(id==='kavita'){person('kavita',{x:x+150,y:py,s,mouth:m,arms:{R:{to:[1.1,.5],hand:'hold',ha:-1.7}}});phone(x+180,py+6,34,.1)}
   if(id==='tanvi'){person('tanvi',{x:x+150,y:py+10,s,mouth:m,eyes:'tired',arms:{R:{to:[1.05,.5],hand:'hold',ha:-1.7}}});phone(x+182,py+16,34,.1);obj([[x+60,y+h],[x+70,y+96],[x+150,y+88],[x+240,y+98],[x+255,y+h+6]],{fill:'#c9b7dd',w:2.6})}};
  clipTo(clipP,put);
  if(f<4)line([cx?sx+sw:bx,fy[f+1]],[cx?bx+bw:sx,fy[f+1]],{w:3.4});
  for(let q=0;q<4;q++){const a=clipP[q],b=clipP[(q+1)%4];line(a,b,{w:3.6,ta:.02,tb:.02})}}
 line([330,952],[1590,952],{w:4})},"Six people in this building have just said 'it's okay'. All six are lying.");
// ---- 2 Divya
sc(2,()=>{wash([[60,130],[900,70],[1860,120],[1880,560],[1850,900],[900,930],[70,900],[40,500]],C.wall,.8);
 capsule('Time',90,96);nightWindow(130,220,250,300,true);
 // boss's blue coming out of the phone, stopped by the coral line
 const BB=spline([[1445,250],[1600,170],[1840,180],[1885,420],[1850,690],[1680,760],[1490,690],[1430,470]],5,true);blob(BB,'#8fb0d6',{dx:0,dy:0,amp:5,a:.85,over:true});
 clipTo(BB,()=>{person('boss',{x:1665,y:365,s:62,cut:8,look:[-1,0],mouth:'talk',brow:'up',arms:{L:{to:[-1.12,.5],hand:'hold',ha:-1.4,th:-1},R:{to:[1.6,5.1]}}});phone(1588,372,86,-.12)});
 person('husband',{x:520,y:430,s:74,cut:4.6,look:[1,0],mouth:'flat',brow:'worried',arms:{L:{to:[-1.5,4.2]},R:{to:[1.5,4.2]}}});
 person('ishaan',{x:790,y:560,s:62,cut:3.6,look:[1,-.4],mouth:'small',brow:'up',arms:{L:{to:[-1,2.6]},R:{to:[1.5,1.9],hand:'hold',ha:-1.2}}});
 line([886,640],[900,560],{w:5});obj(ell(903,542,12,20,.15),{fill:C.steel,w:2.6});
 person('divya',{x:1100,y:400,s:84,cut:5,look:[.5,0],mouth:'talk',brow:'calm',arms:{L:{to:[-1.9,3.9]},R:{to:[1.12,.45],hand:'hold',ha:-1.75}}});phone(1206,415,112,.14);
 obj([[150,760],[1480,745],[1560,860],[80,880]],{straight:true,fill:C.wood,w:3.8});
 plate(430,808,92);plate(790,806,76);plate(1080,804,98);bowl(615,795,62,C.steel,'#e0a93c');steam(615,770,120);steam(1080,780,90);
 pen([[1412,180],[1398,330],[1416,520],[1400,700],[1412,880]],{layer:'coral',w:9,ta:.04,tb:.04});
 say("I'm at dinner. I'll do it first thing tomorrow.",1700,118,70,{al:'right'})});
// ---- 3 Sameer
sc(3,()=>{wash([[60,140],[760,90],[1090,150],[1110,560],[1080,900],[600,930],[80,900],[40,500]],'#e3dcc4',.85);capsule('Material',90,96);nightWindow(120,210,230,270);
 person('sameer',{x:640,y:380,s:88,cut:5.6,look:[.5,.8],tilt:.06,mouth:'flat',brow:'worried',arms:{L:{to:[-.35,3.2],hand:'hold',ha:.5},R:{to:[1.85,3],hand:'hold',ha:-1.2,force:1}}});
 phone(815,622,122,.16,{face:'#cfe0ea'});
 obj([[250,790],[980,780],[1050,900],[170,910]],{straight:true,fill:C.wood,w:3.8});
 obj([[470,745],[690,745],[668,838],[492,838]],{fill:'#9a9fa3',w:3.2});obj(ell(580,745,112,26),{fill:'#f0cf6b',w:3});for(let i=0;i<7;i++)pen([[495+i*22,750],[508+i*22,735],[520+i*22,752],[533+i*22,738]],{w:1.9});line([690,760],[800,742],{w:9});line([585,742],[646,640],{w:5});steam(560,722,90);
 // the phone, big
 obj(rrect(1180,60,600,900,54),{fill:'#6b625d',w:4});blob(rrect(1206,100,548,822,30),'#e9efe6',{over:true,dx:0,dy:0});pen(rrect(1206,100,548,822,30),{w:2.4,closed:true});
 text('Vicky',1290,152,44);obj(ell(1250,138,26),{fill:'#e58fa6',w:2.4});line([1212,176],[1748,176],{w:2});
 // photo from Goa
 box(1226,196,360,226,{fill:'#a8d5de',w:3,dx:0,dy:0});blob(rect(1228,356,356,64,0),'#f0d9a0',{over:true,dx:0,dy:0});
 clipTo(rect(1226,196,360,226,0),()=>{person('vicky',{x:1360,y:290,s:38,cut:3.3,mouth:'grin',tilt:-.06,arms:{R:{to:[2.7,.9],hand:'hold',ha:-1.2}}})});
 obj([[1468,240],[1496,238],[1502,290],[1486,320],[1464,290]],{fill:'#d9463c',w:2.4});for(const k of[-1,1]){pen([[1482+k*14,248],[1482+k*34,226],[1482+k*30,206]],{w:2.6});obj(ell(1482+k*32,208,13,18,k*.5),{fill:'#d9463c',w:2.2});pen([[1482+k*14,275],[1482+k*32,282]],{w:2});pen([[1482+k*14,295],[1482+k*30,306]],{w:2})}
 const msg=(x,y,w,h,L,col)=>{obj(rrect(x,y,w,h,20),{fill:col,w:2.6,dx:4,dy:3});L.forEach((l,i)=>text(l,x+20,y+42+i*40,37,{f:'CB',rot:0}))};
 text('April',1690,470,30,{f:'CM',al:'center'});msg(1330,480,408,92,['Bro, when will you return','my five thousand?'],'#cfe3b4');text('no reply',1734,602,30,{f:'CM',al:'right'});
 msg(1224,622,452,134,['Bro, can you please lend me','two thousand more? Next month','I\'ll repay you, pakka.'],C.white);
 msg(1350,784,388,92,['Bro, I can\'t lend you','any more money.'],'#cfe3b4');
 pen([[1354,892],[1550,887],[1742,893]],{layer:'coral',w:8,ta:.04,tb:.06})},"Name it. I'm okay with helping him. I'm not okay with paying for the lobster.");
// ---- 4 Anu
sc(4,()=>{wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],'#ecd9c4',.8);capsule('Physical',90,96);
 box(780,170,400,732,{fill:'#c9a27a',w:4});box(820,208,320,694,{fill:'#dfe4e2',w:3});line([60,900],[1860,900],{w:3.6});
 person('uncle',{x:1470,y:225,s:74,legs:{L:[-.7,-.2],R:[.7,.2]},cut:6,look:[-1,.8],mouth:'grin',brow:'up',lean:-.3,arms:{L:{to:[-4,1.7],hand:'open',ha:-2.8,th:-1},R:{to:[4,1.5],hand:'open',ha:-.35}}});
 person('meera',{x:470,y:310,s:64,legs:{},look:[1,.4],mouth:'smile',brow:'calm',arms:{L:{to:[-1.5,5.15]}}});
 const ax=688,ay=612,as=52;person('anu',{x:ax,y:ay,s:as,legs:{L:[-.75,-.2],R:[.35,.2]},look:[1,-.5],mouth:'smile',brow:'up',arms:{L:{at:[ax-9,ay+138],hand:'none'},R:{at:[ax+9,ay+138],hand:'none'}}});namaste(ax,ay+122,as,CAST.anu.skin);
 // Meera's hand on her shoulder
 person('meera',{x:470,y:310,s:64,only:'arms',arms:{R:{at:[606,706],hand:'rest',ha:.1}}});
 pen([[860,905],[885,800],[858,680],[880,560],[862,450]],{layer:'coral',w:9,ta:.05,tb:.1});
 say("I'll do namaste.",1000,112,84,{al:'center'})});
// ---- 5 Nikita
sc(5,()=>{wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],'#e8d5cf',.8);capsule('Intellectual',90,96);
 for(let i=0;i<4;i++)line([130+i*26,225],[134+i*26,300],{w:4.6});line([112,286],[230,238],{w:4.6});
 person('cousin',{x:800,y:400,s:72,cut:5.4,look:[1,0],mouth:'grin',eyes:'happy',brow:'up',tilt:-.1,arms:{L:{to:[-1.7,4.7]},R:{to:[1.7,4.7]}}});
 person('husband',{x:1090,y:415,s:66,cut:5.6,look:[.8,0],mouth:'grin',eyes:'happy',over:{hair:'curly',top:'#a3b89a',mous:0},arms:{L:{to:[-1.7,4.7]},R:{to:[1.7,4.7]}}});
 person('aunty',{x:430,y:400,s:88,cut:4.9,look:[1,0],mouth:'talk',brow:'up',arms:{L:{to:[-1.9,4]},R:{to:[2.7,2.5],hand:'point',ha:-.15}}});
 person('nikita',{x:1510,y:400,s:88,cut:4.9,look:[-.9,0],mouth:'small',brow:'calm',arms:{R:{to:[1.8,4.6]},L:{to:[-1.8,4.6]}}});
 obj([[120,775],[1810,765],[1890,890],[50,905]],{straight:true,fill:C.wood,w:3.8});
 plate(330,835,94);plate(690,825,80);plate(1590,832,94);bowl(960,815,64,C.steel,'#e0a93c');bowl(840,850,44,'#b7674c','#c98f63');
 // the ring drawing, sent back
 obj([[1130,798],[1262,786],[1276,858],[1140,870]],{straight:true,fill:C.white,w:2.8});pen(ell(1204,836,20,17),{w:3.4,closed:true});obj([[1192,816],[1204,804],[1218,814],[1206,824]],{straight:true,fill:'#bfe3ea',w:2.2});
 pen([[1100,838],[1045,842],[1000,838]],{layer:'coral',w:7});pen([[1022,824],[1000,838],[1024,852]],{layer:'coral',w:6,straight:true});
 // her bubble, scribbled over by laughter
 bubble(1150,190,300,110,[[1390,298],[1420,292],[1440,330]]);text('I actually think...',1300,256,40,{al:'center'});pen(Array.from({length:26},(_,i)=>[1165+i*11,i%2?218:280]),{w:2.8,wob:3});
 text('ha ha!',905,262,44,{rot:-.12});text('ha!',1008,300,38,{rot:.1});
 say("I'm not discussing that today. How's your knee, Aunty?",1800,118,66,{al:'right'})});
// ---- 6 Kavita
sc(6,()=>{wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],'#a9b6c9',.72);
 blob(spline([[250,160],[760,140],[1120,320],[1180,900],[180,905],[160,500]],5,true),'#f3dfae',{a:.9,dx:0,dy:0,amp:7,over:true});
 box(300,130,440,775,{fill:'#a9764f',w:4});box(340,170,360,735,{fill:'#f6e2b4',w:3});line([60,905],[1860,905],{w:3.6});
 obj([[170,300],[240,300],[232,372],[178,372]],{straight:true,fill:C.mustard,w:3});line([205,240],[205,300],{w:2.6});
 capsule('Sexual',90,96);
 person('kavita',{x:545,y:310,s:65,legs:{},look:[1,0],mouth:'smile',brow:'calm',arms:{L:{to:[-1.5,5.1]},R:{to:[2.7,2.2],hand:'stop',ha:-1.35}}});
 person('arjun',{x:1290,y:300,s:66,legs:{L:[-.8,-.3],R:[.5,.1]},look:[-1,0],mouth:'small',brow:'worried',arms:{L:{to:[-1.45,5.15]},R:{to:[1.1,.95],hand:'rest',ha:-2.3}}});
 // his thought, thin pencil: two cups, morning sun
 const L={w:2.4,p:.62};{const B=ell(1590,215,190,108);blob(B,C.white,{over:true,dx:0,dy:0,a:.8});pen(B,{...L,closed:true})}pen(ell(1425,305,15),{...L,closed:true});pen(ell(1398,330,8),{...L,closed:true});
 for(const x of[1490,1570]){pen([[x,205],[x+6,252],[x+48,252],[x+54,205],[x,205]],{...L,straight:true});pen(ell(x+60,226,11,13,0,-1.5,1.5),L);pen([[x+20,192],[x+14,178],[x+24,166]],L)}
 pen(ell(1670,182,20),{...L,closed:true});for(let i=0;i<8;i++){const a=i*TAU/8;line([1670+Math.cos(a)*27,182+Math.sin(a)*27],[1670+Math.cos(a)*37,182+Math.sin(a)*37],L)}
 pen([[770,912],[900,916],[1040,908],[1150,913]],{layer:'coral',w:9,ta:.05,tb:.05});
 say('Not tonight.',985,175,104,{al:'center'})});
// ---- 7 Tanvi
sc(7,()=>{wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],'#a7b3c8',.78);capsule('Emotional',90,96);nightWindow(150,210,300,350,true);
 box(520,300,860,420,{fill:'#b88a62',w:4});
 obj([[600,520],[640,430],[900,410],[960,470],[950,600],[620,610]],{fill:C.white,w:3});
 person('tanvi',{x:830,y:430,s:94,cut:5,look:[.5,.3],tilt:-.07,mouth:'small',brow:'worried',eyes:'tired',arms:{L:{to:[-1.2,3.4]},R:{to:[1.12,.5],hand:'hold',ha:-1.75}}});
 phone(950,440,124,.12);
 // Isha's green pours out of the phone, up to Tanvi's chin
 const G=spline([[990,400],[1130,345],[1300,390],[1420,600],[1400,800],[1000,860],[640,850],[560,720],[620,600],[760,556],[900,560],[960,500]],5,true);blob(G,'#a5cc88',{a:.8,dx:0,dy:0,amp:6,over:true}); {const Q=spline(ell(1215,455,165,150),6,true);occ(Q);blob(Q,'#d5e7bd',{over:true,dx:0,dy:0,a:1});clipTo(Q,()=>{person('isha',{x:1225,y:420,s:52,cut:8,look:[-1,.4],tilt:-.08,mouth:'sad',brow:'worried',eyes:'closed',arms:{L:{to:[-1.12,.5],hand:'hold',ha:-1.4,th:-1}}});phone(1161,426,74,-.12);for(const[a,b]of[[1207,448],[1251,450]])obj([[a,b],[a+7,b+16],[a,b+23],[a-7,b+16]],{fill:'#a8d5e8',w:1.6})});pen(Q,{w:3,closed:true})}
 obj([[470,905],[490,740],[640,690],[830,720],[1040,690],[1270,720],[1420,760],[1440,910]],{fill:'#c9b7dd',w:3.8});pen([[600,740],[640,820],[610,890]],{w:2.2});pen([[1010,730],[1040,810],[1010,890]],{w:2.2});pen([[1250,750],[1270,830],[1240,890]],{w:2.2});
 box(1490,680,330,225,{fill:C.wood,w:3.6});
 [[1520,680],[1600,680],[1680,680],[1760,680],[1560,612],[1642,612],[1722,612]].forEach(([x,y],i)=>{const c=['#e58fa6','#9cc3e6','#f1c04f','#a9c79a','#d8b46a','#b3a4dc','#93bfd8'][i];pen(ell(x+50,y-32,12,14,0,-1.6,1.6),{w:2.6});obj([[x,y-60],[x+48,y-60],[x+44,y-2],[x+4,y-2]],{straight:true,fill:c,w:2.8})});
 // calendar with Sunday circled
 box(1540,250,230,210,{fill:C.white,w:3.2});blob(rect(1540,250,230,48,0),'#8fb0d6');text('Sunday',1655,390,56,{al:'center'});pen(ell(1655,372,92,46,-.05,0,TAU*1.08),{layer:'coral',w:7});
 say("I love you, but I can't tonight.",1330,170,82,{al:'center'})},"Can we talk on Sunday? Properly?");
// ---- 8 ending
sc(8,()=>{wash([[60,130],[900,70],[1860,120],[1880,560],[1850,930],[900,945],[70,930],[40,500]],'#fbe7b4',.7);
 box(420,120,470,785,{fill:'#a9764f',w:4});box(462,162,386,743,{fill:'#dfe6cc',w:3});line([60,905],[1860,905],{w:3.6});
 vine([[400,910],[385,700],[410,480],[380,260],[440,100],[640,82],[860,96],[925,200],[912,420],[922,515]],()=>{flower(390,560,40,C.mustard,8,'#c9783a');flower(420,190,38,C.mustard,8,'#c9783a');flower(740,88,42,C.mustard,8,'#c9783a');flower(918,320,38,C.mustard,8,'#c9783a')});
 person('sameer',{x:680,y:300,s:66,legs:{},look:[1,.7],mouth:'smile',brow:'calm',arms:{L:{to:[-1.5,5.1]},R:{at:[925,565],hand:'hold',ha:.1}}});
 person('ishaan',{x:1190,y:590,s:58,legs:{},look:[-1,-.6],mouth:'grin',brow:'up',arms:{R:{at:[1268,752],hand:'hold',ha:.1},L:{to:[-2,1.4],hand:'open',ha:-2.7,th:-1}}});
 box(1262,706,104,72,{fill:'#7b8794',w:3});person('ishaan',{x:1190,y:590,s:58,only:'arms',arms:{R:{at:[1262,752],hand:'hold',ha:.1}}});
 obj(rrect(958,540,48,44,8),{fill:C.white,w:3});line([1005,554],[1020,554],{w:4});line([1005,570],[1020,570],{w:4});pen([[958,566],[930,620],[985,660],[940,720],[990,760]],{w:3.4});
 person('divya',{x:1640,y:400,s:52,legs:{},look:[-1,0],mouth:'smile',eyes:'happy',arms:{L:{to:[-2.4,.4],hand:'open',ha:-1.75,th:-1},R:{to:[1.45,5.15]}}});
 say("It's okay. Take it.",980,160,92)});
