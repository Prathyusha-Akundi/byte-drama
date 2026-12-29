"""Sound for 'Why they say it' + Divya: voices, small room sounds, a fast clock, a real tape-style rewind of our own guitar, a vine that blooms in notes."""
import sys,os,json,numpy as np,soundfile as sf
LIB=os.path.expanduser('~/lemo-opuscar');sys.path.insert(0,LIB+'/core/audio')
from sfx import SR,bp,lp,hp,noise,compress,add,t_
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+'/check/divya.json'));N=int(D['dur']*SR)
W=lambda o:float(np.interp(o,D['warp']['O'],D['warp']['N']))   # story time -> film time
_add=add
def add(b,x,at,g=1,p=0):_add(b,x,W(at),g,p)
vo,fx,mu=(np.zeros((N,2)) for _ in range(3))
def rd(n):
    x,s=sf.read(f'{H}/voice/divya/{n}.wav')
    if SR!=s:
        import soxr;x=soxr.resample(x,s,SR)
    return x
def cut(x,a,b):
    y=x[int(a*SR):int(b*SR)].copy();f=int(.012*SR);y[:f]*=np.linspace(0,1,f);f=int(.05*SR);y[-f:]*=np.linspace(1,0,f);return y
def level(x,rms=.13):
    x=compress(x/np.abs(x).max()*.8);act=x[np.abs(x)>.02];return x*rms/np.sqrt((act**2).mean())
def pluck(m,d=2.6,v=1,bright=.5):
    f=440*2**((m-69)/12);p=int(SR/f);r=np.random.default_rng(m);b=lp(r.standard_normal(p*3),1200+2600*bright)[p:2*p];n=int(d*SR);o=np.empty(n);dec=.996 if m<50 else .992
    for i in range(0,n,p):
        k=min(p,n-i);o[i:i+k]=b[:k];b=dec*(.5*b+.5*np.roll(b,1))
    o*=np.minimum(1,np.arange(n)/60)*np.linspace(1,0,n)**.5;return v*o/np.abs(o).max()
SRC=dict(narrator=level(rd('narrator'),.14),divya=level(rd('divya')),okay=level(rd('okay')),boss=level(bp(rd('boss'),260,3900,1),.12))
PAN=dict(narrator=0,divya=.1,okay=.1,boss=.4)
for n,at,a,b in D['V']:x=SRC[n];add(vo,cut(x,a,min(b,len(x)/SR-.005)),at,1,PAN[n])
r=np.random.default_rng(4);nz=noise
def clink(v,f):t=t_(.35);return v*sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(16+8*i)) for i,k in enumerate((1,2.76,5.4)))/3
def slide(at,d,v=.05):t=t_(d);add(fx,bp(nz(d),450,3000)*np.sin(np.pi*t/d)**2,at,v,0)
def pencil(at,d,v,rate=9):t=t_(d);add(fx,bp(nz(d),1400,5200)*np.abs(np.sin(np.pi*rate*t))**.7*np.minimum(1,np.minimum(t,d-t)/.08),at,v,.1)
def knock(at,v=.35):t=t_(.25);add(fx,(np.sin(2*np.pi*190*t)*np.exp(-t*32)+.5*np.sin(2*np.pi*430*t)*np.exp(-t*60)),at,v,0)
def tick(at,v,f=2100):t=t_(.05);add(fx,np.sin(2*np.pi*f*t)*np.exp(-t*170)+.4*bp(nz(.05),2500,6000)*np.exp(-t*220),at,v,-.35)
g=np.random.default_rng(9);PAT=[40,59,55,64,52,59,55,62];C=[48,60,55,64,52,60,55,67]
def pick(a,b,v,pat=PAT,step=.42,br=.22):
    a,b=W(a),W(b)
    for k in range(int((b-a)/step)):_add(mu,pluck(pat[k%8],1.5,bright=br),a+k*step+g.uniform(-.008,.008),v*(1.3 if k%4==0 else .85)*g.uniform(.85,1.1),.15*(-1)**k)
# 1 it works / it feels rude / the stomach
pick(.2,7.6,.055,C);add(mu,pluck(47,1.8,bright=.1),7.72,.15);add(mu,pluck(48,1.8,bright=.1),7.74,.11)   # the tune stumbles
for i in range(13):add(fx,clink(.5,2900+90*(i%5)),4+i*.24,.02,r.uniform(-.5,.5))
for a,d in((2.95,1),(11.25,1.3),(14.75,1.2),(50.9,1.5),(52.6,1)):slide(a,d)
for k,m in enumerate((52,55,51)):add(mu,pluck(m,1.6,bright=.1),8.9+k*.95,.06)
knock(12.55);pencil(12.7,1.4,.045,7)
for a in(14.6,15.8):t=t_(.42);add(fx,lp(np.sin(2*np.pi*155*t)*(1+.6*np.sin(2*np.pi*31*t))+.3*np.sin(2*np.pi*310*t),900)*np.sin(np.pi*t/.42)**.5,a,.055,.3)
add(fx,clink(1,1750),16,.07,-.1);add(fx,clink(1,2100),16.09,.03,-.1)
# 2 dinner, the clock runs away, the ink arrives
for k in range(5):tick(17.3+k*.95,.045)
add(mu,pluck(52,2.4),20.9,.13)
T=22.6
while T<30.2:q=(T-22.6)/7.6;tick(T,.05+.03*q,2100 if int(T*7)%2 else 1750);T+=max(.085,.62*(1-q)**1.6)
d=W(30.3)-W(21.9);t=t_(d);add(fx,lp(nz(d),260)*(t/d)**1.3*np.minimum(1,(d-t)/.12),21.9,.10,.2)                       # low, inky air
for k,m in enumerate((40,46,40,45,39)):_add(mu,pluck(m,2.2,bright=.12),W(22.5)+k*1.05,.13)
add(fx,clink(.7,900),31.0,.03,.2)                                                                         # phone down, then nothing
# 3 rewind: our own guitar, ticks and pencil, played backwards and fast
O1=D['rw'][1];R0,R1,A0,A1=map(W,D['rw']);src=fx[int(A1*SR):int(A0*SR)];n=int((R1-R0-.12)*SR);x=np.linspace(0,1,n);e=x**3*(x*(x*6-15)+10);pos=(1-e)*(len(src)-1)
rw=np.stack([np.interp(pos,np.arange(len(src)),src[:,c]) for c in(0,1)],1);tt=np.arange(n)/SR;sw=bp(nz(n/SR),500,3600)[:n]*np.sin(np.pi*x)**2
rw=rw*1.5+(sw*(.6+.4*np.sin(2*np.pi*11*tt))*.055)[:,None];i=int(R0*SR);fx[i:i+n]+=rw[:N-i];knock(O1-.1,.16)
# 4 she says it: stem, then vine
for k,(a,m) in enumerate(((39.35,52),(40.0,55),(40.7,59),(41.4,64))):add(mu,pluck(m,2.6,bright=.35),a,.085,.2)
pencil(39.35,2.3,.018,5)
t=t_(.04);add(fx,bp(nz(.04),900,5000)*np.exp(-t*120),45.55,.12,.3)                                        # call ends
VN=[60,64,67,69,72,67,72,76,74,72,76,79]
for a,m in zip(D['flt'],VN):add(mu,pluck(m,2.4,bright=.4),a,.062,.3-.5*(a-45.9)/2.4)
for a,m in((45.6,48),(47.3,52),(48.9,53),(50.4,48)):add(mu,pluck(m,2.8,bright=.2),a,.10)
pick(48.9,51.6,.04,C);add(fx,clink(1,2350),49.0,.03);add(fx,clink(1,2250),51.0,.025)
pick(52.0,56.6,.042,PAT,.5,.15);add(mu,pluck(47,1.7,bright=.15),57.1,.13)                                 # unfinished
os.makedirs(H+'/out/stems',exist_ok=True)
for k,b in(('vo',vo),('fx',fx)):sf.write(f'{H}/out/stems/divya-{k}.wav',b,SR,subtype='FLOAT')
mix=(vo+fx+mu)*.82;f=int(.25*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]
q=lambda b,a,c:20*np.log10(np.sqrt((b[int(W(a)*SR):int(W(c)*SR)]**2).mean())+1e-9)
bed=fx+mu
for a,c in((.7,6.9),(26.9,28.5),(39.2,42.7),(47,50),(52.3,56.7)):print('%.1f-%.1f voice %.0f dB, bed %.0f dB'%(a,c,q(vo,a,c),q(bed,a,c)))
print('peak %.2f | silence %.0f dB'%(np.abs(mix).max(),q(mix,32.3,33)))
sf.write(H+'/out/divya.wav',np.clip(mix,-1,1),SR);json.dump([dict(t0=W(a),t1=W(b),text=t) for a,b,t in D['srt']],open(H+'/check/divya-caps.json','w'))
