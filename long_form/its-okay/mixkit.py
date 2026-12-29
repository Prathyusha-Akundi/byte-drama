"""Shared sound tools for the story chapters (same instruments as the hook and Divya)."""
import sys,os,json,numpy as np,soundfile as sf
sys.path.insert(0,os.path.expanduser('~/lemo-opuscar/core/audio'))
from sfx import SR,bp,lp,hp,noise,compress,add,t_
H=os.path.dirname(os.path.abspath(__file__))
class Mix:
    def __init__(s,name):
        s.name=name;s.D=json.load(open(f'{H}/check/{name}.json'));s.N=int(s.D['dur']*SR);s.vo,s.fx,s.mu=(np.zeros((s.N,2)) for _ in range(3));s.r=np.random.default_rng(9)
    def rd(s,n):
        x,q=sf.read(f'{H}/voice/{s.name}/{n}.wav')
        if SR!=q:
            import soxr;x=soxr.resample(x,q,SR)
        return x
    def voices(s,src,pan):
        for n,at,a,b in s.D['V']:x=src[n];add(s.vo,cut(x,a,min(b,len(x)/SR-.005)),at,1,pan.get(n,0))
    def slide(s,at,d,v=.05):t=t_(d);add(s.fx,bp(noise(d),450,3000)*np.sin(np.pi*t/d)**2,at,v,0)
    def pencil(s,at,d,v,rate=9):t=t_(d);add(s.fx,bp(noise(d),1400,5200)*np.abs(np.sin(np.pi*rate*t))**.7*np.minimum(1,np.minimum(t,d-t)/.08),at,v,.1)
    def knock(s,at,v=.35):t=t_(.25);add(s.fx,np.sin(2*np.pi*190*t)*np.exp(-t*32)+.5*np.sin(2*np.pi*430*t)*np.exp(-t*60),at,v,0)
    def clink(s,at,f,v,p=0):t=t_(.35);add(s.fx,sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(16+8*i)) for i,k in enumerate((1,2.76,5.4)))/3,at,v,p)
    def pop(s,at,f=520,v=.12,p=.2):t=t_(.12);add(s.fx,np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*34),at,v,p)
    def tap(s,at,v=.05,p=.3):t=t_(.03);add(s.fx,bp(noise(.03),1200,4200)*np.exp(-t*190),at,v,p)
    def buzz(s,at,v=.05,p=.2):t=t_(.32);add(s.fx,lp(np.sin(2*np.pi*155*t)*(1+.6*np.sin(2*np.pi*31*t)),900)*np.sin(np.pi*t/.32)**.5,at,v,p)
    def note(s,at,m,v=.1,d=2.4,br=.35,p=0):add(s.mu,pluck(m,d,bright=br),at,v,p)
    def pick(s,a,b,v,pat,step=.42,br=.22):
        for k in range(int((b-a)/step)):s.note(a+k*step+s.r.uniform(-.008,.008),pat[k%8],v*(1.3 if k%4==0 else .85)*s.r.uniform(.85,1.1),1.5,br,.15*(-1)**k)
    def inkair(s,a,b,v=.1):d=b-a;t=t_(d);add(s.fx,lp(noise(d),260)*(t/d)**1.3*np.minimum(1,(d-t)/.12),a,v,.2)
    def waves(s,a,b,v=.03,p=.35):d=b-a;t=t_(d);add(s.fx,lp(bp(noise(d),250,2200),1700)*(.35+.65*np.sin(np.pi*(t/3.1+.1))**2)*np.minimum(1,np.minimum(t,d-t)/.3),a,v,p)
    def rewind(s): # everything heard before, played backwards and fast
        R0,R1,A1,A0=s.D['rw'];src=s.fx[int(A0*SR):int(A1*SR)];n=int((R1-R0-.1)*SR);x=np.linspace(0,1,n);pos=(1-x**3*(x*(x*6-15)+10))*(len(src)-1);tt=np.arange(n)/SR
        rw=np.stack([np.interp(pos,np.arange(len(src)),src[:,c]) for c in(0,1)],1);sw=np.resize(bp(noise(n/SR+.01),500,3600),n)*np.sin(np.pi*x)**2
        rw=rw*1.5+(sw*(.6+.4*np.sin(2*np.pi*11*tt))*.055)[:,None];i=int(R0*SR);s.fx[i:i+n]+=rw;s.knock(R1-.08,.16)
    def save(s,checks):
        q=lambda b,a,c:20*np.log10(np.sqrt((b[int(a*SR):int(c*SR)]**2).mean())+1e-9);bed=s.fx+s.mu
        for a,c in checks:print('%.1f-%.1f voice %.0f dB, bed %.0f dB'%(a,c,q(s.vo,a,c),q(bed,a,c)))
        os.makedirs(f'{H}/out/stems',exist_ok=True);sf.write(f'{H}/out/stems/{s.name}-vo.wav',s.vo,SR,subtype='FLOAT');sf.write(f'{H}/out/stems/{s.name}-fx.wav',s.fx,SR,subtype='FLOAT')
        m=s.vo+bed;m=m*min(1,.92/np.abs(m).max());f=int(.25*SR);m[-f:]*=np.linspace(1,0,f)[:,None]
        sf.write(f'{H}/out/{s.name}.wav',m,SR);json.dump([dict(t0=a,t1=b,text=t) for a,b,t in s.D['srt']],open(f'{H}/check/{s.name}-caps.json','w'))
def cut(x,a,b):
    y=x[int(a*SR):int(b*SR)].copy();f=int(.012*SR);y[:f]*=np.linspace(0,1,f);f=int(.05*SR);y[-f:]*=np.linspace(1,0,f);return y
def level(x,rms=.13):
    x=compress(x/np.abs(x).max()*.8);act=x[np.abs(x)>.02];return x*rms/np.sqrt((act**2).mean())
def pluck(m,d=2.6,v=1,bright=.5):
    f=440*2**((m-69)/12);p=int(SR/f);r=np.random.default_rng(m);b=lp(r.standard_normal(p*3),1200+2600*bright)[p:2*p];n=int(d*SR);o=np.empty(n);dec=.996 if m<50 else .992
    for i in range(0,n,p):
        k=min(p,n-i);o[i:i+k]=b[:k];b=dec*(.5*b+.5*np.roll(b,1))
    o*=np.minimum(1,np.arange(n)/60)*np.linspace(1,0,n)**.5;return v*o/np.abs(o).max()
