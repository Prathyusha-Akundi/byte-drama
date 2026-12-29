"""Sound for the summary: morning birds, leaves and flowers opening (the music is added in score.py)."""
from mixkit import *
M=Mix('ending');D=M.D
def lv(x,cuts,rms=.13):
    y=x.copy();b=[0]+[int(c*SR) for c in cuts]+[len(x)]
    for i,j in zip(b,b[1:]):y[i:j]=level(x[i:j],rms)
    return y
M.voices(dict(narrator=lv(M.rd('narrator'),(3.2,7.4,11.0,12.3))),{})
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
crickets(0,1.1,.010)
for a,f in((.6,3100),(1.2,3400),(4.6,2950),(9.4,3250),(13,3050),(22.6,3300)):bird(a,f,.014)
for i,a in enumerate((.95,1.1,1.25,1.4,1.55)):M.tap(a,.09,-.2+.1*i)
M.slide(3.2,1.8,.03);M.slide(12.2,1.8,.035);M.slide(18.7,1.3,.035)
for a in(13.4,13.8,14.4,15.3,16.1,16.9):M.tap(a,.07,.1)
M.pencil(20,1,.04);M.pencil(20.9,.6,.04)
M.save(tuple((c[0],c[1]) for c in D['srt']))
