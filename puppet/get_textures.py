"""Downloads the two Poly Haven cotton scans (CC0) and checks their published checksums."""
import hashlib, json, os, urllib.request
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'generic-client/1.0'})).read()
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/textures')
for a in ('cotton_jersey', 'stretch_poplin'):
    f = json.loads(get(f'https://api.polyhaven.com/files/{a}'))
    for m, short in (('Diffuse', 'diff'), ('nor_gl', 'nor'), ('Rough', 'rough'), ('Displacement', 'disp')):
        e = f[m]['2k'].get('jpg') or f[m]['2k']['png']; out = f'{a}_{short}.' + e['url'].rsplit('.', 1)[1]
        d = get(e['url']); assert hashlib.md5(d).hexdigest() == e['md5'], out
        open(out, 'wb').write(d); print(out, len(d) // 1024, 'KB', 'checksum ok')
