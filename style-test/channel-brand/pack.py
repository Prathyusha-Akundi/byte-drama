"""python pack.py DP_PICTURES BANNER_PICTURES LOOP_PICTURES   makes options/: upload-ready files, the two preview sheets and one video of both rough loops."""
import os, shutil, subprocess, sys, tempfile; from PIL import Image, ImageDraw, ImageEnhance, ImageFont
DPS, BANS, LOOPS = sys.argv[1:4]; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f'{HERE}/options'; os.makedirs(OUT, exist_ok=True)
T = tempfile.mkdtemp(); [shutil.copy(f'{d}/{n}.png', T) for d, ns in ((DPS, ('dp_calm', 'dp_blade', 'dp_smirk', 'dp_wink')), (BANS, ('banner_storm', 'banner_hills', 'banner_crowd'))) for n in ns]
sys.argv = ['sheet.py', T, OUT]; exec(open(f'{HERE}/sheet.py').read())
for i, n in enumerate(('dp_calm', 'dp_blade', 'dp_smirk', 'dp_wink'), 1): rich(Image.open(f'{T}/{n}.png')).save(f'{OUT}/display_{i}_{n[3:]}.png')
for k, n in zip('ABC', ('banner_storm', 'banner_hills', 'banner_crowd')): rich(Image.open(f'{T}/{n}.png')).save(f'{OUT}/banner_{k}_{n[7:]}.jpg', quality=95, subsampling=0)
for i in range(84):
    m = Image.new('RGB', (1536, 640), BG); d = ImageDraw.Draw(m)
    for k, (a, t) in enumerate((('crowd', 'C  Everyone is watching'), ('storm', 'A  Calm in the storm'))):
        m.paste(rich(Image.open(f'{LOOPS}/anim_{a}_{i:04d}.jpg')).crop((0, 254, 1280, 467)).resize((1536, 256), Image.LANCZOS), (0, 320 * k + 50)); d.text((16, 320 * k + 12), t, font=F(26), fill='white')
    m.save(f'{T}/m{i:04d}.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-stream_loop', '1', '-framerate', '12', '-i', f'{T}/m%04d.png', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{OUT}/moving_banners_rough.mp4'], check=True)
for f in sorted(os.listdir(OUT)):
    p = f'{OUT}/{f}'; print(f, '' if f.endswith('mp4') else Image.open(p).size, f'{os.path.getsize(p) / 1e6:.1f} MB')
