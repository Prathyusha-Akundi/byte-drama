import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,lfilter,fftconvolve,resample_poly
J=json.load(open('t.json'));T=J['L'];S=J['S'];D=J['dur'];R=48000;N=int(D*R);rg=np.random.default_rng(2);tt=np.arange(N)/R
A=lambda i:T[i]['a'];B=lambda i:T[i]['b']
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=R,output='sos'),x)
env=lambda P:np.interp(tt,[p[0] for p in P],[p[1] for p in P]);n_=lambda d:rg.normal(size=int(d*R));X=lambda d:np.arange(int(d*R))/R
def add(m,s,t,g=1.):
    i=int(t*R)
    if 0<=i<N:m[i:i+len(s)]+=s[:N-i]*g
def pluck(fr,d=5):
    n=int(d*R);p=R/fr;k=int(p-.5);fx=p-.5-k;x=np.zeros(n);x[:k]=bp(rg.uniform(-1,1,k+2000),60,3500)[2000:];a=np.zeros(k+3);a[0]=1;g=.9985;a[k]-=g*.5*(1-fx);a[k+1]-=g*.5;a[k+2]-=g*.5*fx
    y=lfilter([1],a,x);return y/np.abs(y).max()*np.minimum(1,X(d)/.004)*np.linspace(1,0,n)**.7
def flute(fr,d):
    x=X(d);vib=1+.005*np.sin(2*np.pi*4.8*x)*np.clip(x/.8-.4,0,1);ph=2*np.pi*np.cumsum(fr*vib*(1-.03*np.exp(-x/.07)))/R;e=np.minimum(1,x/.18)*np.minimum(1,(d-x)/.45);return e*(np.sin(ph)+.22*np.sin(2*ph)+.07*np.sin(3*ph)+.05*bp(n_(d)[:len(x)],fr*.9,fr*2.5))
def tone(fr,d,k=5):x=X(d);return (np.sin(2*np.pi*fr*x)*np.exp(-x*k)+.35*np.sin(2*np.pi*fr*2.76*x)*np.exp(-x*k*2))*np.minimum(1,x/.003)
def thump(fr,d,n=.2):x=X(d);return np.sin(2*np.pi*(fr*x+fr*.05*(1-np.exp(-x*30))))*np.exp(-x*7/d)+n*bp(n_(d)[:len(x)],150,1500)*np.exp(-x*35)
def whoosh(d,lo,hi):x=X(d);return bp(n_(d)[:len(x)],lo,hi)*np.sin(np.pi*x/d)**2
def ping(up):return np.concatenate([tone(880*(1.335 if up else 1),.09,9),tone(1175 if not up else 880,.35,8)])
def buzz():x=X(.42);return (np.sign(np.sin(2*np.pi*88*x))*.5+np.sin(2*np.pi*176*x)*.3)*np.minimum(1,x/.02)*np.minimum(1,(.42-x)/.03)
def tick():x=X(.05);return bp(n_(.05)[:len(x)],1500,5000)*np.exp(-x*140)
SA=138.59;m=np.zeros(N);fx=np.zeros(N)
def drone(a,b,g=.15):
    t=a
    while t<b:
        for i,q in enumerate(P4):add(m,q,t+i*.82,g)
        t+=3.5
P4=[pluck(SA*r) for r in(.75,1,1.0016,.5)]
# 1: message
for t in(.12,.62):add(fx,buzz(),t,.12)
add(fx,ping(0),.16,.16);x=X(4);add(m,(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*58.3*x))*np.interp(x,[0,2.6,3.9,4],[0,1,1,0]),A(1)-.1,.12)
# 2: send -> bright ten seconds
se=B(3)+.22
for t in np.arange(S[1]+.1,se-.15,.095):add(fx,tick(),t+rg.uniform(-.02,.02),rg.uniform(.12,.22))
add(fx,whoosh(.55,500,5000),se-.05,.22);add(fx,ping(1),se+.1,.13)
for i,r in enumerate([1,1.25,1.5,2,2.5,3]):add(m,tone(SA*4*r,1.6,3),se+.25+i*.09,.06)
for t in np.arange(se+.8,S[2]-.9,.42):
    for r in(1,1.25,1.5):add(m,pluck(SA*2*r,1.2),t,.05)
    add(fx,thump(62,.3,.3),t,.2)
# 3: the loop, accelerating
g=.36;cy=[A(5)+.25,A(6)+.25,A(7)+.25];t=B(7)+.1
while t<S[3]-.12:cy.append(t);t+=g;g=max(.034,g*.76)
for i,t in enumerate(cy):add(fx,ping(i%2)*(1 if i<3 else .7),t,.15);add(fx,thump(70+min(i,30)*1.5,.25,.5),t,.2)
rs=X(S[3]-A(7));add(m,np.sin(2*np.pi*np.cumsum(60+130*(rs/rs[-1])**2)/R)*(rs/rs[-1])**2+.5*bp(n_(len(rs)/R+.01)[:len(rs)],400,3000)*(rs/rs[-1])**3,A(7),.22)
drone(A(5),A(7)+1,.1)
# 4: night: clock only
for i,t in enumerate(np.arange(S[3]+.75,S[4]-.15,.75)):x=X(.06);add(fx,(bp(n_(.06)[:len(x)],1800 if i%2 else 1300,4200)+.3*np.sin(2*np.pi*(1900 if i%2 else 1500)*x))*np.exp(-x*110),t,.3)
cr=X(S[4]-S[3]);add(fx,np.sin(2*np.pi*4300*cr)*(np.sin(2*np.pi*22*cr)>0)*np.clip(np.sin(2*np.pi*.55*cr),0,1)*np.minimum(1,cr/3),S[3]+.4,.006)
# 5: rewind -> silence -> sea
RW0,RW1=S[4],S[4]+1.75
x=X(1.7);f=np.interp(x,[0,1.2,1.7],[500,2600,3400])*(1+.12*np.sin(2*np.pi*17*x));add(fx,(np.sin(2*np.pi*np.cumsum(f)/R)*.35+bp(n_(1.7)[:len(x)],900,6000)*.5)*np.minimum(1,x/.05),RW0,.13);add(fx,thump(50,.6,.6),RW1-.03,.4)
sea=bp(n_(D)[:N],120,1400);sea/=sea.std();fx+=sea*.055*env([(0,0),(RW1+.45,0),(A(11)+.4,.35),(A(12)+2.4,.9),(A(13)-.35,.9),(A(13)+1.3,.35),(S[5]-.1,0),(D,0)])
x=X(A(13)-A(11));add(m,(np.sin(2*np.pi*46*x)+.5*np.sin(2*np.pi*69*x))*(x/x[-1])**1.5,A(11),.12)
def tune(t0,seq,g=.055):
    for r,d in seq:add(m,flute(2*SA*r,d+.35),t0,g);t0+=d
drone(A(13)-.3,S[5]-1,.14);tune(A(13)+.1,[(1.5,.7),(5/3,.5),(2,1.5)])
# 6: same again, then stop
q=S[5]
for t in(.05,.45):add(fx,buzz(),q+t,.12)
add(fx,ping(0),q+.08,.16);x=X(B(16)+.12-A(15));add(m,(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*58.3*x))*np.minimum(1,x/1.2),A(15),.13)
st=B(16)+.12
for t in np.arange(A(16)-.1,st,.095):add(fx,tick(),t+rg.uniform(-.02,.02),rg.uniform(.12,.22))
for t in(B(17)+.45,B(17)+1.12-.02):add(fx,thump(46,.4,.02),t,.3)
# 7
add(fx,tone(SA*4,.5,9),A(19)+.1,.1);add(fx,whoosh(.35,800,4000),A(19)+.12,.08);add(fx,tone(SA*3,.5,9),A(20)+.1,.1);add(fx,thump(58,.8,1.2),A(21)+.12,.5);add(fx,whoosh(.5,200,1500),B(21)+.35,.1);add(fx,thump(90,.25,1),B(21)+.88,.2)
# 8,9: evening
ev=env([(0,0),(S[7]+.15,0),(S[7]+1.4,1),(D-1.5,1),(D,0)]);wd=bp(n_(D)[:N],200,900);fx+=wd/wd.std()*.01*ev
for i in range(16):
    t=S[7]+1.0+i*.93+rg.uniform(-.2,.2)
    if t>D-2 or False:continue
    f0=rg.uniform(2300,3400)
    for j in range(rg.integers(2,5)):x=X(.07);add(fx,np.sin(2*np.pi*np.cumsum(f0*(1+.25*np.sin(np.pi*x/.07)))/R)*np.sin(np.pi*x/.07),t+j*.11,.018)
for i in range(int((D-2-S[7])/.571)):
    t=S[7]+.3+i*.571
    if t<D-2.2:add(fx,bp(n_(.09)[:len(X(.09))],300,1600)*np.exp(-X(.09)*45),t,.06)
drone(S[7]+.5,A(24)+1,.13);tune(S[7]+.3,[(1,.9),(9/8,.8),(1.25,1.4)]);tune(A(23)+.9,[(1.5,.8),(1.25,.7),(9/8,1.3)]);x0=A(24)+1.0
for i,r in enumerate((2,2.5,3)):add(fx,tone(SA*4*r,1.0,5),x0+i*.06,.04)
drone(S[8]-.2,D-1.5,.17);tune(B(25)-.1,[(1.25,.5),(1.5,.6),(2,2.0)],.065)
# ---- planned silences: everything but the voice is cut, tails included
SIL=[(B(2)+.05,S[1]+.02),(S[2]-.75,A(5)+.18),(S[3]-.03,S[3]+.7),(B(10)+.15,RW0-.01),(RW1+.12,RW1+.5),(S[5]-.35,S[5]),(st,B(17)+.4),(B(17)+.75,B(17)+1.05),(B(17)+1.4,A(19)+.05),(B(21)+1.15,S[7]+.15)]
gate=np.ones(N)
for a,b in SIL:gate=np.minimum(gate,np.interp(tt,[a-.03,a,b,b+.05],[1,0,0,1]))
ir=n_(2.2)*np.exp(-X(2.2)*2.8);ir=bp(ir,200,5000);ir/=np.sqrt((ir**2).sum())
v,sr=sf.read('vo.wav');v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)));v=sosfilt(butter(2,75,'high',fs=R,output='sos'),v);v/=np.abs(v).max()
rm=np.sqrt(np.maximum(0,sosfilt(butter(1,3,fs=R,output='sos'),v**2)));duck=1-.5*np.clip(rm/.08,0,1)
inn=env([(0,0),(A(10)-.05,0),(A(10),1),(B(10),1),(B(10)+.05,0),(D,0)]);dry=[0,.6,.4]
o=[]
for s in(0,1):
    i=np.roll(ir,s*331);w=fftconvolve(m+.4*fx,i)[:N];wv=fftconvolve(v*(.07+.2*inn),i)[:N];o.append(((m*.8+w*.35+fx)*duck*gate)*.62+v*.85+wv*.5)
o=np.stack(o,1)*np.minimum(1,(D-tt)/1.4).clip(0)[:,None];print('peak',np.abs(o).max(),'silences',[(round(a,1),round(b,1)) for a,b in SIL]);o/=max(1,np.abs(o).max()/.95);sf.write('mix.wav',o,R)
