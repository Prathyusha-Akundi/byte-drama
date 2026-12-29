"""Contact sheet with eye close-ups, and how bright each eye white is (0-255). python sheet.py out.jpg name ..."""
import sys, json, os
from PIL import Image, ImageDraw
import numpy as np
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); W = 540; H = 960; C = 270
names = sys.argv[2:]; S = Image.new('RGB', (W * len(names), H + C + 30), 'white')
for i, n in enumerate(names):
    im = Image.open(f'{O}/{n}.png').convert('RGB'); w, h = im.size; e = json.load(open(f'{O}/{n}.json')); out = []
    for k in ('near', 'far'):
        x0, y0, x1, y1 = e[k]; g = np.asarray(im.crop((int(x0*w), int(y0*h), int(x1*w)+1, int(y1*h)+1)).convert('L'))
        out.append(f'{k} {np.percentile(g, 90):.0f}')
    cx = (e['near'][0] + e['far'][2]) / 2 * w; cy = (e['near'][1] + e['far'][3]) / 2 * h; r = .155 * w
    S.paste(im.resize((W, H)), (W * i, 30)); S.paste(im.crop((int(cx-r), int(cy-r/2), int(cx+r), int(cy+r/2))).resize((W, C)), (W * i, H + 30))
    ImageDraw.Draw(S).text((W * i + 8, 8), n + '   eye whites: ' + ', '.join(out), fill='black'); print(n, out)
S.save(sys.argv[1], quality=90)
