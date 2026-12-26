import os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));os.chdir(os.path.dirname(os.path.abspath(__file__)))
GL=['--use-angle=metal','--ignore-gpu-blocklist'] if sys.platform=='darwin' else ['--use-angle=swiftshader','--use-gl=angle','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
import http.server,threading,functools,base64,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=GL);g=b.new_page();g.on('pageerror',lambda e:print(e))
    g.goto(f'http://127.0.0.1:{srv.server_port}/episodes/01-closing-the-door/thumb.html');g.wait_for_function('window.ready',timeout=90000);d=g.evaluate('thumb()');b.close()
im=cv2.cvtColor(cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),'u1'),1),cv2.COLOR_BGR2RGB)
q=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);q=cv2.GaussianBlur(cv2.subtract(q,(150,150,150,0)),(0,0),9);im=cv2.add(im,cv2.resize(cv2.convertScaleAbs(q,alpha=.4),(2160,3840)))
I=Image.fromarray(im).convert('RGB');W,H=I.size
sh=Image.new('L',(1,H));sh.putdata([int(190*max(0,1-y/1500)**.8)+int(150*max(0,(y-3000)/840)) for y in range(H)]);I.paste((8,4,20),(0,0),sh.resize((W,H)))
def line(t,y,size,col,ang=0):
    f=ImageFont.truetype('../../assets/fonts/anton.ttf',size);x0,y0,x1,y1=f.getbbox(t,stroke_width=16);L=Image.new('RGBA',(x1-x0+160,y1-y0+160));D=ImageDraw.Draw(L);o=(80-x0,80-y0)
    S=Image.new('RGBA',L.size);ImageDraw.Draw(S).text((o[0]+10,o[1]+18),t,font=f,fill=(0,0,0,230),stroke_width=16,stroke_fill=(0,0,0,230));S=S.filter(ImageFilter.GaussianBlur(14));D.text(o,t,font=f,fill=col,stroke_width=16,stroke_fill=(12,6,24,255))
    S.alpha_composite(L);S=S.rotate(ang,expand=True,resample=Image.BICUBIC);print(t,S.width-160);I.paste(S,((W-S.width)//2,y),S)
line('THEY WANT',250,470,(255,255,255,255),2);line('THIS FACE',740,500,(255,214,40,255),2)
I.save('thumbnail.jpg',quality=93)
S=Image.new('RGB',(1000,960),(20,20,20));S.paste(I.resize((540,960),Image.LANCZOS),(0,0));S.paste(I.resize((180,320),Image.LANCZOS),(600,0));S.paste(I.resize((100,178),Image.LANCZOS),(840,0));S.save('tp.png')
