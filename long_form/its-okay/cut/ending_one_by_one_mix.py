"""Sound for the summary: morning birds, the six sentences again, and the guitar all the way through."""
from mixkit import *
M=Mix('ending');D=M.D
def lv(x,cuts,rms=.13):
    y=x.copy();b=[0]+[int(c*SR) for c in cuts]+[len(x)]
    for i,j in zip(b,b[1:]):y[i:j]=level(x[i:j],rms)
    return y
W=lambda n,cuts=(),r=.128:lv(M.rd(f'../{n}/{n}'),cuts,r)
M.voices(dict(narrator=lv(M.rd('narrator'),(3.2,7.4,11.0,12.3)),divya=W('divya',(1.2,)),sameer=W('sameer',(3.2,6.1)),anu=W('anu'),nikita=W('nikita',(3.9,5.9)),kavita=W('kavita',(2.9,4.75)),tanvi=W('tanvi',(6.5,9.1))),dict(divya=-.1,sameer=.1,anu=-.1,nikita=.1,tanvi=-.1))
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
A=[45,57,64,69,73,69,64,57];D_=[50,57,62,66,69,66,62,57];E=[40,56,59,64,68,64,59,56];F=[42,57,61,66,69,66,61,57]
def bed(a,b,v,step,br=.34):
    i=0;x=a
    while x<b:
        P=(A,F,D_,E)[(i//8)%4];M.note(x,P[i%8],v*(1.5 if i%8==0 else 1),2.4,br,-.1+.2*(i%2));x+=step;i+=1
crickets(0,1.1,.010)
for a,f in((.6,3100),(1.2,3400),(4.3,2950),(9.4,3250),(17.3,3050),(30.3,3300)):bird(a,f,.016)
bed(.05,1.7,.03,.42);bed(1.7,20.6,.034,.29);bed(20.6,30.6,.042,.25,.38)
for i,a in enumerate((.95,1.1,1.25,1.4,1.55)):M.pop(a,460+50*i,.05,-.2+.1*i)
for a in(2.1,4.15,7.05,9.35,11.5,17.3):M.slide(a,.6,.03)
for i,(a,p) in enumerate(((4.1,73),(7.1,76),(9.4,78),(11.55,81),(13.2,78),(20.2,85))):M.note(a,p,.055,2.2,.4,-.2+.08*i)
M.slide(20.6,1.3,.04)
for i in range(6):M.pop(22.3+i*.28,480+45*i,.045,-.2+.08*i)
for i in range(12):M.note(21.2+i*.36,(69,73,76,78,81,85)[i%6],.03,2.2,.42,-.3+.055*i)
M.slide(30.2,1.3,.04);M.pencil(31.1,1,.045);M.pencil(32,.6,.045)
bed(30.6,32.7,.038,.27,.36)
for i,p in enumerate((45,57,64,69,73,81)):M.note(32.8+i*.07,p,.085,2.6,.38,-.2+.08*i)
M.save(tuple((c[0],c[1]) for c in D['srt']))
