import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,lfilter,fftconvolve,resample_poly
J=json.load(open('t.json'));T=J['L'];D=J['dur'];R=48000;N=int(D*R);rg=np.random.default_rng(1);tt=np.arange(N)/R
at=lambda x:next(l['a'] for l in T if l['x'].startswith(x))
def f(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),x)
def env(P):return np.interp(tt,[p[0] for p in P],[p[1] for p in P])
def add(m,s,t,g=1.):
    i=int(t*R);
    if i<N:m[i:i+len(s)]+=s[:N-i]*g
def pluck(fr,d=6):
    n=int(d*R);p=R/fr;k=int(p-.5);fx=p-.5-k;x=np.zeros(n);x[:k]=f(rg.uniform(-1,1,k+2000),60,3500)[2000:];a=np.zeros(k+3);a[0]=1
    g=.9985;a[k]-=g*.5*(1-fx);a[k+1]-=g*.5;a[k+2]-=g*.5*fx
    y=lfilter([1],a,x);return y/np.abs(y).max()*np.minimum(1,np.arange(n)/R/.004)*np.linspace(1,0,n)**.7
SA=138.59;mus=np.zeros(N);t=0;ps=[pluck(SA*r) for r in(.75,1,1.0016,.5)]
while t<D-1:
    for i,p in enumerate(ps):add(mus,p,t+i*.82,.16)
    t+=3.5
def flute(fr,d):
    n=int(d*R);x=np.arange(n)/R;vib=1+.005*np.sin(2*np.pi*4.8*x)*np.clip(x/.8-.4,0,1)
    ph=2*np.pi*np.cumsum(fr*vib*(1-.03*np.exp(-x/.07)))/R
    e=np.minimum(1,x/.18)*np.minimum(1,(d-x)/.45);return e*(np.sin(ph)+.22*np.sin(2*ph)+.07*np.sin(3*ph)+.05*f(rg.normal(size=n),fr*.9,fr*2.5))
S=2*SA # raga Bhupali tones 1 9/8 5/4 3/2 5/3
for t0,seq in[(at('In the Gita')-.4,[(1.5,1.6),(5/3,.7),(1.5,1.3),(1.25,1.5),(9/8,1.0),(1,2.2)]),(at('And don')+1.4,[(1,.9),(9/8,.9),(1.25,1.8)]),(at('Slowly')-.4,[(1.25,1.2),(1.5,1.2),(5/3,1.0),(1.5,1.4),(5/3,1.0),(2,3.6)]),(at('And you?')+1.4,[(1.5,.9),(1.25,.9),(1,2.4)])]:
    for r,d in seq:add(mus,flute(S*r,d+.35),t0,.055);t0+=d
ir=rg.normal(size=int(2.4*R))*np.exp(-np.arange(int(2.4*R))/R*2.6);ir=f(ir,200,5000);ir/=np.sqrt((ir**2).sum())
fx=np.zeros(N)
rain=f(rg.normal(size=N),900,7000);fx+=rain/rain.std()*.035*env([(0,0),(at('In the Gita')-.6,0),(at('In the Gita')+.2,1),(at('One who')+3.4,.8),(at('One who')+4.5,0),(D,0)])
def thump(fr,d,n=.2):
    x=np.arange(int(d*R))/R;return np.sin(2*np.pi*(fr*x+fr*.05*(1-np.exp(-x*30))*1))*np.exp(-x*7/d)+n*f(rg.normal(size=len(x)),150,1500)*np.exp(-x*35)
a=at('Tolerating')
for i in range(4):add(fx,thump(62-3*i,.8,.7),a+.05+i*.62,.3)
add(fx,thump(70,.9,1.6),at('Ignoring is')+1.72,.6);add(fx,f(rg.normal(size=int(1.2*R)),250,900)*np.hanning(int(1.2*R)),at('Ignoring is')+.5,.05)
def tone(fr,d):
    x=np.arange(int(d*R))/R;return np.sin(2*np.pi*fr*x)*np.exp(-x*5)*np.minimum(1,x/.004)+.4*np.sin(2*np.pi*fr*2.76*x)*np.exp(-x*9)
add(fx,tone(1650,.7),at('Not a reply')+.55,.03)
q=at('And the moment');x=np.arange(int(3.2*R))/R;add(fx,(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*58.3*x))*np.interp(x,[0,1.6,2.9,3.2],[0,1,1,0]),q,.13)
for i,k in enumerate(['How?','Fewer','Shorter','And your']):add(fx,thump(58,1.1,.12),at(k)+[1.6,0,.3,2.9][i],.28)
for i,r in enumerate((1,1.25,1.5)):add(fx,tone(SA*4*r,1.4),at('And your')+.6+i*.62,.05)
add(fx,tone(SA*4,2),at("So don't let")+1.0,.05)
m,sr=sf.read('mur.wav');m=resample_poly(m,2,1);m=sosfilt(butter(4,[130,520],'band',fs=R,output='sos'),m);m*=np.interp(np.arange(len(m))/R,[0,.15,1.6,2.6],[0,1,.9,.0]);add(fx,m/np.abs(m).max(),.1,.42)
n0=at('But you do')
for i in range(10):   # heartbeat under the close-up
    tb=2.0+i*.72
    if tb<n0+2.2:
        add(fx,thump(48,.35,.03),tb,.3);add(fx,thump(44,.35,.02),tb+.2,.2)
v,sr=sf.read('vo.wav');v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=sosfilt(butter(2,75,'high',fs=R,output='sos'),v);v/=np.abs(v).max()
rmsv=np.sqrt(np.maximum(0,sosfilt(butter(1,3,fs=R,output='sos'),v**2)));duck=1-.5*np.clip(rmsv/.08,0,1)
L=[]
for s in(0,1):
    i=np.roll(ir,s*331)*(1 if s==0 else 1);w=fftconvolve(mus+.5*fx+.16*v,i)[:N]
    b=(mus*.8+w*.35+fx)*duck;L.append(b*.62+v*.85)
o=np.stack(L,1);o*=np.minimum(1,(D-tt)/1.4).clip(0)[:,None]
print('peak',np.abs(o).max(),'v/bed rms',v[R:4*R].std()*.85,(L[0]-v*.85)[R:4*R].std());o/=max(1,np.abs(o).max()/.95);sf.write('mix.wav',o,R)
