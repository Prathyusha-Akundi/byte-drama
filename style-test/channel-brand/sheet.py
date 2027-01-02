"""python sheet.py PICTURES OUT   the options as YouTube shows them: display pictures as circles at 400, 98 and 36 px, and each banner on a computer, a phone and a TV."""
import sys; from PIL import Image, ImageDraw, ImageFont, ImageEnhance; IN, OUT = sys.argv[1:3]; F = lambda k: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', k); BG = '#0f0f0f'
def circle(a, k): q = a.resize((k * 4, k * 4), Image.LANCZOS); z = Image.new('L', q.size); ImageDraw.Draw(z).ellipse((0, 0, k * 4, k * 4), fill=255); return q.resize((k, k), Image.LANCZOS), z.resize((k, k), Image.LANCZOS)
def rounded(a, r): z = Image.new('L', a.size); ImageDraw.Draw(z).rounded_rectangle((0, 0, a.width - 1, a.height - 1), r, fill=255); return a, z
def rich(a): return ImageEnhance.Contrast(ImageEnhance.Color(a.convert('RGB')).enhance(1.16)).enhance(1.05)
DP = (('dp_calm', '1  Calm'), ('dp_blade', '2  Eyes over the blade'), ('dp_smirk', '3  The smirk'), ('dp_wink', '4  The wink')); BAN = (('banner_storm', 'A  Calm in the storm'), ('banner_hills', 'B  Paper hills'), ('banner_crowd', 'C  Everyone is watching'))
def pictures():
    m = Image.new('RGB', (1800, 720), BG); d = ImageDraw.Draw(m)
    for i, (n, t) in enumerate(DP):
        a = rich(Image.open(f'{IN}/{n}.png')); d.text((450 * i + 225, 24), t, font=F(30), fill='white', anchor='mt')
        for k, x, y in ((410, 20, 80), (98, 90, 540), (36, 270, 571)): q, z = circle(a, k); m.paste(q, (450 * i + x, y), z)
        d.text((450 * i + 139, 655), 'channel page', font=F(18), fill='#aaa', anchor='mt'); d.text((450 * i + 288, 655), 'comments', font=F(18), fill='#aaa', anchor='mt')
    m.save(f'{OUT}/display_pictures.jpg', quality=94)
def banners():
    m = Image.new('RGB', (1900, 640 * 3 + 20), BG); d = ImageDraw.Draw(m)
    for i, (n, t) in enumerate(BAN):
        a = rich(Image.open(f'{IN}/{n}.png')).resize((2560, 1440), Image.LANCZOS); y = 640 * i + 20; d.text((30, y), t, font=F(34), fill='white')
        q, z = rounded(a.crop((0, 508, 2560, 932)).resize((1840, 305), Image.LANCZOS), 18); m.paste(q, (30, y + 60), z); d.text((30, y + 374), 'computer', font=F(18), fill='#aaa')
        q, z = rounded(a.crop((507, 508, 2053, 932)).resize((620, 170), Image.LANCZOS), 14); m.paste(q, (30, y + 410), z); d.text((30, y + 588), 'phone', font=F(18), fill='#aaa')
        m.paste(a.resize((320, 180), Image.LANCZOS), (700, y + 405)); d.text((700, y + 592), 'TV', font=F(18), fill='#aaa')
    m.save(f'{OUT}/banners.jpg', quality=94)
pictures(); banners()
