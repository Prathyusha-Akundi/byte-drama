"""Sound for Tanvi and Isha: night, a clock, first birds, and a light guitar all the way through."""
from mixkit import *
M=Mix('tanvi');D=M.D
def lv(x,cuts,rms=.13):
    y=x.copy();b=[0]+[int(c*SR) for c in cuts]+[len(x)]
    for i,j in zip(b,b[1:]):y[i:j]=level(x[i:j],rms)
    return y
isha=lv(bp(M.rd('isha'),260,3600),(4.3,7),.105) # she is on the phone
M.voices(dict(narrator=lv(M.rd('narrator'),(8.1,)),tanvi=lv(M.rd('tanvi'),(2.2,6.5),.125),isha=isha),dict(tanvi=-.1,isha=.2))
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
SOFT=[45,64,61,69,52,64,61,71];SUN=[45,64,69,73,52,64,69,76];LOW=[45,60,57,64,52,60,57,65]
# the seventh night
M.slide(.15,1.2,.045);crickets(0,10.2);M.pick(.3,6.9,.034,SOFT,.42,.28)
M.pick(7,14.3,.032,LOW,.46,.24);M.slide(7,1,.03)
for i in range(7,15):tick(i+.2,.045 if i%2 else .032)
M.inkair(7.6,14.6,.08)
for i,p in enumerate((40,41,40,45,41)):M.note(8+i*1.35,p,.085,2.2,.1)
M.clink(11.35,1650,.09,.35)
for a,f in((11.5,3100),(12.2,3400),(13.1,2950),(13.8,3300)):bird(a,f)
M.rewind()
# her words
crickets(16,35.5,.010);M.pick(16.2,22.4,.03,SOFT,.46,.28)
for a,p in((22.8,57),(23.3,61),(23.8,64),(24.3,69)):M.note(a,p,.07,2.6,.35,-.05)
M.pick(25,35.3,.032,SUN,.44,.3)
M.pop(28.8,430,.08,.15);M.slide(28.9,.35,.03);M.pencil(29.55,.85,.05)
for i,(a,p) in enumerate(zip(sorted(D['flt']),(57,61,64,66,69,71,73,76,73,78,81))):M.note(a,p,.042,2.4,.4,.2-.04*i)
M.tap(31.52,.2,-.3);M.tap(31.58,.12,-.3)
# six dark windows, and nobody is asleep
M.slide(33.5,1.5,.045)
M.save(tuple((c[0],c[1]) for c in D['srt']))
