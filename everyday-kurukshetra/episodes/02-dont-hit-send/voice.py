import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../../assets/voice/kokoro-v1.0.onnx','../../assets/voice/voices-v1.0.bin')
v=k.get_voice_style('bm_george')*.6+k.get_voice_style('am_michael')*.4
# scene, text, pause after, caption, voice
L=[(1,"One message.",.55,"One message."),(1,"Ten seconds to reply.",.5,"*Ten seconds* to reply."),(1,"The whole day, gone.",1.15,"The whole day, *gone.*"),
(2,"You send the perfect comeback.",.75,"You send the\n*perfect comeback.*"),(2,"And for ten seconds, it feels amazing.",.95,"And for ten seconds,\nit feels *amazing.*"),
(3,"Then they reply.",.45,"Then *they* reply."),(3,"So you reply.",.35,"So *you* reply."),(3,"Then they reply.",2.5,"Then *they* reply."),
(4,"By night, the chat is silent.",.55,"By night,\nthe chat is *silent.*"),(4,"But you're still in it.",.75,"But you're *still in it.*"),(4,"I should have said this instead.",3.6,"“I should have said\n*this* instead.”"),
(5,"In the Gita, Krishna says:",.4,"In the Gita, Krishna says:"),(5,"The one who can bear the surge of desire and anger,",.45,"The one who can bear the\nsurge of *desire and anger*"),(5,"is steady, and happy.",1.5,"is *steady,* and *happy.*"),
(6,"Same message.",.3,"Same message."),(6,"Same anger.",.45,"Same *anger.*"),(6,"You even start typing.",.5,"You even start typing."),(6,"Then you ask:",1.35,"Then you ask:"),(6,"Is this worth my day?",1.5,"Is this worth *my day?*"),
(7,"Delete.",.6,"*Delete.*"),(7,"Mute.",.6,"*Mute.*"),(7,"Block, if you have to.",1.6,"*Block,* if you have to."),
(8,"The thought will come back.",.7,"The thought\n*will* come back."),(8,"Let it.",1.0,"*Let it.*"),(8,"It gets smaller.",1.5,"It gets *smaller.*"),
(9,"The best revenge is not giving your precious time to people who disrespect you.",3.4,"")]
FR={1:.75,2:.8,3:.8,4:.3,5:.7,6:.72,7:.75,8:.7}
t=.7;out=[np.zeros(int(t*24000),'f4')];T=[]
for s,x,p,c in L:
    inner=x.startswith('I should');ph=k.tokenizer.phonemize(x,'en-us')
    a,sr=k.create(ph,voice=k.get_voice_style('bf_emma') if inner else v,speed=.86 if inner else .9,is_phonemes=True)
    nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-480):nz[-1]+1400]*(.6 if inner else 1);d=len(a)/sr
    T.append(dict(s=s,x=x,a=t,b=t+d,c=c,p=p));out+=[a.astype('f4'),np.zeros(int(p*sr),'f4')];t+=d+int(p*sr)/sr
a=np.concatenate(out);D=len(a)/24000;S=[0]
for i in range(1,9):
    e=[l for l in T if l['s']==i][-1];S.append(e['b']+FR[i]*e['p'])
S.append(D);sf.write('vo.wav',a,24000);json.dump(dict(L=T,dur=D,S=S),open('t.json','w'),indent=0)
for l in T:print(l['s'],round(l['a'],2),round(l['b'],2),l['x'])
print([round(x,2) for x in S])
