"""Join the film and score it: python score.py [tmpdir] -> out/its-okay.mp4 and .srt.
Picture is copied from the eight parts; voices and effects come from out/stems; music is the ElevenLabs score in music/, ducked under every line."""
import glob,json,os,re,subprocess as sp,sys,numpy as np,soundfile as sf
from scipy.signal import stft,butter,sosfiltfilt
os.chdir(os.path.dirname(os.path.abspath(__file__)));SR=48000;TMP=sys.argv[1] if len(sys.argv)>1 else '/tmp'
P=sorted(glob.glob('out/0[1-8]-*.mp4'));assert len(P)==8
sec=lambda s:(lambda h,m,x:int(h)*3600+int(m)*60+float(x.replace(',','.')))(*s.split(':'))
at=0;ST={};cues=[]
for f in P:
    n=int(sp.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f]).split()[0].strip(b','));ST[f[7:-4]]=(at,n/24)
    for b in open(f[:-3]+'srt').read().strip().split('\n\n'):
        L=b.split('\n');a,e=L[1].split(' --> ');cues.append((at+sec(a),at+min(sec(e),n/24),'\n'.join(L[2:])))
    at+=n/24
N=round(at*SR);vo,fx,mu=(np.zeros((N,2)) for _ in range(3))
def fade(x,a,b):
    x=x.copy();i,j=int(a*SR),int(b*SR)
    if i:x[:i]*=np.sin(np.linspace(0,np.pi/2,i))[:,None]
    if j:x[-j:]*=np.cos(np.linspace(0,np.pi/2,j))[:,None]
    return x
for n,(t,d) in ST.items():
    for k,b in(('vo',vo),('fx',fx)):
        x,s=sf.read(f'out/stems/{n}-{k}.wav');assert s==SR;x=fade(x[:int(d*SR)],.01,.04);i=round(t*SR);b[i:i+len(x)]+=x[:N-i]
env=lambda x,w:np.sqrt(np.maximum(1e-12,np.convolve((x**2).mean(1)[::480],np.ones(w)/w,'same')))     # 10 ms steps
up=lambda e,n:np.interp(np.arange(n),np.arange(len(e))*480,e)[:,None]
def load(n,lev):                       # even out the loud and quiet passages, then clear a little room for speech
    x,_=sf.read(f'music/{n}.wav')
    if lev:e=20*np.log10(env(x,40)+1e-5);g=np.clip((-22-e)*lev,-12,10);g=np.where(e<-50,0,g);g=np.convolve(g,np.ones(30)/30,'same');x=x*up(10**(g/20),len(x))
    x=x-.35*sosfiltfilt(butter(2,[1200,4200],'band',fs=SR,output='sos'),x,axis=0);a=env(x,40);return x*10**(-22/20)/np.sqrt((a[a>.01]**2).mean())
M=dict(theme=load('theme',.3),tense=load('tense',.65),night=load('night',.6),finale=load('finale',0))
BAR=dict(theme=(.23,240/92.5),night=(.02,240/72));pos=dict(theme=0,night=3);HIT=[20.4,25.9,36.4,41.5,46.9,52];hit=0
def play(n,a,b,db=0,fi=.6,fo=.8,src=None):
    global hit
    d=b-a+fo
    if src is None:
        if n=='tense':src=HIT[hit%6]-.35;hit+=1
        else:
            p0,bar=BAR[n];end=dict(theme=112,night=82)[n]
            if p0+pos[n]*bar+d>end:pos[n]=0 if n=='theme' else 2
            src=p0+pos[n]*bar;pos[n]+=int(np.ceil(d/bar))
    x=M[n][int(src*SR):int((src+d)*SR)];x=fade(x,fi,min(fo,len(x)/SR/2))*10**(db/20);i=round(a*SR);x=x[:N-i];mu[i:i+len(x)]+=x
    print('  %d:%05.2f-%d:%05.2f %-6s from %.1f'%(a//60,a%60,b//60,b%60,n,src))
def back(a,b):                         # the music itself runs backwards at a rewind
    i,j=round((a-3.2)*SR),round(a*SR);y=mu[i:j][::-1];n=round((b-a)*SR);q=np.linspace(0,len(y)-1,n);k=round(a*SR);mu[k:k+n]=fade(np.stack([np.interp(q,np.arange(len(y)),y[:,c]) for c in(0,1)],1)*1.1,.03,.12)
T=lambda n:ST[n][0];h,d,s,a,nk,k,t,e=(T(n) for n in('hook','divya','sameer','anu','nikita','kavita','tanvi','ending'))
play("theme",.0,15.1,0,.5,.35);play('night',15.05,30,1,.35,1)
play('theme',30,d+17.6,0,.6,.5)
def story(o,ink,r0,r1,fl,nxt):
    play('tense',o+ink,o+r0-.05,1,.12,.05);back(o+r0,o+r1);play('night',o+r1-.15,o+fl,.5,.3,.9)
    if nxt:play('theme',o+fl-.1,nxt,1,.35,.6)
story(d,18.6,26.45,28.88,36.25,s+18.2)
story(s,18.3,24,25.5,43.6,a+8.5)
story(a,8.6,12.6,14,27.2,nk+9.3)
story(nk,9.4,14,15.4,26.9,k)
play('night',k-.2,k+11.5,0,.8,.4);story(k,11.6,16.3,17.5,28.5,t)
play('night',t-.2,t+7.5,0,.8,.4);story(t,7.6,14.75,16.05,35.3,None)
# finale: its lift lands as the vine starts; a matching jump brings the last chord home with the last frame
F=M['finale'];bloom=21.45;p0=bloom-13.1;f,tt,Z=stft(F.mean(1),SR,nperseg=8192,noverlap=8192-960);A=np.log1p(200*np.abs(Z[(f>60)&(f<4000)]));fr=lambda x:int(x*50);end=44.2;best=(-9,)
for p in np.arange(27.4,31,.02):
    J=end-(p0+24.95);w=fr(1.1);i=fr(p)
    for dj in np.arange(-.45,.46,.02):
        j=fr(p+J+dj)
        if j+w<A.shape[1]:best=max(best,(float(np.corrcoef(A[:,i-w//2:i+w].ravel(),A[:,j-w//2:j+w].ravel())[0,1]),p,J+dj))
c,p,J=best;print('  finale jump at %.2f by %.2f, match %.2f'%(p,J,c))
play('finale',e+.1,e+p-p0-.06,3,1,.12,p0+.1);play('finale',e+p-p0-.06,e+24.95,3,.12,.05,p+J-.06)
# duck: voice always leads, the music breathes back up between lines and is free under the vine
g=(np.abs(vo).max(1)[::480]>.006).astype(float);w=np.ones(25);g=(np.convolve(g,w,'same')>0).astype(float);o=np.empty_like(g);y=0
for i,q in enumerate(g):y+=(q-y)*(1/14 if q>y else 1/55);o[i]=y
base=np.full(len(g),-28+22.);x=np.arange(len(g))*.01;base+=np.interp(x,[e+11.8,e+13.2,e+25],[0,5,5]);base-=np.interp(x,[e+4.8,e+5.6,e+11.8,e+12.8],[0,1.5,1.5,0])
mu*=up(10**((base-6.5*o)/20),N)
r=np.random.default_rng(2).standard_normal((N,2));r=sosfiltfilt(butter(2,400,fs=SR,output='sos'),r,axis=0);r*=10**(-58/20)/r.std()
mix=vo+fx*.9+mu+r;fo=int(.12*SR);mix[-fo:]*=np.linspace(1,0,fo)[:,None]
db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
for n,(t0,dd) in ST.items():
    i,j=int(t0*SR),int((t0+dd)*SR);v=up(o,N)[i:j,0]>.8;print('  %-7s voice %.0f, music under voice %.0f, music between %.0f'%(n,db(vo[i:j][v]),db(mu[i:j][v]),db(mu[i:j][up(o,N)[i:j,0]<.35])))
h2=SR//2;lv=[(round(db(mix[i:i+h2])),i/SR) for i in range(0,N-h2,h2)];print('  quietest half-seconds',sorted(lv)[:6])
sf.write(f'{TMP}/full.wav',mix,SR,subtype='FLOAT');open(f'{TMP}/full.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in P))
j=json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}',sp.run(['ffmpeg','-hide_banner','-i',f'{TMP}/full.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr).group())
gain=-14-float(j['input_i'])
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{TMP}/full.txt','-i',f'{TMP}/full.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.82:level=0:latency=1,aresample=48000','-c:a','aac','-b:a','320k','-movflags','+faststart','out/its-okay.mp4'],check=True)
ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000)
open('out/its-okay.srt','w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{c}\n' for i,(a,b,c) in enumerate(cues)))
print('total %d:%05.2f, %d cues, gain %.1f dB'%(at//60,at%60,len(cues),gain))
