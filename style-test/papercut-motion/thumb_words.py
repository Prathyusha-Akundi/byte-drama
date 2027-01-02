"""python thumb_words.py picture.png thumbnail.jpg "LINE ONE" "LINE TWO" [top size size2]   the series' headline look, kept clear of the 300 px the channel page cuts off"""
import sys, os; from PIL import Image, ImageDraw, ImageFont, ImageFilter; H = os.path.dirname(os.path.abspath(__file__)); src, dst, one, two, *o = sys.argv[1:]; top, s1, s2 = [int(x) for x in o] or (380, 470, 470)
im = Image.open(src).convert('RGB').resize((2160, 3840), Image.LANCZOS)
for words, size, colour in ((one, s1, '#ffffff'), (two, s2, '#ffd21f')):
    f = ImageFont.truetype(f'{H}/../../everyday-kurukshetra/assets/fonts/anton.ttf', size); look = dict(font=f, anchor='mt', stroke_width=18); box = ImageDraw.Draw(im).textbbox((1080, top), words, **look); assert box[0] > 50 and box[2] < 2110 and box[1] >= 340 and box[3] <= 3500, (words, box)
    shade = Image.new('L', im.size); ImageDraw.Draw(shade).text((1090, top + 18), words, fill=230, **look); im.paste((0, 0, 0), mask=shade.filter(ImageFilter.GaussianBlur(14))); ImageDraw.Draw(im).text((1080, top), words, fill=colour, stroke_fill='#0c0618', **look); print(words, box); top = box[3] + 30
im.save(dst, quality=93)
