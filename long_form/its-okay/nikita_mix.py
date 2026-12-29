"""Sound for Nikita and the question."""
from mixkit import *
M=Mix('nikita');D=M.D
n=M.rd('narrator');k=int(3*SR);nn=level(n,.135);nn[:k]=level(n[:k],.13)
a=M.rd('aunty');aa=level(a,.13);k=int(5.3*SR);aa[k:]=level(a[k:],.12)
M.voices(dict(narrator=nn,aunty=aa,nikita=level(M.rd('nikita'),.13),cousin=level(M.rd('cousin'),.12)),dict(aunty=-.22,nikita=.18,cousin=-.05))
DIN=[45,64,61,69,52,64,61,71];SUN=[45,64,69,73,52,64,69,76];LOW=(40,41,40,46)
def tick(a,v=.05):t=t_(.05);add(M.fx,bp(noise(.05),1800,4200)*np.exp(-t*140),a,v,0)
# dinner
M.pick(.1,3.4,.045,DIN,.36,.32);M.slide(.6,1.2,.045)
for x,f in((1.2,2300),(2.75,1900),(3.15,2600)):M.clink(x,f,.035,-.15)
M.slide(2.1,1.05,.05);M.pencil(2.5,.25,.05,4);M.pop(3.62,520,.07,.2)
M.note(5,57,.08);M.pencil(5.75,1.15,.05,11)
for x in(6.1,6.5,6.9):M.pop(x,620,.03,-.1)
M.note(7.6,52,.08,2.4,.2)
# she goes quiet
M.inkair(9.6,13.9,.10)
for i,m in enumerate(LOW):M.note(10+i*1,m,.12,2.2,.1)
M.rewind()
# the answer, and the card going back
M.note(15.9,57,.05,2.4,.2)
for x,m in((17,57),(17.5,61),(18.05,64),(18.9,69),(19.4,73)):M.note(x,m,.08,2.6,.35,.05)
M.slide(17.05,1.15,.06);M.pencil(17,1.5,.014,5);M.knock(20.8,.26)
# silence: only the clock
for i in range(int((28.4-20.1)/.75)):
    x=20.5+i*.75
    if not(22.5<x<24.9 or 25.1<x<26.8):tick(x,.05 if i%2 else .036)
M.slide(24.3,.6,.07);M.knock(24.92,.12)
# lotuses
for i,(x,m) in enumerate(zip(D['flt'],(57,61,64,69,71,73,76,73,78,81))):M.note(x,m,.05,2.4,.4,-.1+.05*i)
M.note(26.8,45,.08,2.8,.2);M.slide(28.9,.7,.06)
M.slide(30.15,.7,.045);M.pop(30.85,300,.07,-.2)
M.pick(32,36.3,.036,SUN,.36,.34)
# the scooter
d=3.3;t=t_(d);f=np.where(t<2.5,62-6*t,47-14*(t-2.5));ph=2*np.pi*np.cumsum(f)/SR
add(M.fx,lp((np.sin(ph)+.6*np.sign(np.sin(ph*.5))*np.sin(ph*2)+.25*noise(d)*(np.sin(ph*.5)>0)),520)*np.minimum(1,t/1.8)*np.minimum(1,(d-t)/.12),35.9,.036,.4)
M.clink(39.42,1500,.035,.35);M.clink(39.62,1700,.03,.35)
M.note(39.3,52,.08,2.6,.2);M.note(40.3,46,.07,2.4,.12)
M.save(tuple((c[0],c[1]) for c in D['srt'] if c[0]!=18.65))
