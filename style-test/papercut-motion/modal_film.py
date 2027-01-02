"""The Hand, final render on Modal. Deployed, so it runs by itself: nothing on the Mac needs to stay open.
modal deploy modal_film.py;  python modal_film.py start OUT LIMIT jobs.json   starts it and prints its id;  python modal_film.py look OUT   says how far it is
Every container stops after its time limit (seconds), so the cost can't run away. Pictures already drawn are kept and skipped."""
import json, os, subprocess, sys, threading, time
from pathlib import Path
import modal
HERE = Path(__file__).resolve().parent; BL = 'blender-5.3.1-linux-x64'; W = '/w'; T = 'style-test/papercut-motion'; K = 'everyday-kurukshetra/'
image = (modal.Image.debian_slim().apt_install('curl', 'xz-utils', 'libxi6', 'libxxf86vm1', 'libxfixes3', 'libxrender1', 'libgl1', 'libegl1', 'libxkbcommon0', 'libsm6', 'libice6', 'libgomp1', 'libx11-6')
    .run_commands(f'curl -sfL https://download.blender.org/release/Blender5.3/{BL}.tar.xz | tar xJ -C /opt').env({'NVIDIA_DRIVER_CAPABILITIES': 'all'}).apt_install('ffmpeg').pip_install('numpy', 'pillow'))
if modal.is_local():
    ROOT = HERE.parents[1]; S = Path(os.environ.get('PLAN', HERE / 'plan.json'))
    image = (image.add_local_dir(ROOT / K / 'assets/papercut', f'{W}/{K}assets/papercut', ignore=['previews/**', '**/*.blend1']).add_local_dir(ROOT / K / 'assets/fonts', f'{W}/{K}assets/fonts')
        .add_local_dir(ROOT / K / 'engine/papercut', f'{W}/{K}engine/papercut', ignore=['**/__pycache__/**']).add_local_file(ROOT / 'style-test/origami/paper.py', f'{W}/style-test/origami/paper.py')
        .add_local_dir(HERE, f'{W}/{T}', ignore=['**/__pycache__/**', 'out/**', '*before*', '*_v10.py', 'crowd/**', '*.fbx', '**/*.blend1', 'modal_film.py'])
        .add_local_file(ROOT / K / 'episodes/the-hand/previs_v11.mp4', f'{W}/sound.mp4'))
app = modal.App('the-hand-film'); vol = modal.Volume.from_name('the-hand-film', create_if_missing=True)

@app.function(image=image, gpu='L40S', cpu=(4, 6), memory=12288, timeout=1500, max_containers=4, retries=0, volumes={'/out': vol})
def draw(spans, out, samples, limit):
    """One Blender for each list of frames in spans, all on the same GPU."""
    t0 = time.time(); r = Path('/tmp/w'); subprocess.run(['rm', '-rf', r]); subprocess.run(['cp', '-r', W, r], check=True); f = r / K / 'engine/papercut/rig.py'; s = f.read_text(); assert s.count("'METAL'") == 2
    f.write_text(s.replace("'METAL'", "'CUDA'").replace("c.device = 'GPU'", "c.device = 'GPU'; c.denoising_use_gpu = True").replace("    r.use_persistent_data = True", "    print('USING', [d.name for d in p.devices if d.use], flush=True)\n    if not any(d.use for d in p.devices): print('Error: no GPU', flush=True); os._exit(3)\n    r.use_persistent_data = True"))      # this copy only
    os.makedirs(f'/out/{out}', exist_ok=True); ps = [subprocess.Popen([f'/opt/{BL}/blender', '-b', '--factory-startup', '-P', str(r / T / 'film.py'), '--', f'/out/{out}', str(samples), 'draw', *x], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for x in spans]; log = []
    def read(p):
        for l in p.stdout:
            if l.startswith(('TOOK', 'USING', 'DONE')) or 'rror' in l or 'Traceback' in l or 'annot' in l: log.append(l.strip())
    hs = [threading.Thread(target=read, args=(p,)) for p in ps]; [h.start() for h in hs]
    while any(h.is_alive() for h in hs) and time.time() - t0 < limit: time.sleep(1)
    late = [p.kill() for p in ps if p.poll() is None]; [h.join(5) for h in hs]; vol.commit(); return dict(seconds=round(time.time() - t0, 1), made=sum(l.startswith('TOOK') for l in log), stopped=len(late), bad=[l for l in log if not l.startswith(('TOOK', 'USING', 'DONE'))][:8], log=log if len(log) < 260 else log[:6] + log[-6:])

@app.function(image=image, cpu=8, memory=16384, timeout=900, retries=1, volumes={'/out': vol})
def finish(out):
    vol.reload(); r = subprocess.run(['python', 'finish_film.py', f'/out/{out}', 'plan.json', f'{W}/sound.mp4', f'/out/{out}_film'], cwd=f'{W}/{T}', capture_output=True, text=True); vol.commit(); return (r.stdout + r.stderr)[-1500:]

@app.function(image=image, cpu=.25, memory=512, timeout=7200, retries=0, volumes={'/out': vol})
def film(jobs, out, samples, limit):
    """Draws everything, then makes the film. Writes what happened to OUT_film/report.json."""
    t = time.time(); rep = dict(out=out, began=time.ctime(), containers=[])
    for r in draw.map(jobs, kwargs=dict(out=out, samples=samples, limit=limit), return_exceptions=True): rep['containers'].append({k: v for k, v in r.items() if k != 'log'} if isinstance(r, dict) else repr(r)[:400])
    vol.reload(); plan = {int(k): v for k, v in json.load(open(f'{W}/{T}/plan.json')).items()}; left = [n for n in plan for k in range(plan[n]) if not os.path.exists(f'/out/{out}/{n:04d}' + (f'_{k}' if k else '') + '.jpg')]; left = sorted(set(left)); rep['left after the first round'] = len(left)
    if left and sum(c.get('made', 0) > 20 for c in rep['containers'] if isinstance(c, dict)) >= 2:      # a second, short round for what is missing, on one GPU
        q = -(-len(left) // 3); again = [[f'{n}-{n}' for n in left[i:i + q]] for i in range(0, len(left), q)]
        try: rep['containers'].append({k: v for k, v in draw.remote(again, out, samples, 330).items() if k != 'log'})
        except Exception as e: rep['containers'].append(repr(e)[:400])
    rep['finish'] = finish.remote(out); rep['minutes'] = round((time.time() - t) / 60, 1); os.makedirs(f'/out/{out}_film', exist_ok=True); json.dump(rep, open(f'/out/{out}_film/report.json', 'w'), indent=1); vol.commit(); return rep

if __name__ == '__main__':
    what, out, *a = sys.argv[1:]
    if what == 'test': r = modal.Function.from_name('the-hand-film', 'draw').remote(json.load(open(a[1])), out, int(a[2]), int(a[0])); print(json.dumps(r, indent=0))
    if what == 'start': c = modal.Function.from_name('the-hand-film', 'film').spawn(json.load(open(a[1])), out, int(a[2]), int(a[0])); print('STARTED', c.object_id)
    if what == 'look':
        names = [e.path for e in vol.iterdir(f'/{out}')]; print(len([n for n in names if not n.endswith('.part.jpg')]), 'pictures drawn'); 
        try: print(b''.join(vol.read_file(f'{out}_film/report.json')).decode())
        except Exception as e: print('no report yet')
