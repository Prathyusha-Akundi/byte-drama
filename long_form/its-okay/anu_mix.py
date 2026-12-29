"""Sound for Anu's namaste."""
from mixkit import *
M=Mix('anu');D=M.D
n=M.rd('narrator');k=int(1.45*SR);nn=level(n,.14);nn[k:]=level(n[k:],.14);n0=level(n[:k],.125)
u=M.rd('uncle');k=int(2.7*SR);uu=level(u,.135);uu[k:]=level(u[k:],.14)
M.voices(dict(narrator=nn,narr0=n0,uncle=uu,meera=level(M.rd('meera')),anu=level(M.rd('anu'),.13),guest=level(M.rd('guest'),.11),aunty=level(M.rd('aunty'),.13)),dict(uncle=.22,meera=-.2,anu=-.06,guest=-.1,aunty=0))
PARTY=[45,64,61,69,52,64,61,71];SUN=[45,64,69,73,52,64,69,76];LOW=(40,41,40,46)
def step(a,v=.09):t=t_(.12);add(M.fx,lp(noise(.12),420)*np.exp(-t*38),a,v,.15)
def thump(a,v=.5):t=t_(.4);add(M.fx,np.sin(2*np.pi*(62*t+9*np.exp(-t*22)))*np.exp(-t*13),a,v,-.05)
# leaving a party: a light guitar, shoes, the uncle's big arms
M.pick(.1,8.6,.045,PARTY,.34,.32)
M.slide(.5,1.3,.045);M.slide(2.9,1,.03);M.slide(3.2,.6,.025)
M.note(4.15,57,.10)
for a in(6.85,7.1,7.35,7.6):step(a,.07)
for a in(7.4,7.75,8.05):step(a,.16)
M.slide(8.05,.5,.05)
# nobody asked her
M.inkair(8.8,12.5,.10)
for i,m in enumerate(LOW):M.note(8.9+i*.95,m,.12,2.2,.1)
M.rewind()
# her hand, her mother's hand
M.slide(14.35,.8,.02);M.note(15.2,57,.05,2.4,.2);M.slide(15.45,.45,.03);M.slide(16.2,.5,.025);M.note(17.75,61,.055,2.4,.25)
for a in(18.5,18.8,19.05):step(a,.06)
M.tap(19.35,.09,-.05)
for a,m in((19.9,57),(20.3,61),(20.7,64),(21.2,69)):M.note(a,m,.085,2.6,.35,.05)
M.pencil(19.9,1.6,.018,5);M.knock(21.7,.26)
M.note(24.2,52,.06,2.4,.2)
# jasmine
for i,(a,m) in enumerate(zip(D['flt'],(57,61,64,69,71,73,76,73,78,81))):M.note(a,m,.055,2.4,.42,-.3+.05*i)
M.note(26.9,45,.09,2.8,.2);M.note(28.3,50,.08,2.8,.2)
M.slide(28.2,.8,.03);M.clink(29.57,2900,.10,.25);M.clink(29.87,3300,.05,.27)
M.pick(29.9,34.5,.036,SUN,.36,.34)
for f,a in((988,31.6),(784,31.95)):t=t_(1.1);add(M.fx,(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2*t))*np.exp(-t*4.2),a,.045,.1)
# upstairs
thump(35.62);M.clink(35.7,1700,.03,-.1)
M.slide(36.3,1.2,.045);M.clink(37.4,2100,.035,.1);M.pick(38.2,40.1,.05,PARTY,.3,.35)
M.save(((.5,2.7),(4.1,5.9),(6.2,7.8),(10,11.2),(19.75,21.4),(22.2,23.9),(24.75,26.1),(32,34.2),(34.6,37.2),(37.55,39.4)))
