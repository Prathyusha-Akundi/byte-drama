"""Sound for Sameer's five thousand."""
from mixkit import *
M=Mix('sameer');D=M.D
M.voices(dict(narrator=level(M.rd('narrator'),.14),sameer=level(M.rd('sameer')),okay=level(M.rd('okay')),vicky=level(bp(M.rd('vicky'),220,5200,1),.125),uncle=level(lp(M.rd('uncle'),5000,1),.12)),dict(sameer=-.12,okay=-.12,vicky=.3,uncle=-.3))
E=[40,59,55,64,52,59,55,62];SUN=[48,64,60,67,55,64,60,72]
# noodles and scrolling, then Goa
M.pick(.1,4,.042,E,.5,.15)
for a in(1.3,2.35,2.8,3.2):M.slide(a,.45 if a>2 else 1,.035)
for i,(a,m) in enumerate(((4.2,60),(5.05,64),(5.9,67))):M.pop(a,440+i*90);M.note(a+.02,m,.10,2,.5,.3)
M.waves(4.1,6.8,.022);M.pick(4.4,6.7,.04,SUN,.29,.4)
for a in(6.85,15.3,20.3,22.75,28.3,34.05,37.9,42.4):M.slide(a,.7)
# the question nobody answered; the voice note
M.pop(10.5,640,.13,.3);M.waves(10.6,15.6,.026)
for k in range(9):M.tap(15.8+k*.068,.045)
M.note(16.4,55,.13)
M.pop(17.95,700,.09,.3)
for i in range(4):M.clink(18.25+i*.075,2300+i*260,.045,.3)
# ink, seven thousand, lobster two
M.inkair(18.5,23.6,.09)
for k,m in enumerate((40,46,40,45)):M.note(18.7+k*1.2,m,.11,2.2,.12)
M.pencil(19.95,.25,.05,6);M.pencil(20.2,.35,.035,7);M.pop(21.2,530);M.note(21.22,66,.07,1.6,.4,.3)
M.rewind()
# delete, rage, delete
for k in range(8):M.tap(26+k*.05,.04)
for k in range(24):M.tap(26.6+k*.054,.05+.02*(k%3==0),.25+.1*(k%2))
for k in range(12):M.tap(28.2+k*.037,.035)
M.knock(28.9,.3)
for a,m in((29.2,52),(30.75,55),(32.3,54),(33.4,52)):M.note(a,m,.075,2.4,.2)
M.pop(30.75,480,.08,0);M.pencil(31.6,.22,.045,5);M.pop(33.4,420,.08,0);M.pencil(34.05,.3,.05,6)
# he says it
for k in range(20):M.tap(34.95+k*.112,.03)
for a,m in((35.2,52),(35.9,55),(36.6,59),(37.2,64)):M.note(a,m,.085,2.6,.35,.2)
M.pencil(35.2,2.2,.018,5);M.pop(37.6,760,.11,.3)
M.waves(37.8,43.2,.026)
# typing... and he misses the flowers
t=t_(8.6);add(M.fx,(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t))*np.minimum(1,np.minimum(t,8.6-t)/.6),42.9,.006,-.4)   # fridge
for a in D['dots']:
    for i in range(3):M.tap(a+i*.13,.028,.4)
for a,m in zip(D['flt'],(57,60,64,67,69,64,72,69,76,72,76,81)):M.note(a,m,.055,2.4,.4,.3-.45*(a-43.7)/1.6)
for a,m in((43.3,45),(44.8,53),(46.4,48),(47.9,52),(49.6,55)):M.note(a,m,.085,2.8,.2)
M.clink(46.6,900,.025,.1);M.pencil(49.65,.45,.05,4);M.note(49.9,72,.06,2,.4)
M.slide(51.4,1.3);M.pick(51.9,53.3,.05,SUN,.3,.35)
M.save(((.3,3.6),(10.7,15.5),(19.6,22.8),(28.6,34.6),(35.1,37.4),(45.9,50.2)))
