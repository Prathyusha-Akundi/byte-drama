"""Draws brand.py's pictures on one Modal GPU, so the Mac stays free.  modal run modal_brand.py --out FOLDER --limit SECONDS --jobs "res samples name name|res samples name"
Each job (split by |) is its own Blender on the same GPU. The container stops at the limit, so the cost can't run away (about 4 cents a minute)."""
import io, os, subprocess, threading, time
from pathlib import Path
import modal
HERE = Path(__file__).resolve().parent; BL = 'blender-5.3.1-linux-x64'; W = '/w'; K = 'everyday-kurukshetra/'
image = (modal.Image.debian_slim().apt_install('curl', 'xz-utils', 'libxi6', 'libxxf86vm1', 'libxfixes3', 'libxrender1', 'libgl1', 'libegl1', 'libxkbcommon0', 'libsm6', 'libice6', 'libgomp1', 'libx11-6')
    .run_commands(f'curl -sfL https://download.blender.org/release/Blender5.3/{BL}.tar.xz | tar xJ -C /opt').env({'NVIDIA_DRIVER_CAPABILITIES': 'all'}).apt_install('ffmpeg').pip_install('numpy', 'pillow'))      # same lines as modal_film.py, so it is already built
if modal.is_local():
    ROOT = HERE.parents[1]; F = ROOT / 'style-test/papercut-motion'
    image = (image.add_local_dir(ROOT / K / 'assets/papercut', f'{W}/{K}assets/papercut', ignore=['previews/**', '**/*.blend1']).add_local_dir(ROOT / K / 'assets/fonts', f'{W}/{K}assets/fonts')
        .add_local_dir(ROOT / K / 'engine/papercut', f'{W}/{K}engine/papercut', ignore=['**/__pycache__/**']).add_local_file(ROOT / 'style-test/origami/paper.py', f'{W}/style-test/origami/paper.py')
        .add_local_dir(F, f'{W}/style-test/papercut-motion', ignore=['**/__pycache__/**', 'out/**', '*before*', '*_v10.py', 'crowd/**', '*.fbx', '**/*.blend1', 'modal_film.py']).add_local_file(HERE / 'brand.py', f'{W}/style-test/channel-brand/brand.py'))
app = modal.App('channel-brand')

@app.function(image=image, gpu='L40S', cpu=(4, 6), memory=12288, timeout=900, max_containers=1, retries=0)
def draw(jobs, limit, video=0):
    from PIL import Image
    t0 = time.time(); r = Path('/tmp/w'); subprocess.run(['cp', '-r', W, r], check=True); f = r / K / 'engine/papercut/rig.py'; s = f.read_text(); assert s.count("'METAL'") == 2
    f.write_text(s.replace("'METAL'", "'CUDA'").replace("c.device = 'GPU'", "c.device = 'GPU'; c.denoising_use_gpu = True").replace("    r.use_persistent_data = True", "    print('USING', [d.name for d in p.devices if d.use], flush=True)\n    if not any(d.use for d in p.devices): print('Error: no GPU', flush=True); os._exit(3)\n    r.use_persistent_data = True"))
    os.makedirs('/tmp/o', exist_ok=True); log = []; ps = [subprocess.Popen([f'/opt/{BL}/blender', '-b', '--factory-startup', '-P', str(r / 'style-test/channel-brand/brand.py'), '--', '/tmp/o', *j.split()], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for j in jobs]
    def read(p):
        for l in p.stdout:
            if l.startswith('DONE') and (video or 'banner_' in l): print(l.strip(), round(time.time() - t0), 's', flush=True)
            if l.startswith('USING') or 'rror' in l or 'Traceback' in l or 'brand.py", line' in l or 'annot' in l: log.append(l.strip()); print(l.strip(), flush=True)
    hs = [threading.Thread(target=read, args=(p,)) for p in ps]; [h.start() for h in hs]
    while any(h.is_alive() for h in hs) and time.time() - t0 < limit: time.sleep(1)
    late = [p.kill() for p in ps if p.poll() is None]; [h.join(5) for h in hs]; files = {}
    if video:      # a long full-size run comes home as one nearly untouched film, not hundreds of pictures
        ps_ = sorted(x for x in os.listdir('/tmp/o') if x.startswith('anim')); print(len(ps_), 'pictures in the film', flush=True); first = int(ps_[0][-8:-4])
        assert [int(x[-8:-4]) for x in ps_] == list(range(first, first + len(ps_))), 'a picture is missing'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(video), '-start_number', str(first), '-i', f'/tmp/o/{ps_[0][:-8]}%04d.png', '-c:v', 'libx264', '-crf', '8', '-preset', 'slow', '-pix_fmt', 'yuv444p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', f'/tmp/o/part_{first:04d}.mp4'], check=True); [os.remove(f'/tmp/o/{x}') for x in ps_]
    for n in sorted(os.listdir('/tmp/o')):
        if n.startswith('anim'):      # loop pictures travel as small JPGs, stills untouched
            try: b = io.BytesIO(); Image.open(f'/tmp/o/{n}').convert('RGB').save(b, 'JPEG', quality=95, subsampling=0); files[n[:-4] + '.jpg'] = b.getvalue()
            except OSError: pass
        else: files[n] = open(f'/tmp/o/{n}', 'rb').read()
    return files, dict(seconds=round(time.time() - t0), stopped_early=len(late), log=log[:12])

@app.local_entrypoint()
def main(out: str, limit: int, jobs: str, video: int = 0):
    files, rep = draw.remote(jobs.split('|'), limit, video); os.makedirs(out, exist_ok=True); [open(f'{out}/{n}', 'wb').write(b) for n, b in files.items()]; print(len(files), 'pictures', rep, f"about ${rep['seconds'] * .00068:.2f}")
