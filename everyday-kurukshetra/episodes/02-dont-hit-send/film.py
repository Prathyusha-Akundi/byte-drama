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
A=lambda i:T[i]['a']
B=lambda i:T[i]['b']
S_=J['S']
for i,l in enumerate(T):
    if i in(19,20):continue
    if i==25:
        d=l['b']-l['a'];p=[l['a']-.05,l['a']+.27*d,l['a']+.60*d,DUR+1]
        for q,x in enumerate(["The *best revenge* is","not giving your\n*precious time*","to people who\n*disrespect you.*"]):cap(p[q],p[q+1],x)
        continue
    nx=T[i+1]['a']-.08 if i+1<len(T) else DUR+1
    cap(l['a']-.05,min(nx,l['b']+(.55 if l['p']>.9 else .3)) if i+1<len(T) else DUR+1,l['c'],**({'y':540} if i==21 else {}))
g=A(11);e=B(13)+.8
for i,s in enumerate(['शक्नोतीहैव यः सोढुं','प्राक्शरीरविमोक्षणात् ।','कामक्रोधोद्भवं वेगं','स युक्तः स सुखी नरः ॥']):C.append((g+.5+i*.55,e,lay([s],'../../assets/fonts/tiro.ttf',72,110,270+i*108,('ffd592','ffd592'),'sa')))
C.append((g,e,lay(['BHAGAVAD GITA  5.23'],'../../assets/fonts/cg600.ttf',42,60,165,('ffe0b8','ffffff'))))
C.append((B(25)+.7,DUR+1,lay(['A modern reflection, inspired by','Bhagavad Gita 5.23'],'../../assets/fonts/cg600.ttf',46,56,1625,('fff0dc','ffffff'))))
NF=ImageFont.truetype('../../assets/fonts/anton.ttf',128);LF=ImageFont.truetype('../../assets/fonts/cg700.ttf',46)
def left(t):   # seconds left in the day, by story time
    P=[(0,86400),(S_[1],86393),(B(3)+.3,86382),(S_[2]-.2,86372),(A(5),86372),(A(7),80100),(S_[3]-.05,31200),(S_[3]+.01,14400),(A(10),3600),(B(10)+.55,0),(RW0,0),(RW1,86400),(S_[5],86400),(S_[7],86371),(S_[7]+.01,86350),(S_[8],84700),(B(25)+.5,84600),(DUR,84600)]
    return int(np.interp(t,[p[0] for p in P],[p[1] for p in P]))
RW0=S_[4]-0.0;RW1=S_[4]+1.75
def counter(im,t):
    o=ss(.35,.7,t)*(1-ss(RW1+.1,RW1+.35,t))+ss(S_[5]+.1,S_[5]+.4,t)
    if o<=0:return im
    n=left(t);low=n<20000;tx=f'{n:,}';W0=NF.getlength('88,888');L=Image.new('L',(W,300),0);d=ImageDraw.Draw(L);x=(W-sum(NF.getlength(ch) if ch==',' else NF.getlength('8') for ch in tx))/2
    for ch in tx:
        w=NF.getlength('8') if ch!=',' else NF.getlength(',');d.text((x+(w-NF.getlength(ch))/2,20),ch,font=NF,fill=255);x+=w
    lb='seconds left in your day';d.text(((W-LF.getlength(lb))/2,182),lb,font=LF,fill=225);m=np.array(L)
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,75)),(0,0),5),(W,300));y0=105;r=im[y0:y0+300];k=255-cv2.convertScaleAbs(cv2.max(m,cv2.convertScaleAbs(sh,alpha=.9)),alpha=o)
    im[y0:y0+300]=cv2.add(cv2.multiply(r,cv2.merge([k]*3),scale=1/255),cv2.convertScaleAbs(tint(m,'ff5a40' if low else 'ffe9c4'),alpha=o));return im
rg=np.random.default_rng(5);GR=[rg.integers(0,7,(H,W,1),'u1').repeat(3,2) for _ in range(6)]
vy,vx=np.mgrid[0:H,0:W];VG=cv2.merge([np.clip(255*(1-.36*(((vx-W/2)/(W*.78))**2+((vy-H/2)/(H*.7))**2)**1.5),0,255).astype('u1')]*3)
pw=sync_playwright().start();br=pw.chromium.launch(args=GL);pg=br.new_page(viewport=dict(width=300,height=300))
pg.on('console',lambda m:print('JS',m.text[:300]) if m.type=='error' else 0);pg.on('pageerror',lambda x:print('ERR',str(x)[:600]))
pg.goto(f'http://127.0.0.1:{srv.server_port}/episodes/02-dont-hit-send/index.html');pg.wait_for_function('window.ready',timeout=90000);S=pg.evaluate('S')
def shot(i,t):
    d=pg.evaluate('([i,t])=>draw(i,t)',[i,t]);im=cv2.cvtColor(cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),'u1'),1),cv2.COLOR_BGR2RGB)
    q=cv2.resize(im,(W//8,H//8),interpolation=cv2.INTER_AREA);q=cv2.subtract(q,(150,150,150,0));q=cv2.add(cv2.GaussianBlur(q,(0,0),4),cv2.GaussianBlur(q,(0,0),14))
    return cv2.add(im,cv2.resize(cv2.convertScaleAbs(q,alpha=.32),(W,H),interpolation=cv2.INTER_LINEAR))
def rewind(t):
    u=(t-RW0)/(RW1-RW0);ts=np.interp(u,[0,.28,.62,1],[S[4]-.6,S[3]-.3,S[2]-.9,.9]);i=min(8,max(k for k in range(9) if S[k]<=ts));im=shot(i,float(ts))
    r=np.random.default_rng(int(t*FPS))
    im=np.dstack([np.roll(im[...,0],14,1),im[...,1],np.roll(im[...,2],-14,1)]).copy()
    for _ in range(5):
        y=int(r.integers(0,H-160));h=int(r.integers(20,150));im[y:y+h]=np.roll(im[y:y+h],int(r.integers(-90,90)),1)
    im[::6]=im[::6]//2;return cv2.addWeighted(im,.9,np.full_like(im,18),1,0)
def frame(n):
    t=n/FPS;i=min(8,max(k for k in range(9) if S[k]<=t));rw=RW0<=t<RW1;im=rewind(t) if rw else shot(i,t)
    for j,ed in((i+1,S[i+1]),(i-1,S[i])):
        if 0<=j<9 and abs(t-ed)<XF/2 and not(abs(ed-S[3])<.01 or abs(ed-S[4])<.01):w=.5-abs(t-ed)/XF;im=cv2.addWeighted(im,1-w,shot(j,t),w,0)
    im=cv2.multiply(im,VG,scale=1/255)
    im=counter(im,t)
    if 0<=t-RW1<.3:im=cv2.convertScaleAbs(im,alpha=ss(0,.3,t-RW1))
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
