// Hook, 0:00-0:31. Six windows, one lie. The camera travels over one page; people act by changing pose.
const HOOK=(()=>{
const ease=x=>{x=clamp(x);return x*x*x*(x*(x*6-15)+10)},sm=(t,a,b)=>ease((t-a)/(b-a));
const bx=470,bw=980,fy=[90,262,434,606,778],fh=172,sx=880,sw=160,WW=330,WH=128;
const cell=(f,c)=>[c?sx+sw+40:bx+40,fy[f]+20];
// window, voice start in the film, clip in/out, when the smile drops
const CUES={divya:{at:.815,a:.015,b:1.2,drop:25.3},sameer:{at:3.75,a:.1,b:1.45,drop:25.95},meera:{at:5.95,a:.95,b:3.36,drop:26.55},nikita:{at:8.85,a:.05,b:1.6,drop:27.5},kavita:{at:10.75,a:.02,b:2.16,drop:27.05},tanvi:{at:13.25,a:0,b:1.95,drop:28}};
const NARR=[{at:16.2,a:0,b:4.7},{at:21.5,a:5.05,b:7.5},{at:24.7,a:7.62,b:12.1},{at:30.2,a:12.25,b:17.8}];
const CAPS=[[.85,2.6,"It's okay!"],[3.75,5.25,"It's okay, bro."],[6.2,8.35,"It's okay, she's shy."],[8.85,10.45,"It's okay, Aunty."],[10.75,12.9,"It's okay, Ma, just a work dinner."],[13.25,15.2,"It's okay, tell me."],
 [16.2,17.6,"It's nine o'clock."],[17.8,20.95,"Six people in this building just said 'it's okay'."],[21.5,24,"Thing is... none of them wanted to."],[24.75,26.05,"They wanted to say no."],[26.2,29.3,"They just couldn't, because they've never set any boundaries."],[30.25,33.15,"So let's see what life is like for them without boundaries."],[33.3,36.2,"And then, what changes once they have some."]];
const wc=(f,c)=>{const[x,y]=cell(f,c);return[x+WW/2,y+WH/2+6]};
const KEY=[[0,...wc(4,0),5.35],[2.75,...wc(4,0),5.1],[3.55,...wc(3,1),5],[5.25,...wc(3,1),4.85],[5.9,...wc(2,0),4.75],[8.3,...wc(2,0),4.6],[8.8,...wc(1,1),4.6],[10.35,...wc(1,1),4.5],[10.8,...wc(2,1),4.5],[12.85,...wc(2,1),4.4],[13.3,...wc(0,0),4.4],[15,...wc(0,0),4.3],[16.4,960,540,1],[23.7,960,540,1.015],[25.1,960,775,2],[28.4,960,325,2],[30.1,960,540,1.015],[37.6,960,543,1.04]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],still=Math.hypot(a[1]-b[1],a[2]-b[2])<40,k=still?clamp((t-a[0])/(b[0]-a[0])):ease((t-a[0])/(b[0]-a[0]));
 let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k)),x=lerp(a[1],b[1],k),y=lerp(a[2],b[2],k);
 if(b[3]<2&&a[3]>2){const q=(1/z-1/a[3])/(1/b[3]-1/a[3]);x=lerp(a[1],b[1],q);y=lerp(a[2],b[2],q)}   // pull back around a fixed point
 else if(!still&&a[3]>2)z*=1-.3*Math.sin(Math.PI*k);
 return[x,y,z]}
// mouth and eyes from the cue: talk while speaking, hold the false smile, then drop it
const blink=(t,o)=>{const p=(t+o)%3.7;return p>3.55};
function face(id,t,o={}){if(t>100)return{mouth:id!=='sameer'||t>500?'smile':'flat',brow:id!=='sameer'||t>500?'calm':'worried',eyes:blink(t,1)?'closed':'open',look:id==='divya'?[.6,.4]:[-.4,.8],tilt:0};const c=CUES[id],end=c.at+c.b-c.a,sp=t>=c.at+.05&&t<end-.12,dr=t>=c.drop,k=Math.floor(t*8);
 return{mouth:dr?(o.sad||'flat'):sp?(['talk','grin','talk','forced'][k%4]):'forced',brow:dr?'worried':sp?'up':(o.brow||'calm'),eyes:!sp&&blink(t,c.at)?'closed':dr?(id==='tanvi'?'tired':'open'):(o.eyes||'open'),look:dr?[0,.9]:(o.look||[0,0]),tilt:dr?.07:(sp?.035*Math.sin(t*5.5):0)}}
const bob=(t,o,a=.6)=>Math.sin(t*2.1+o)*a;
const table=(x,y)=>obj([[x-6,y+107],[x+WW+6,y+106],[x+WW+6,y+140],[x-6,y+140]],{straight:true,fill:C.wood,w:3});
const dish=(x,y,r)=>{obj(ell(x,y,r,r*.3),{fill:C.steel,w:2.2,dx:1.5,dy:1});blob(ell(x-r*.25,y-.5,r*.34,r*.14),C.white,{over:true,dx:0,dy:0});blob(ell(x+r*.3,y,r*.26,r*.12),'#dda63a',{over:true,dx:0,dy:0})};
const wisps=(x,y,h,t)=>{for(const k of[-5,0,5])pen([0,1,2,3,4].map(i=>[x+k+Math.sin(i*1.5-t*3+k)*1.9,y-h*i/4]),{w:1.8,p:.75,tb:.5})};
const ROOM={
 divya(x,y,t){const f=face('divya',t,{look:t>2?[.9,.2]:[0,0]}),v=t<.85?0:1;
  person('husband',{x:x+52,y:y+52+bob(t,2,.4),s:22,cut:5,look:[1,0],mouth:t>500?'smile':'flat',brow:t>500?'calm':'worried',eyes:blink(t,1.2)?'closed':'open'});
  person('ishaan',{x:x+272,y:y+66+bob(t,1,.4),s:19,cut:4.4,look:t<29||t>500?[-1,-.2]:[0,.8],mouth:t>500?'grin':'small',brow:'up',eyes:blink(t,2.4)?'closed':'open',arms:{L:{to:[-1.5,1.9],hand:'hold',ha:-1.2}}});line([x+243,y+100],[x+240,y+80],{w:2.6});obj(ell(x+239.5,y+76,3,5),{fill:C.steel,w:1.6,dx:.5,dy:.5});
  const px=x+160,py=y+47+bob(t,0,.5);person('divya',{x:px,y:py,s:25,cut:5,...f,mouth:v?f.mouth:'flat',brow:v?f.brow:'worried',arms:t>100?{}:{R:{to:[1.08,.48],hand:'hold',ha:-1.7}}});if(t<100)phone(px+32,py+5,36,.1);
  table(x,y);dish(x+70,y+116,20);dish(x+165,y+117,23);dish(x+262,y+116,17);wisps(x+165,y+113,20,t)},
 sameer(x,y,t){box(x+16,y+24,62,5,{fill:C.wood,w:2});for(const[a,h,c]of[[22,17,'#dc9f86'],[35,13,'#8fb0d6'],[50,19,'#a9c79a']])box(x+a,y+24-h,11,h,{fill:c,w:1.8});box(x+246,y+18,58,48,{fill:C.night,w:2.4});line([x+275,y+18],[x+275,y+66],{w:1.8});
  const f=face('sameer',t,{look:t<5.3?[.4,.8]:[0,0]}),px=x+165,py=y+46+bob(t,.7,.5);person('sameer',{x:px,y:py,s:25,cut:5,...f,arms:{L:t>100?{to:[-.75,2.2+.58*Math.sin(t*2.6)],hand:'hold',ha:-1}:{to:[-.55,3],hand:'hold',ha:.5},R:{to:[1.75,2.35],hand:'hold',ha:-1.2,force:1}}});phone(px+48,py+50,36,.14,{face:'#cfe0ea'});if(t>100){const hx=px-17,hy=py+(2.2+.58*Math.sin(t*2.6))*25-3;line([hx-2,hy+2],[hx+12,hy-9],{w:1.5});for(const d of[0,3,6])pen([[hx+9+d,hy-9],[hx+8+d,hy-3],[hx+10+d,hy+4]],{w:1.7,layer:'graph'});blob(ell(hx+12,hy-6,5,3.4),'#f0cf62',{over:true,dx:0,dy:0,amp:.3})}
  table(x,y);const qx=x+136,qy=y+98;obj([[qx-24,qy],[qx+24,qy],[qx+20,qy+20],[qx-20,qy+20]],{fill:'#9a9fa3',w:2.4});obj(ell(qx,qy,24,5.5),{fill:'#f0cf6b',w:2.2,dx:1,dy:.5});for(let i=0;i<5;i++)pen([[qx-17+i*7,qy+1],[qx-14+i*7,qy-2],[qx-11+i*7,qy+1]],{w:1.4});line([qx+24,qy+4],[qx+48,qy+1],{w:5});wisps(qx,qy-6,24,t)},
 meera(x,y,t){box(x+196,y+4,112,136,{fill:'#c9a27a',w:2.6});box(x+206,y+12,92,130,{fill:'#dfe4e2',w:2});
  if(t>100){person('uncle',{x:x+250,y:y+48+bob(t,1.7,.7),s:27,cut:5,mouth:'smile',look:[-1,.3],eyes:blink(t,.8)?'closed':'open'});person('meera',{x:x+82,y:y+45+bob(t,.2,.5),s:25,cut:5,...face('meera',t)});const ax=x+134,ay=y+80;person('anu',{x:ax,y:ay,s:18,cut:4,look:[.9,-.4],mouth:'smile',brow:'up',eyes:blink(t,3)?'closed':'open',arms:{L:{at:[ax-3,ay+47],hand:'none'},R:{at:[ax+3,ay+47],hand:'none'}}});namaste(ax,ay+41,18,CAST.anu.skin);return}
  const o=sm(t,5.7,6.2),lk=t>=CUES.meera.drop;person('uncle',{x:x+250-o*8,y:y+46+bob(t,1.7,.7),s:27,cut:5,mouth:lk?'smile':'grin',brow:'up',look:[-1,.3],eyes:blink(t,.8)?'closed':'open',arms:{L:{force:-1,to:[lerp(-2.8,-3,o),lerp(2.6,1.1,o)],hand:'open',ha:lerp(2.2,-2.3,o),th:-1},R:{force:1,to:[lerp(2.7,2.8,o),lerp(2.6,1,o)],hand:'open',ha:lerp(1,-.8,o)}}});
  const f=face('meera',t,{look:[.8,0]}),px=x+82,py=y+45+bob(t,.2,.5);person('meera',{x:px,y:py,s:25,cut:5,...f});
  const hd=sm(t,6.6,7);person('anu',{x:x+128-hd*9,y:y+80,s:18,cut:4,look:[.9,-.6],mouth:hd>.5?'sad':'flat',brow:'worried',tilt:-.12*hd,eyes:blink(t,3)?'closed':'wide'});},
 nikita(x,y,t){const j=t>9.9&&t<13?Math.sin(t*22)*1.1:0,lk=t<29;person('cousin',{x:x+48,y:y+52+j,s:22,cut:5,mouth:'grin',eyes:'happy',brow:'up',look:[1,0]});
  person('aunty',{x:x+132,y:y+48+bob(t,.4,.6),s:25,cut:5,mouth:t<8.8?(Math.floor(t*8)%2?'talk':'smile'):'smile',brow:'up',look:[1,0],arms:{R:{to:[2.45,2.1+.18*Math.sin(t*9)*(t<10)],hand:'point',ha:-.2}}});
  const f=face('nikita',t,{look:[-.7,0]}),px=x+250;person('nikita',{x:px,y:y+47+bob(t,1.1,.5),s:25,cut:5,...f});
  table(x,y);dish(x+60,y+116,19);bowl(x+150,y+109,15,C.steel,'#e0a93c');dish(x+246,y+116,21)},
 kavita(x,y,t){obj(ell(x+254,y+52,27,37),{fill:'#cfe0ea',w:3});line([x+244,y+36],[x+262,y+30],{w:1.5});obj(ell(x+254,y+52,27,37),{line:false,occ:false});box(x+214,y+100,82,40,{fill:C.wood,w:2.4});for(const[a,c]of[[226,'#e58fa6'],[240,'#b3a4dc'],[272,'#8fb0d6']])box(x+a,y+87,9,13,{fill:c,w:1.7});
  const f=face('kavita',t,{look:[-.4,.1]}),px=x+140,py=y+46+bob(t,.9,.5),w=t<CUES.kavita.drop?Math.sin(t*7)*.06:0,on=t<CUES.kavita.drop;person('kavita',{x:px,y:py,s:25,cut:5,...f,arms:{R:{to:[1.1,.5],hand:'hold',ha:-1.7},...(on?{L:{to:[-1.28+w,.98],hand:'hold',ha:-1.0,th:-1}}:{L:{to:[-1.5,4],hand:'rest',ha:1.7}})}});phone(px+32,py+5,36,.1)},
 tanvi(x,y,t){if(t>500){const px=x+150,py=y+50+bob(t,.3,.5),g=Math.floor(t*1.2)%3;person('tanvi',{x:px,y:py,s:25,cut:5,look:[.6,0],mouth:g?'grin':'talk',brow:'up',eyes:g===1?'happy':blink(t,.3)?'closed':'open',tilt:.04*Math.sin(t*3),arms:{R:{to:[1.08,.5],hand:'hold',ha:-1.7}}});phone(px+32,py+6,36,.1);table(x,y);obj([[x+238,y+88],[x+260,y+88],[x+258,y+114],[x+240,y+114]],{straight:true,fill:'#e8956f',w:2.2});box(x+26,y+20,72,46,{fill:C.white,w:2.2});box(x+26,y+20,72,11,{fill:'#8fb0d6',w:2});text('Sunday',x+36,y+54,20,{rot:0});return}
  box(x+66,y+22,196,120,{fill:'#b88a62',w:3});obj([[x+100,y+60],[x+116,y+40],[x+196,y+38],[x+214,y+58],[x+208,y+104],[x+104,y+104]],{fill:C.white,w:2.2});for(const[i,c]of[[0,'#e58fa6'],[1,'#a9c79a'],[2,'#f1c04f']]){const q=x+280+i*15;box(q,y+90,10,13,{fill:c,w:1.6})}box(x+274,y+103,60,40,{fill:C.wood,w:2.2});
  const f=face('tanvi',t,{eyes:'tired'}),px=x+154,py=y+55+bob(t,.3,.5);person('tanvi',{x:px,y:py,s:25,cut:5,...f,arms:{R:{to:[1.08,.5],hand:'hold',ha:-1.7}}});phone(px+32,py+6,36,.1);
  obj([[x+36,y+142],[x+48,y+108],[x+110,y+98],[x+160,y+103],[x+214,y+97],[x+268,y+110],[x+276,y+142]],{fill:'#c9b7dd',w:3});for(const k of[84,150,226])pen([[x+k,y+106],[x+k+5,y+116],[x+k,y+127]],{w:1.6})}};
const LAY=[[0,0,'tanvi'],[0,1,''],[1,0,''],[1,1,'nikita'],[2,0,'meera'],[2,1,'kavita'],[3,0,''],[3,1,'sameer'],[4,0,'divya'],[4,1,'']];
function building(t,tm){
 blob(spline([[90,60],[960,30],[1830,70],[1870,520],[1840,1000],[960,1030],[80,1000],[50,520]],6,true),C.night,{dx:0,dy:0,amp:5,a:.8});
 for(let i=0;i<46;i++){const x=rnd(110,1800),y=rnd(80,620),r=rnd(2,4)*(1+.22*Math.sin(t*1.8+i*2.4));if(x>430&&x<1490||tm&&tm('divya')>500)continue;blob(ell(x,y,r),C.white,{over:true,dx:0,dy:0,amp:.2})}
 if(!(tm&&tm('moon')===-1)){blob(ell(250,190,46),C.white,{over:true,dx:0,dy:0});pen(ell(250,190,46),{w:2.4,closed:true})}
 box(bx-30,58,bw+60,34,{fill:C.wood});box(bx,90,bw,862,{fill:'#d9cbb8',w:4});
 fy.forEach((y,f)=>{if(f)line([bx,y],[bx+bw,y],{w:3.4})});line([sx,90],[sx,950],{w:3});line([sx+sw,90],[sx+sw,950],{w:3});
 for(let f=0;f<5;f++)for(let i=0;i<6;i++){const y=fy[f],a=f%2?1:-1,x=a>0?sx+14+i*22:sx+sw-14-i*22;pen([[x,y+fh-10-i*13],[x+a*22,y+fh-10-i*13],[x+a*22,y+fh-23-i*13]],{w:2,straight:true,p:.8})}
 line([330,952],[1590,952],{w:4});
 LAY.forEach(([f,c,id],i)=>{const[x,y]=cell(f,c),hw=W/2/Z+20,hh=H/2/Z+20;if(x>CX+hw||x+WW<CX-hw||y>CY+hh||y+WH<CY-hh)return;seed(500+i*13);
  if(!id||tm&&tm(id)===null){box(x,y,WW,WH,{fill:'#8292aa',w:3});line([x+WW/2,y],[x+WW/2,y+WH],{w:2.2});return}
  const P=rect(x,y,WW,WH,0);occ(P);blob(P,(tm?tm(id):t)>=CUES[id].drop&&!(tm&&tm(id)>100)?'#e6cd9a':C.glow,{dx:0,dy:0,a:1,amp:0});clipTo(P,()=>ROOM[id](x,y,tm?tm(id):t));seed(900+i);
  for(let q=0;q<4;q++)line(P[q],P[(q+1)%4],{w:4.4,ta:.01,tb:.01});box(x-8,y+WH,WW+16,9,{fill:C.wood,w:2.6})})}
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(!q)return;ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}
return{building,cell,wc,ease,dur:37.6,CUES,NARR,CAPS,draw(ctx,t){const T=Math.floor(t*12+1e-6)/12;setCam(...cam(t));seed(3);clearAll();building(T);compositeCam(ctx);chipAt(ctx,t)}}
})();
window.HOOKDATA=HOOK;
