import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../../assets/voice/kokoro-v1.0.onnx','../../assets/voice/voices-v1.0.bin')
# scene, text, pause after
L=[(1,"Some insults are said so softly, nobody else even notices.",.55),(1,"But you do.",1.5),
(1,"And the moment you react, you become the problem.",.65),
(2,"They need that reaction. So don't give it.",.45),(2,"Not a reply. Not a tear. Not even a look.",.75),
(3,"But ignoring is not tolerating.",.45),(3,"Tolerating is sitting there, and swallowing it.",.5),
(4,"Ignoring is closing the door.",.95),
(5,"In the Gita, Krishna says who is dear to him.",.45),(5,"One who disturbs no one, and whom no one can disturb.",.95),
(6,"So don't let their words spoil your peace.",.35),(6,"And don't spoil theirs.",.75),
(7,"How? Take them out of your inner circle.",.5),(7,"Fewer calls.",.4),(7,"Shorter visits.",.4),(7,"And your plans, your problems, your news? No longer theirs to know.",.8),
(8,"Slowly, they leave your story, and join the audience.",.5),(8,"Watching you move forward, without them.",.85),
(9,"And you?",.4),(9,"You're not even looking back.",2.8)]
v=k.get_voice_style('bm_george')*.6+k.get_voice_style('am_michael')*.4
t=1.75;out=[np.zeros(int(1.75*24000),'f4')];T=[]
for s,x,p in L:
    ph=k.tokenizer.phonemize(x,'en-us').replace('dʒuːnə','dʒʊnə')
    tn=x.startswith(('You don\'t value','We are diff'));a,sr=k.create(ph,voice=k.get_voice_style('bf_emma') if tn else v,speed=.84 if tn else .92,is_phonemes=True)
    nz=np.where(np.abs(a)>.01)[0]; a=a[max(0,nz[0]-480):nz[-1]+1400]
    d=len(a)/sr; T.append(dict(s=s,x=x,a=t,b=t+d)); 
    out+=[a.astype('f4'),np.zeros(int(p*sr),'f4')]; t+=d+int(p*sr)/sr
a=np.concatenate(out); sf.write('vo.wav',a,24000); json.dump(dict(L=T,dur=len(a)/24000),open('t.json','w'),indent=0)
for l in T: print(l['s'],round(l['a'],2),round(l['b'],2),l['x'])
print(len(a)/24000)

# wordless murmur: neutral filler speech, reversed; muffled later in the mix
a,sr=k.create("Mm, so then, there it was, all along, really.",voice=k.get_voice_style('af_heart'),speed=.95,lang='en-us');nz=np.where(np.abs(a)>.01)[0];sf.write('mur.wav',a[nz[0]:nz[-1]][::-1],sr);print('mur',(nz[-1]-nz[0])/sr)
