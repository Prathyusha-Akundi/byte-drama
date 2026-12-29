"""Sound for Sunday: birds, a doorbell, running feet, and the guitar coming back."""
from mixkit import *
M=Mix('ending');D=M.D
def lv(x,cuts,rms=.13):
    y=x.copy();b=[0]+[int(c*SR) for c in cuts]+[len(x)]
    for i,j in zip(b,b[1:]):y[i:j]=level(x[i:j],rms)
    return y
isha=lv(bp(M.rd('isha'),260,3600),(),.11) # on the phone
M.voices(dict(narrator=lv(M.rd('narrator'),(3.2,7.4,11.0,12.3)),tanvi=lv(M.rd('tanvi'),(),.125),isha=isha,sameer=lv(M.rd('sameer'),(1.9,),.125),ishaan=lv(M.rd('ishaan'),(2.9,4.95),.12)),dict(tanvi=-.08,isha=.25,sameer=-.18,ishaan=.16))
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
def bell(a,m_,v=.1):t=t_(1.1);f=440*2**((m_-69)/12);add(M.fx,(np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*6))*np.exp(-t*4.2),a,v,.1)
A=[45,57,64,69,73,69,64,57];D_=[50,57,62,66,69,66,62,57];E=[40,56,59,64,68,64,59,56];F=[42,57,61,66,69,66,61,57]
def bed(a,b,v,step,br=.34):
    i=0;x=a
    while x<b:
        P=(A,F,D_,E)[(i//8)%4];M.note(x,P[i%8],v*(1.5 if i%8==0 else 1),2.4,br,-.1+.2*(i%2));x+=step;i+=1
# Sunday morning
for a,f in((.1,3100),(.8,3400),(2.7,2950),(5.9,3250),(9.9,3050),(13.6,3350)):bird(a,f,.016)
bed(.1,6.4,.036,.27)
for i in range(8):paw(.45+i*.15,.09*(1-i*.08),-.2-.06*i)
M.tap(.8,.1,.1);M.note(3.7,73,.05,1.8,.4,.2)
M.slide(6.05,1.1,.045)
# the door
bell(6.62,76,.09);bell(6.95,72,.09);M.slide(7,.4,.04);M.knock(7.42,.12)
bed(7.2,14.4,.028,.31)
M.pop(12.4,520,.06,.1)
M.note(14.62,57,.1,2.2,.35,-.1);M.note(14.62,64,.08,2.2,.35,.1)
M.note(15.65,69,.07,1.8,.4,.1)
for i in range(13):step=.13;paw(16.25+i*step,.17*(1-i*.05),.1+.05*i)
# everybody, one last time
bed(16.2,31.8,.042,.25,.38)
for i,a in enumerate((25.9,26.18,26.46,26.74,27.02,27.3)):M.pop(a,480+45*i,.05,-.2+.08*i)
for i in range(12):M.note(25+i*.34,(69,73,76,78,81,85)[i%6],.03,2.2,.42,-.3+.055*i)
M.slide(31.8,1.3,.04);M.pencil(32.7,1,.045);M.pencil(33.6,.6,.045)
bed(32,34.3,.038,.27,.36)
for i,p in enumerate((45,57,64,69,73,81)):M.note(34.4+i*.07,p,.085,2.6,.38,-.2+.08*i)
M.save(tuple((c[0],c[1]) for c in D['srt']))
