import sys; sys.path.insert(0,'/Users/prathyushaakundi/Documents/prathyusha/projects/byte-drama/style-test/papercut-motion')
from PIL import Image, ImageDraw, ImageFont
import os; OUT=os.path.dirname(os.path.abspath(__file__))+'/words'; W,H=.98,.60; F='/Users/prathyushaakundi/Documents/prathyusha/projects/byte-drama/everyday-kurukshetra/assets/fonts/'
def go(name,lines,bg='#f3e8d2',ink='#2c1a1c',font='anton.ttf',room_=.80):
    px=1200; im=Image.new('RGB',(px,round(px*H/W)),bg); d=ImageDraw.Draw(im); room=im.height*room_/len(lines); s=40
    while True:
        f=ImageFont.truetype(F+font,s+4)
        if max(d.textlength(l,f) for l in lines)>px*.88 or (s+4)*1.16>room: break
        s+=4
    f=ImageFont.truetype(F+font,s); st=s*1.16; y=im.height/2-st*(len(lines)-1)/2
    [d.text((px/2,y+i*st),l,ink,f,anchor='mm') for i,l in enumerate(lines)]; im.save(f'{OUT}/{name}.png')
for n,l in dict(weight=["YOU'VE PUT","ON WEIGHT."],home=["YOU'RE HOME","ANYWAY, NO?"],sensitive=["YOU'RE TOO","SENSITIVE."],married=["STILL NOT","MARRIED?"],understand=["YOU WON'T","UNDERSTAND."],salary=["GOOD SALARY!","LEND ME SOME."],loud=["TOO","LOUD."],quiet=["TOO","QUIET."],thin=["TOO","THIN."],healthy=["TOO","HEALTHY."]).items():
    if not os.path.exists(f'{OUT}/{n}.png'): go(n,l)
go('changed',["YOU'VE CHANGED.","YOU'VE BECOME","SO RUDE."],room_=.9)
if not os.path.exists(f'{OUT}/right.png'): go('right',['Maybe','they’re right.'],'#ee8370','#3a1512','cg600i.ttf',.9)
