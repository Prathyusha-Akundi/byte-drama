"""Join the eight parts: python join.py -> out/its-okay.mp4 and .srt. Picture is copied untouched; soft guitar notes carry the sound over each join."""
import glob,re,subprocess as sp,numpy as np,soundfile as sf,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from mixkit import pluck,SR
from sfx import add,lp,noise
P=sorted(glob.glob('out/0[1-8]-*.mp4'));assert len(P)==8
parts,cues,at,starts=[],[],0,[]
sec=lambda s:(lambda h,m,x:int(h)*3600+int(m)*60+float(x.replace(',','.')))(*s.split(':'))
for f in P:
    n=int(sp.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f]).split()[0].strip(b','))
    raw=sp.check_output(['ffmpeg','-v','error','-i',f,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']);x=np.frombuffer(raw,'<f4').reshape(-1,2).astype(float);k=n*SR//24
    x=x[:k] if len(x)>=k else np.vstack([x,np.zeros((k-len(x),2))]);r=int(.02*SR);x[:r]*=np.linspace(0,1,r)[:,None];x[-r:]*=np.linspace(1,0,r)[:,None]
    parts.append(x);starts.append(at)
    for b in open(f[:-3]+'srt').read().strip().split('\n\n'):
        L=b.split('\n');a,e=L[1].split(' --> ');cues.append((at+sec(a),at+min(sec(e),n/24),'\n'.join(L[2:])))
    at+=n/24
mix=np.vstack(parts)
for j in starts[1:]:
    for i,(d,m) in enumerate(((-.95,57),(-.62,64),(-.29,69),(.04,73),(.37,69),(.7,64))):add(mix,pluck(m,2.4,bright=.3),j+d,.05*(1.2 if i==3 else 1),.12*(-1)**i)
# no dead air: a faint room tone everywhere, and a soft guitar note wherever the sound drops away
w=int(.1*SR);lv=np.array([20*np.log10(np.sqrt((mix[i:i+w]**2).mean())+1e-9) for i in range(0,len(mix)-w,w)]);i=k=0;fills=[]
while i<len(lv):
    e=i
    while e<len(lv) and lv[e]<-44:e+=1
    if e-i>=3:
        t=i*.1
        while t<e*.1-.1:add(mix,pluck((57,64,69,66,61,69)[k%6],2.2,bright=.28),t,.045,.15*(-1)**k);k+=1;t+=.42
        fills.append((round(i*.1,1),round((e-i)*.1,1)))
    i=max(e,i+1)
r=lp(noise(20),420);r=np.tile(r/np.sqrt((r**2).mean()),len(mix)//len(r)+1)[:len(mix)];mix+=(r*10**(-54/20))[:,None]
print('filled (start, seconds):',fills)
T='/tmp' if len(sys.argv)<2 else sys.argv[1]
sf.write(f'{T}/full.wav',mix,SR,subtype='FLOAT');open(f'{T}/full.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in P))
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{T}/full.txt','-i',f'{T}/full.wav','-map','0:v','-map','1:a','-c:v','copy','-af','aresample=192000,alimiter=limit=0.82:level=0:latency=1,aresample=48000','-c:a','aac','-b:a','320k','-movflags','+faststart','out/its-okay.mp4'],check=True)
ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000)
open('out/its-okay.srt','w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{c}\n' for i,(a,b,c) in enumerate(cues)))
for f,s in zip(P,starts):print(f,'%d:%05.2f'%(s//60,s%60))
print('total %d:%05.2f'%(at//60,at%60),len(cues),'cues, overlaps:',[round(a[0],1) for a,b in zip(cues,cues[1:]) if a[1]>b[0]+.001])
