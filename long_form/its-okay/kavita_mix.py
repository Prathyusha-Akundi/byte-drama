"""Sound for Kavita and Arjun: the night, a clock, and a light guitar so it never goes dead silent."""
from mixkit import *
M=Mix('kavita');D=M.D
def lv(x,cuts,rms=.13):
    y=x.copy();b=[0]+[int(c*SR) for c in cuts]+[len(x)]
    for i,j in zip(b,b[1:]):y[i:j]=level(x[i:j],rms)
    return y
M.voices(dict(narrator=lv(M.rd('narrator'),(5.4,)),narrator2=lv(M.rd('narrator2'),(7.7,)),kavita=lv(M.rd('kavita'),(2.9,4.75,7.3),.12),arjun=lv(M.rd('arjun'),(4.2,6.75),.125)),dict(kavita=-.14,arjun=.16))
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
# a nice evening
SOFT=[45,64,61,69,52,64,61,71];SUN=[45,64,69,73,52,64,69,76]
M.slide(0,1.2,.045);crickets(0,9.2);M.pick(.3,8.9,.034,SOFT,.42,.28)
M.note(5.15,57,.10);M.slide(7.85,.95,.045)
# the sofa
for i in range(9,16):tick(i,.05 if i%2 else .036)
for a,d in((9.05,.5),(11.05,.5)):creak(a,.03,d)
for a in(9.35,11.2):M.slide(a,.5,.035)
for i,p in enumerate((40,41,40,46,41,40)):M.note(9.4+i*1.1,p,.09,2.2,.1)
M.inkair(11.7,16.2,.09)
M.rewind()
# her words
for a,p in((18.1,57),(18.5,61),(18.9,64),(19.3,69)):M.note(a,p,.08,2.6,.35,-.05)
M.note(17.35,45,.06,2.4,.2);crickets(16.9,36,.010);M.pick(19.7,31.4,.03,SUN,.46,.3)
for i in range(6):step(26.3+i*.33,.08*(1-.1*i),.3+.07*i)
M.slide(27.95,.55,.035);M.knock(28.44,.2);M.clink(28.58,1500,.045,-.2)
# water lilies
for i,(a,p) in enumerate(zip(sorted(D['flt']),(57,61,64,66,69,71,73,76,73,78,81,85))):M.note(a,p,.045,2.4,.4,-.3+.05*i)
# last window
M.slide(30.7,1.5,.045);M.pick(31.5,35.9,.034,SOFT,.42,.28)
M.save(tuple((c[0],c[1]) for c in D['srt']))
