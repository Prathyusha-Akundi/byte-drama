"""Sound for the sleepless night: crickets, a purring scribble, and a light guitar all the way through."""
from mixkit import *
M=Mix('night');D=M.D
def lv(x,cuts,rms=.13):
    y=x.copy();b=[0]+[int(c*SR) for c in cuts]+[len(x)]
    for i,j in zip(b,b[1:]):y[i:j]=level(x[i:j],rms)
    return y
M.voices(dict(narrator=lv(M.rd('narrator'),(2.1,3.95,7.2,9.7,11.6)),arjun=lv(M.rd('arjun'),(),.12)),dict(arjun=-.18))
rng=np.random.default_rng(4)
def crickets(a,b,v=.011):
    for p,f,o in((-.5,4150,0),(.55,4480,.37)):
        x=a+o
        while x<b-.4:
            t=t_(.3);e=np.sin(np.pi*t/.3)**.6*(np.sin(2*np.pi*27*t)>0)
            add(M.fx,lp(np.sin(2*np.pi*f*t)*e,6000),x,v*min(1,(x-a)/1+.2),p);x+=.78+rng.random()*.25
def step(a,v=.09,p=.3):t=t_(.12);add(M.fx,lp(noise(.12),420)*np.exp(-t*38),a,v,p)
def tick(a,v=.05):t=t_(.05);add(M.fx,bp(noise(.05),1800,4200)*np.exp(-t*140),a,v,0)
def creak(a,v=.05,d=.5):t=t_(d);f=118+26*np.sin(np.pi*t/d);add(M.fx,lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*19*t)),700)*np.sin(np.pi*t/d),a,v,.15)
def bird(a,f=3100,v=.02,p=-.5):
    for i,(o,k) in enumerate(((0,1),(.13,1.14),(.25,.94))):
        t=t_(.1);add(M.fx,np.sin(2*np.pi*(f*k*t+1800*t*t))*np.sin(np.pi*t/.1)**2,a+o,v,p)
def purr(a,b,v=.03,p=0):d=b-a;t=t_(d);add(M.fx,lp(noise(d),420)*(.35+.65*(np.sin(2*np.pi*23*t)>-.2))*(.55+.45*np.sin(2*np.pi*t/1.9))*np.minimum(1,np.minimum(t,d-t)/.3),a,v,p)
def paw(a,v=.05,p=0):t=t_(.07);add(M.fx,lp(noise(.07),900)*np.exp(-t*70),a,v,p)
SOFT=[45,64,61,69,52,64,61,71];SUN=[45,64,69,73,52,64,69,76];LOW=[45,60,57,64,52,60,57,65]
# eyes open, then three beds
crickets(0,26,.010);M.pick(.2,12.2,.033,SOFT,.44,.27);M.slide(1.2,1.2,.04)
for i,a in enumerate((3,3.28,3.56)):paw(a,.2,-.3+.3*i);M.note(a,45+3*i,.07,1.8,.15,-.3+.3*i)
purr(3.4,9.1,.045,-.1)
# Arjun got home
M.buzz(7.35,.06,-.25);M.note(7.4,69,.07,2,.4,-.2);M.note(7.55,73,.06,2,.4,-.2)
for i in range(13):paw(9.35+i*.14,.09*(1-i*.05),-.2-.04*i)
for i in range(16):paw(9.85+i*.13,.08*(1-i*.045),.1-.05*i)
M.slide(11.3,1.1,.04)
# Vicky
M.pick(12.4,22,.042,LOW,.46,.24)
M.pop(13.15,300,.16,.25);M.note(13.2,41,.10,2.6,.12)
for a in(15.4,16.65,17.6,18.55):M.slide(a,.35,.035)
for i in range(13):M.tap(19.08+i*.088,.05)
for i in range(8):M.tap(21.36+i*.072,.045)
# the marigolds, then Sunday
M.slide(22,.7,.03);M.pick(22.1,28.4,.034,SUN,.44,.3)
for a,p in((22.4,57),(22.8,61),(23.2,64),(23.7,69)):M.note(a,p,.055,2.6,.38,-.3)
M.slide(24.6,1.2,.04);M.pencil(26.5,.4,.05);M.slide(26.55,.45,.05)
for a,f in((26.9,3100),(27.6,3400),(28.2,2950)):bird(a,f)
purr(25.6,28.9,.03,-.15)
M.save(tuple((c[0],c[1]) for c in D['srt']))
