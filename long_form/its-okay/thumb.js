// YouTube thumbnail: still.mjs its-okay 0 --q part=thumb
const THUMB=(()=>{
function sheet(col){blob([[-60,-60],[1980,-60],[1980,1140],[-60,1140]],col,{dx:0,dy:0,a:1})}
function words(){for(const d of[0,3,6])text("It's okay!",50+d,420+d*.5,330,{rot:-.03,p:1});
 const c=LY.fill,Q=[[130,585],[965,554],[978,836],[118,862]];seed(40);blob(Q.map(([x,y])=>[x+14,y+16]),'#43362e',{over:true,dx:0,dy:0,a:1});blob(Q,'#d4532f',{over:true,dx:0,dy:0,a:1});
 c.save();c.translate(172,794);c.rotate(-.03);c.font='270px CB';c.fillStyle='#fffaf0';c.fillText("It's not.",0,0);c.fillText("It's not.",5,3);c.restore()}
function drop(x,y,r){obj([[x,y-r*1.7],[x+r*.8,y-r*.2],[x+r*.75,y+r*.6],[x,y+r],[x-r*.75,y+r*.6],[x-r*.8,y-r*.2]],{fill:'#bfe3f2',w:5,dx:3,dy:3})}
function A(){sheet('#f5cf63');seed(5);blob(ell(1420,560,600,600),'#fbe7a4',{dx:0,dy:0,a:1});
 // ink behind
 seed(21);inkArm([[1990,120],[1700,40],[1380,60],[1180,40],[1060,110]],70);seed(22);inkArm([[1990,900],[1830,700],[1850,420],[1740,250]],80);
 person('divya',{x:1420,y:480,s:222,cut:4.6,look:[-.5,-.15],mouth:'forced',brow:'worried',eyes:'wide',tilt:-.05,arms:{}});
 seed(23);inkArm([[1990,1040],[1700,930],[1400,985],[1120,900],[1010,960]],95);seed(24);inkArm([[1085,1140],[1110,960],[1060,800],[1120,640]],62);seed(25);inkArm([[1990,620],[1800,790],[1640,860],[1530,800]],60);
 seed(41);drop(1545,345,30);words()}
function draw(ctx,t){setCam(W/2,H/2,1);seed(3);clearAll();A();compositeCam(ctx)}
return{dur:2,draw}})();
