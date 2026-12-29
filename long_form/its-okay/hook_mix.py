"""Hook sound: six voices, small room sounds, one plucked note per 'it's okay', silence, crickets, one low guitar note."""
import sys,os,json,re,numpy as np,soundfile as sf
LIB=os.path.expanduser('~/lemo-opuscar');sys.path.insert(0,LIB+'/core/audio')
import sfx
from sfx import SR,bp,lp,hp,noise,compress,add,t_
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+'/check/hook.json'));N=int(D['dur']*SR)
vo,fx,mu=(np.zeros((N,2)) for _ in range(3))
def rd(n):
    x,s=sf.read(f'{H}/voice/hook/{n}.wav');assert s==48000
    if SR!=s:
        import soxr;x=soxr.resample(x,s,SR)
    return x
def cut(x,a,b):
    y=x[int(a*SR):int(b*SR)].copy();f=int(.012*SR);y[:f]*=np.linspace(0,1,f);f=int(.05*SR);y[-f:]*=np.linspace(1,0,f);return y
def level(x,rms=.13):
    x=compress(x/np.abs(x).max()*.8);act=x[np.abs(x)>.02];return x*rms/np.sqrt((act**2).mean())
def pluck(m,d=2.6,v=1,bright=.5):                       # Karplus-Strong nylon string
    f=440*2**((m-69)/12);p=int(SR/f);r=np.random.default_rng(m);b=lp(r.standard_normal(p*3),1200+2600*bright)[p:2*p];n=int(d*SR);o=np.empty(n);dec=.996 if m<50 else .992
    for i in range(0,n,p):
        k=min(p,n-i);o[i:i+k]=b[:k];b=dec*(.5*b+.5*np.roll(b,1))
    o*=np.minimum(1,np.arange(n)/60)*np.linspace(1,0,n)**.5;return v*o/np.abs(o).max()
PAN=dict(divya=-.2,sameer=.2,meera=-.2,nikita=.2,kavita=.2,tanvi=-.2)
for n,c in D['cues'].items(): add(vo,level(cut(rd(n),c['a'],c['b'])),c['at'],1,PAN[n])
nar=level(rd('narrator'),.14)
for c in D['narr']: add(vo,cut(nar,c['a'],c['b']),c['at'],1,0)
nz=lambda d:noise(d)
r=np.random.default_rng(4)
def clink(v,f):t=t_(.35);return v*sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(16+8*i)) for i,k in enumerate((1,2.76,5.4)))/3
for t,f in((.35,2300),(2.35,2600),(9.0,2450),(9.9,2150),(10.2,2700)):add(fx,clink(1,f),t,.05,r.uniform(-.4,.4))
for a in(2.75,5.25,8.3,10.35,12.85):                     # the page sliding under two fingers
    d=.7;t=t_(d);add(fx,bp(nz(d),500,3200)*np.sin(np.pi*t/d)**2,a,.05,0)
d=.8;t=t_(d);add(fx,bp(nz(d),350,2600)*np.sin(np.pi*t/d)**2,14.9,.06,0)
# one note per lie, climbing; the same notes come back down as the smiles drop
NOTE=dict(divya=52,sameer=55,meera=59,nikita=62,kavita=64,tanvi=67)
for i,(n,c) in enumerate(D['cues'].items()):
    add(mu,pluck(NOTE[n],2.4),max(.02,c['at']-.12),.13,-.2+.08*i)
# a soft fingerpicked guitar under the six windows; it stops dead when the building appears
g=np.random.default_rng(9);PAT=[40,59,55,64,52,59,55,62]
for k in range(int(14.6/.42)):
    add(mu,pluck(PAT[k%8]+(0 if (k//8)%2==0 else {40:5,52:5,59:1,55:2,64:0,62:2}[PAT[k%8]]),1.5,bright=.22),.1+k*.42+g.uniform(-.008,.008),(.07 if k%4==0 else .045)*g.uniform(.85,1.1),.15*(-1)**k)
down=[67,64,62,59,55,52]
for i,(n,c) in enumerate(sorted(D['cues'].items(),key=lambda q:q[1]['drop'])):
    add(mu,pluck(down[i],2.2,bright=.15),c['drop'],.12,-.2+.08*i);add(fx,bp(nz(.13),900,4200)*np.hanning(int(round(.13*SR))),c['drop']-.05,.07,PAN[n])
add(mu,pluck(40,2.1,bright=.35),35.6,.3,0);add(mu,pluck(52,2.1,bright=.2),35.61,.08,0)
def cricket(d,f,ph):t=t_(d);return np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*33*t)>0)*(((t+ph)%1.05)<.34)
n=16.35;w=np.minimum(1,t_(D['dur']-n)/1.2)
c=lp(cricket(D['dur']-n,4250,0),5200)*w;add(fx,c,n,.010,-.5);c=lp(cricket(D['dur']-n,4530,.55),5600)*w;add(fx,c,n,.007,.55)
os.makedirs(H+'/out/stems',exist_ok=True)
for k,b in(('vo',vo),('fx',fx)):sf.write(f'{H}/out/stems/hook-{k}.wav',b,SR,subtype='FLOAT')
mix=vo+fx+mu;f=int(.25*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
q=lambda a,b:20*np.log10(np.sqrt((mix[int(a*SR):int(b*SR)]**2).mean())+1e-9)
print('peak %.2f | silence before the narrator %.0f dB | narrator %.0f dB'%(np.abs(mix).max(),q(15.75,16.15),q(18,21)))
os.makedirs(H+'/out',exist_ok=True);sf.write(H+'/out/hook.wav',np.clip(mix,-1,1),SR)
cues=[dict(t0=a,t1=b,text=t) for a,b,t in D['caps']];json.dump(cues,open(H+'/check/caps.json','w'))
