// The ending: morning comes up, the camera climbs past everyone, then the vine wraps the whole building.
const ENDING=(()=>{
const{ease,sm,lin,blink}=DIVYA.kit,DUR=25;
const V=[['narrator',1.47,.02,1.25],['narrator',3,1.4,3.05],['narrator',5.2,7.75,15.28]];
const CAPS=[[1.6,2.85,"One sentence each."],[3,4.85,"That's all any of them said."],[5.25,8.5,"If somebody still won't listen, or you're scared of them,"],[8.6,10,"stop explaining."],[10.05,12.9,"Get somewhere safe, and call someone you trust."]],SRT=CAPS;
const KEY=[[0,960,540,1],[3.1,960,540,1],[5.3,960,800,1.95],[12.1,960,300,1.95],[14.2,960,540,1],[18.6,960,535,1],[20.1,960,400,.84],[DUR,960,397,.85]];
function cam(t){let i=0;while(i<KEY.length-2&&t>=KEY[i+1][0])i++;const a=KEY[i],b=KEY[i+1],k=(b[0]-a[0])>6?sm(t,a[0],b[0])*.5+.5*clamp((t-a[0])/(b[0]-a[0])):ease((t-a[0])/(b[0]-a[0])),z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k));return[lerp(a[1],b[1],k),lerp(a[2],b[2],k),z]}
const hx=(a,b,k)=>'#'+[1,3,5].map(i=>Math.round(lerp(parseInt(a.slice(i,i+2),16),parseInt(b.slice(i,i+2),16),k)).toString(16).padStart(2,'0')).join('');
const FLOWER=[(x,y,r,q)=>morningGlory(x,y,r,q),(x,y,r,q)=>SAMEER.marigold(x,y,r,q),(x,y,r,q)=>ANU.jasmine(x,y,r,q),(x,y,r)=>NIKITA.lotus(x,y,r),(x,y,r,q)=>KAVITA.lily(x,y,r,q),(x,y,r,q)=>TANVI.hibiscus(x,y,r,q)];
const LV=[[448,955],[462,800],[440,640],[460,470],[440,300],[456,150],[520,44],[680,30],[830,42],[965,30]],RV=[[1472,955],[1458,800],[1480,640],[1460,470],[1480,300],[1464,150],[1400,44],[1240,30],[1090,42],[955,30]];
function scaled(x,y,k,fn){for(const n in LY){LY[n].save();LY[n].translate(x,y);LY[n].scale(k,k)}fn();for(const n in LY)LY[n].restore()}
const LIT={divya:.95,sameer:1.1,meera:1.25,nikita:1.4,tanvi:1.55};
function home(t,T){const k=sm(t,.45,1.5),nt=C.night,sky=hx(nt,'#bcdfe8',k);C.night=sky;HOOK.building(T,id=>id==='moon'?(k>0?-1:0):LIT[id]&&t>=LIT[id]?600+T:null);C.night=nt;
 if(k>0){seed(2200);if(k<.6)blob(ell(250,190,46),hx('#fbf6ea',sky,k/.6),{over:true,dx:0,dy:0});
  if(k>.35){const y=lerp(330,118,sm(t,.8,1.8));blob(ell(180,y,72),'#fbe6b0',{over:true,dx:0,dy:0,a:.8});blob(ell(180,y,42),C.mustard,{over:true,dx:0,dy:0});pen(ell(180,y,42),{w:2.6,closed:true})}
  for(const[f,q,id]of[[0,1],[1,0],[3,0],[4,1],[2,1],[4,0,'divya'],[3,1,'sameer'],[2,0,'meera'],[1,1,'nikita'],[0,0,'tanvi']]){if(id&&t>=LIT[id])continue;const[x,y]=HOOK.cell(f,q);seed(2210+f*3+q);box(x,y,330,128,{fill:hx('#8292aa','#d5e9ec',k),w:3});line([x+165,y],[x+165,y+128],{w:2.2})}}
 const s=ANU.sills();s.row(4,0,FLOWER[0]);s.row(3,1,FLOWER[1]);s.row(2,0,FLOWER[2]);s.row(1,1,FLOWER[3]);s.row(2,1,FLOWER[4]);s.row(0,0,FLOWER[5]);
 // breakfast on the front steps
 if(t>1.6){seed(2230);box(884,776,152,176,{fill:'#a9764f',w:3.2});box(900,792,120,160,{fill:'#fbe3a4',w:2.6});obj([[900,792],[868,806],[868,962],[900,952]],{straight:true,fill:'#c08a5f',w:2.6});
 for(const[x,y,w]of[[850,950,220],[828,970,264],[806,990,308]])box(x,y,w,22,{fill:'#d9cbb8',w:2.6});
 const sp=false;scaled(960,712,.335,()=>{const b=Math.floor(t*1.5)%3;KAVITA.sit('kavita',-112,{look:[1,0],mouth:sp?(Math.floor(t*7)%2?'talk':'small'):b?'grin':'smile',brow:'calm',eyes:blink(T,.3)?'closed':'open',tilt:.03*Math.sin(t*3),arms:{L:{to:[-.9,5.2]},R:{to:[.7,3.3],hand:'hold',ha:-.6}}})();KAVITA.sit('arjun',124,{look:[-1,0],mouth:b===1&&!sp?'talk':'smile',brow:'up',eyes:blink(T,1.7)?'closed':'open',arms:{L:{to:[-.7,3.3],hand:'hold',ha:-2.4},R:{to:[1.1,5.2]}}},'#8b94a6')();
  for(const[x,q]of[[-62,'#f1c04f'],[76,'#e58fa6']]){seed(2240);obj([[x-17,505],[x+17,505],[x+13,550],[x-13,550]],{straight:true,fill:q,w:4});for(const d of[-6,6])pen([0,1,2,3].map(i=>[x+d+Math.sin(i*1.6-t*3)*5,496-i*15]),{w:4,p:.6})}})}
 // the vine wraps the building; every name arrives when the vine reaches that floor
 const g0=12.7,g1=18.7,g=clamp((t-g0)/(g1-g0));if(g>.004){for(const[P,o]of[[LV,0],[RV,3]]){seed(2300+o);vineOn(P,{gap:8,w:15,k:g});const Q=resample(spline(P,3),4);for(let i=0;i<19;i++){const u=(i+.6)/19.2,at=g0+(g1-g0)*u+.12,h=sm(t,at,at+.5);if(h>.05){const p=Q[Math.floor(u*(Q.length-1))];seed(2320+i+o*20);FLOWER[(i+o)%6](p[0]+(i%2?9:-9),p[1],(i%2?19:27)*h*(1+.22*Math.sin(Math.PI*h)),i*.7+.05*Math.sin(T*1.6+i))}}}}
 for(const[n,f,q,at]of[['Time',4,0,13.4],['Sexual',-1,1,13.8],['Material',3,1,14.4],['Physical',2,0,15.3],['Intellectual',1,1,16.1],['Emotional',0,0,16.9]]){const h=lin(t,at,at+.25);if(h<=0)continue;const g=LY.graph;g.font='40px CB';const w=g.measureText(n).width+44,x=f<0?1136:q?1512:408-w,yy=f<0?1000:HOOK.cell(f,q)[1]+84,b=h*(1+.12*Math.sin(Math.PI*h));seed(2400+f);blob(rrect(x+w/2*(1-b),yy-12-28*b,w*b,56*b,14),C.mustard,{dx:0,dy:0,over:true,a:1});if(h>.9)text(n,x+22,yy,40,{rot:0})}
 if(t>19.6){const L='Which window is yours?',g=LY.graph;g.font='150px CB';const w=g.measureText(L).width,x=960-w/2,n=Math.ceil(L.length*lin(t,20,21));seed(2450);if(n>0)text(L.slice(0,n),x,-74,150,{rot:0});const u=lin(t,20.9,21.5);if(u>.02)pen([[x,-32],[lerp(x,960,u),-39],[lerp(x,x+w,u),-33]],{layer:'coral',w:11,ta:.03,tb:.08})}}
function chipAt(ctx,t){const q=CAPS.find(c=>t>=c[0]&&t<c[1]);if(q){ctx.font='48px CB';const w=ctx.measureText(q[2]).width+72,x=90,y=966;ctx.fillStyle='#8a7a68';ctx.fillRect(x+8,y+8,w,72);ctx.fillStyle='#fdf8ee';ctx.fillRect(x,y,w,72);ctx.fillStyle='#43362e';ctx.textAlign='left';ctx.fillText(q[2],x+36,y+51)}}
function draw(ctx,t){const T=Math.floor(t*12+1e-6)/12;setCam(...cam(t));seed(3);clearAll();home(T,T);compositeCam(ctx);chipAt(ctx,t)}
return{dur:DUR,V,CAPS,SRT,FLT:[],RW:[],draw}})();
