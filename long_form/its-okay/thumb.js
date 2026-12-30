// YouTube thumbnail: still.mjs its-okay 0 --q part=thumb
const THUMB=(()=>{
const F0={over:true,dx:0,dy:0,a:1};
function big(s,x,y,sz,col){const c=LY.fill;c.save();c.translate(x,y);c.rotate(-.03);c.font=`${sz}px CB`;c.fillStyle=col;for(const d of[0,3,6])c.fillText(s,d,d*.5);c.restore()}
function words(){big("I can't",60,322,330,'#fffaf0');
 const Q=[[62,392],[985,362],[998,672],[52,700]];seed(40);blob(Q.map(([x,y])=>[x+14,y+16]),'#1f2436',F0);blob(Q,'#d4532f',F0);big('say no.',112,600,305,'#fffaf0')}
function draw(ctx){setCam(W/2,H/2,1);seed(3);clearAll();
 blob([[-60,-60],[1980,-60],[1980,1140],[-60,1140]],'#46527a',{dx:0,dy:0,a:1});
 seed(5);blob(ell(1450,600,560,590),'#5d6689',F0);blob(ell(1450,620,440,470),'#f8d984',F0);
 // late: the clock on the wall
 seed(8);const cx=1772,cy=190,r=118;obj(ell(cx,cy,r),{fill:'#fffaf0',w:9});for(let i=0;i<12;i++){const a=i*TAU/12;line([cx+Math.sin(a)*r*.76,cy-Math.cos(a)*r*.76],[cx+Math.sin(a)*r*.88,cy-Math.cos(a)*r*.88],{w:5})}
 line([cx,cy],[cx-r*.5,cy],{w:13});line([cx,cy],[cx,cy-r*.68],{w:9});
 seed(22);inkArm([[1990,960],[1880,760],[1890,560],[1800,400]],80);
 // Divya, worried
 const x=1430,y=505,s=232,fx=-.6*.24,fy=.3*.15,hp=(u,v)=>[x+(u+fx)*s,y+(v+fy)*s];
 person('divya',{x,y,s,cut:4.6,look:[-.6,.3],mouth:'none',brow:'worried',eyes:'wide',arms:{}});
 seed(31);for(const k of[-1,1])pen([hp(k*.16,-.47),hp(k*.38,-.36),hp(k*.62,-.22)],{w:17,ta:.1,tb:.2});
 pen([hp(-.27,.84),hp(-.13,.73),hp(.02,.72),hp(.16,.75),hp(.29,.86)],{w:14,ta:.1,tb:.1});
 seed(41);const dx=x+205,dy=y-95;obj([[dx,dy-54],[dx+25,dy-6],[dx+24,dy+19],[dx,dy+32],[dx-24,dy+19],[dx-25,dy-6]],{fill:'#bfe3f2',w:5,dx:3,dy:3});
 // the call
 seed(23);inkArm([[760,960],[960,1010],[1180,930],[1420,985],[1660,900]],100);seed(24);inkArm([[840,820],[960,790],[1050,850],[1150,790]],64);
 const px=640,py=930,pw=470,ph=520,B=rrect(px-pw/2,py-ph/2+60,pw,ph,46);seed(50);blob(rrect(px-pw/2-26,py-ph/2+34,pw+52,ph+60,60),INK,{...F0,amp:7});obj(B,{fill:'#b4d3df',w:8});
 clipTo(B,()=>person('boss',{x:px,y:py+20,s:112,cut:5,look:[.7,-.1],mouth:'talk',brow:'angry',arms:{}}));
 words();compositeCam(ctx)}
return{dur:2,draw}})();
