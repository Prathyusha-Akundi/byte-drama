import os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.chdir(os.path.dirname(os.path.abspath(__file__)))
GL=['--use-angle=metal','--ignore-gpu-blocklist'] if sys.platform=='darwin' else ['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
import sys,json,base64,os,subprocess,http.server,threading,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
cv2.setNumThreads(1);W,H,FPS=1080,1920,30
J=json.load(open('t.json'));T=J['L'];DUR=J['dur'];XF=.3
at=lambda x:next(l['a'] for l in T if l['x'].startswith(x));b=lambda x:next(l['b'] for l in T if l['x'].startswith(x))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT));threading.Thread(target=srv.serve_forever,daemon=True).start()
hexc=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],'f4')
tint=lambda a,c:(a[...,None].astype('f4')*hexc(c)/255).astype('u1')
def ss(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
C=[]
def lay(lines,font,size,lh,y,cols=('fff4e0','ffb04a'),lang=None):
    f=ImageFont.truetype(font,size);h=lh*len(lines)+90;ims=[Image.new('L',(W,h),0) for _ in(0,1)];ds=[ImageDraw.Draw(i) for i in ims]
    for i,ln in enumerate(lines):
        P=ln.split('*');w=sum(f.getlength(p) for p in P);assert w<985,(ln,w);x=(W-w)/2
        for j,p in enumerate(P):ds[j%2].text((x,30+i*lh),p,font=f,fill=255,language=lang);x+=f.getlength(p)
    m1,m2=map(np.array,ims);m=cv2.max(m1,m2);sh=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.dilate(m,np.ones((11,11))),(0,0),12),alpha=.9)
    return cv2.add(tint(m1,cols[0]),tint(m2,cols[1])),255-cv2.max(m,sh),y
def cap(a,e,text,**k):
    l=text.split('\n');C.append((a,e,lay(l,'../../assets/fonts/cg700.ttf',90,102,k.get('y',1385 if len(l)>1 else 1425))))
def two(k,a,e,split,t1,t2):
    m=at(k)+split;cap(at(k)-.05,m,t1);cap(m,b(k)+e,t2)
two('Some insults',0,.25,1.75,"Some insults are said\n*so softly,*","*nobody else*\neven notices.")
cap(at('But you do')-.05,b('But you do')+1.0,"But *you* do.")
two('And the moment',0,.35,1.3,"And the moment *you* react,","you become *the problem.*")
two('They need',0,.25,1.35,"They need that *reaction.*","So *don't give it.*")
a=at('Not a reply');cap(a-.05,a+1.0,"Not a reply.");cap(a+1.0,a+1.95,"Not a tear.");cap(a+1.95,b('Not a reply')+.4,"Not even *a look.*")
cap(at('But ign')-.05,b('But ign')+.25,"But ignoring\nis *not tolerating.*");cap(at('Tolerating')-.05,b('Tolerating')+.3,"Tolerating is sitting there,\nand *swallowing it.*")
cap(at('Ignoring is')-.05,b('Ignoring is')+.5,"Ignoring is\n*closing the door.*")
cap(at('In the Gita')-.05,b('In the Gita')+.2,"In the Gita, Krishna says\nwho is *dear to him.*")
two('One who',0,.6,1.6,"One who\n*disturbs no one,*","and whom no one\n*can disturb.*")
cap(at("So don't let")-.05,b("So don't let")+.2,"So don't let their words\nspoil *your peace.*");cap(at("And don't spoil")-.05,b("And don't spoil")+.4,"And don't spoil *theirs.*")
two('How?',0,.25,.62,"*How?*","Take them out of\nyour *inner circle.*")
cap(at('Fewer')-.05,b('Fewer')+.2,"*Fewer* calls.");cap(at('Shorter')-.05,b('Shorter')+.2,"*Shorter* visits.")
two('And your',0,.45,2.75,"And your plans,\nyour problems, your news?","No longer *theirs to know.*")
two('Slowly',0,.25,1.95,"Slowly, they leave\nyour story,","and join *the audience.*")
cap(at('Watching')-.05,b('Watching')+.4,"Watching you move\nforward, *without them.*")
cap(at('And you?')-.05,b('And you?')+.2,"And *you?*");cap(at("You're not")-.05,DUR+1,"You're not even\n*looking back.*")
g=at('In the Gita');e=b('One who')+.75
for i,s in enumerate(['यस्मान्नोद्विजते लोको','लोकान्नोद्विजते च यः ।','हर्षामर्षभयोद्वेगैर्मुक्तो','यः स च मे प्रियः ॥']):C.append((g+.5+i*.55,e,lay([s],'../../assets/fonts/tiro.ttf',72,110,270+i*108,('ffd592','ffd592'),'sa')))
C.append((g,e,lay(['BHAGAVAD GITA  12.15'],'../../assets/fonts/cg600.ttf',42,60,165,('ffe0b8','fff'+'fff'))))
C.append((b("You're not")+.6,DUR+1,lay(['A modern reflection, inspired by','Bhagavad Gita 12.15'],'../../assets/fonts/cg600.ttf',46,56,1625,('fff0dc','ffffff'))))
rg=np.random.default_rng(5);GR=[rg.integers(0,7,(H,W,1),'u1').repeat(3,2) for _ in range(6)]
vy,vx=np.mgrid[0:H,0:W];VG=cv2.merge([np.clip(255*(1-.36*(((vx-W/2)/(W*.78))**2+((vy-H/2)/(H*.7))**2)**1.5),0,255).astype('u1')]*3)
pw=sync_playwright().start();br=pw.chromium.launch(args=GL);pg=br.new_page(viewport=dict(width=300,height=300))
pg.on('console',lambda m:print('JS',m.text[:300]) if m.type=='error' else 0);pg.on('pageerror',lambda x:print('ERR',str(x)[:600]))
pg.goto(f'http://127.0.0.1:{srv.server_port}/episodes/01-closing-the-door/index.html');pg.wait_for_function('window.ready',timeout=90000);S=pg.evaluate('S')
def shot(i,t):
    d=pg.evaluate('([i,t])=>draw(i,t)',[i,t]);im=cv2.cvtColor(cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),'u1'),1),cv2.COLOR_BGR2RGB)
    q=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA);q=cv2.subtract(q,(150,150,150,0));q=cv2.add(cv2.GaussianBlur(q,(0,0),4),cv2.GaussianBlur(q,(0,0),14))
    return cv2.add(im,cv2.resize(cv2.convertScaleAbs(q,alpha=.32),(W,H),interpolation=cv2.INTER_LINEAR))
def frame(n):
    t=n/FPS;i=min(8,max(k for k in range(9) if S[k]<=t));im=shot(i,t)
    for j,ed in((i+1,S[i+1]),(i-1,S[i])):
        if 0<=j<9 and abs(t-ed)<XF/2:w=.5-abs(t-ed)/XF;im=cv2.addWeighted(im,1-w,shot(j,t),w,0)
    im=cv2.multiply(im,VG,scale=1/255)
    for a,e,(rgb,ia,y) in C:
        o=ss(a,a+.18,t)*(1-ss(e-.14,e,t))
        if o>0:
            h=len(ia);y=int(y+(1-ss(a,a+.25,t))*12);d=im[y:y+h];k=255-cv2.convertScaleAbs(255-ia,alpha=o)
            im[y:y+h]=cv2.add(cv2.multiply(d,cv2.merge([k]*3),scale=1/255),cv2.convertScaleAbs(rgb,alpha=o))
    im=cv2.subtract(cv2.add(im,GR[n%6]),np.full_like(im,3))
    if DUR-t<.5:im=cv2.convertScaleAbs(im,alpha=max(0,(DUR-t)/.5))
    return im
SW=int(os.environ.get('SW',360))
if sys.argv[1]=='sheet':
    import time;F=[];t0=time.time();ts=[float(eval(x,dict(S=S))) for x in sys.argv[3:]]
    for x in ts:F.append(cv2.resize(frame(int(x*FPS)),(SW,SW*16//9),interpolation=cv2.INTER_AREA))
    print('s/frame',(time.time()-t0)/len(ts),[round(x,2) for x in S]);n=6;F+=[np.zeros_like(F[0])]*(-len(F)%n);Image.fromarray(np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)])).save(sys.argv[2],quality=90)
else:
    for k in map(int,sys.argv[2:]):   # 2-second chunks
        f=f'c{k:03d}.mp4'
        if os.path.exists(f):continue
        a0,b0=k*60,min((k+1)*60,round(DUR*FPS))
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 tmp{k}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(a0,b0):p.stdin.write(frame(n).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f'tmp{k}.mp4',f)
br.close();pw.stop()
