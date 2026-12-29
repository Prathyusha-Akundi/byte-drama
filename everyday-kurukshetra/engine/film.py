"""Makes one episode. Run from the project folder with .venv active:
  python engine/film.py voice  episodes/NN-name            cuts the recorded voices to the timeline, with rule checks
  python engine/film.py stills episodes/NN-name [seconds]  stills.jpg (default 0, .5, 1, 2, then every 2s)
  python engine/film.py render episodes/NN-name            final.mp4, always from scratch
  python engine/film.py thumb  episodes/NN-name            thumbnail.jpg
  python engine/film.py previs episodes/NN-name            previs.mp4: small and rough, with sound (papercut only)
"""
import base64, contextlib, functools, http.server, json, runpy, subprocess, sys, threading
from pathlib import Path
from types import SimpleNamespace
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, features
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
SAFE = (48, 288, 888, 1248)      # rule 15: left, top, right, bottom
MID = (SAFE[0] + SAFE[2]) // 2
CREAM, ORANGE, GOLD = "fff4e0", "ffb04a", "ffd592"
LEAD = .15       # silence before the first word
SHOT_END = .75   # a shot ends this far into the pause after its last line


# made before shorts_rules.md, so its checks skip them
FINISHED = {"02-dont-hit-send", "03-you-dont-mind", "04-just-2-minutes", "04-just-2-minutes-papercut", "garam-garam"}


def caption_parts(caption):
    return caption if isinstance(caption, list) else [caption]


def check(script, t, dur):
    """Numbers are sections of shorts_rules.md. Returns a list of problems, without the ones the script has WAIVED."""
    bad, lines = [], script["LINES"]
    if dur > 58: bad.append(f"shorts 2.1: {dur:.1f}s is over 58s")
    elif not 40 <= dur <= 50: print(f"note: {dur:.1f}s is outside the 40-50s target")
    if not any(caption_parts(lines[0][5])): bad.append("shorts 1.3: no caption in frame 1")
    first = next(l for l in lines if l[3])
    if t[first[1]].a > .3: bad.append("shorts 1.3: the voice starts after 0.3s")
    if len(first[2].split()) > 8: bad.append("shorts 1.4: the first line is over 8 words")
    if len(script["SANSKRIT"]) != 1 or len(script["SANSKRIT"][0].split()) != 1: bad.append("shorts 4.1: show one Sanskrit word")
    verse = [t[l[1]] for l in lines if l[0] == "verse"]
    if verse and verse[-1].b - verse[0].a > 5: bad.append(f"shorts 4.2: the verse stays {verse[-1].b - verse[0].a:.1f}s, over 5s")
    key = [l[1] for l in script["LINES"] if l[0] == "verse" and any("*" in p for p in caption_parts(l[5]))]
    if not key: bad.append("rule 4: no highlighted phrase in the verse")
    for _, name, _, _, _, caption in script["LINES"]:
        for part in caption_parts(caption):
            if part.count("\n") > 1 or len(part.split()) > 5: bad.append(f"shorts 5.2: caption too long in '{name}'")
    return [b for b in bad if not b.startswith(script.get("WAIVED", ()))]


def recording(path):
    """A voice file as 48 kHz mono, levelled so different speakers match."""
    raw = subprocess.run([*"ffmpeg -v error -i".split(), path, *"-ac 1 -ar 48000 -f f32le -".split()], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, "f4")
    return a * .1 / np.sqrt(np.mean(a[np.abs(a) > .02] ** 2))


def voice(ep):
    """Cuts the recorded lines out of the episode's mp3 files and lays them on the timeline."""
    import soundfile as sf
    script = runpy.run_path(ep / "script.py")
    lines = script["LINES"]
    names = [l[1] for l in lines]
    assert len(set(names)) == len(names), "two lines share a name"
    files = {f: recording(ep / f"{f}.mp3") for f in {l[3][0] for l in lines if l[3]}}
    rate, now, t, shots = 48000, LEAD, {}, []
    out = [np.zeros(int(LEAD * rate), "f4")]
    for shot, name, _, clip, pause, _ in lines:
        a = np.zeros(0, "f4")  # an acted moment without speech has no clip
        if clip:
            assert clip[2] * rate <= len(files[clip[0]]), f"the clip for '{name}' runs past the end of {clip[0]}.mp3"
            a = files[clip[0]][int(clip[1] * rate):int(clip[2] * rate)]
            assert np.sqrt(np.mean(a ** 2)) > .04, f"'{name}' is too quiet to hear over the music: record it again"
            a = a * (.1 / np.sqrt(np.mean(a ** 2))) ** script.get("EVEN", 0)  # EVEN 0..1 brings quiet and loud lines together
            a = a * np.minimum(1, np.minimum(np.arange(len(a)), np.arange(len(a))[::-1]) / 480)
        t[name] = SimpleNamespace(a=now, b=now + len(a) / rate)
        out += [a.astype("f4"), np.zeros(int(pause * rate), "f4")]
        if not shots or shots[-1]["name"] != shot:
            shots.append(dict(name=shot, a=shots[-1]["b"] if shots else 0))
        now = t[name].b + int(pause * rate) / rate
        shots[-1]["b"] = t[name].b + SHOT_END * pause if clip else now
    shots[-1]["b"] = now
    beats = script["beats"](t)
    data = dict(lines={n: vars(x) for n, x in t.items()}, shots=shots, beats=beats,
                silences=script["silences"](t, beats), thoughts=script.get("THOUGHTS", {}), dur=now, source=(ep / "script.py").read_text())
    sf.write(ep / "vo.wav", np.concatenate(out), rate)
    (ep / "t.json").write_text(json.dumps(data, indent=1))
    for shot, name, text, *_ in lines: print(f"{t[name].a:6.2f} {t[name].b:6.2f}  {shot:6} {text}")
    print("words", sum(len(l[2].split()) for l in lines), " seconds", round(now, 1))
    print("shots", [(s["name"], round(s["a"], 1)) for s in shots])
    print("silences", [(round(a, 2), round(b, 2)) for a, b in data["silences"]])
    bad = [] if ep.name in FINISHED else check(script, t, now)
    if bad: sys.exit("\n".join(bad))


# ---------- text
def ss(a, b, x):
    x = min(1, max(0, (x - a) / (b - a)))
    return x * x * (3 - 2 * x)


def paint(mask, colour):
    return (mask[..., None] * (np.array([int(colour[i:i + 2], 16) for i in (0, 2, 4)], "f4") / 255)).astype("u1")


def text(lines, font, size, baseline, gap, colours=(CREAM, ORANGE), lang=None):
    """Centred lines with a soft shadow; *words* take the second colour. Fails outside the safe area."""
    f = ImageFont.truetype(str(ROOT / "assets/fonts" / font), size)
    masks = [Image.new("L", (W, H)) for _ in colours]
    pens = [ImageDraw.Draw(m) for m in masks]
    for i, line in enumerate(lines):
        parts = line.split("*")
        x = MID - sum(f.getlength(p, language=lang) for p in parts) / 2
        for j, p in enumerate(parts):
            pens[j % 2].text((x, baseline + i * gap), p, font=f, fill=255, anchor="ls", language=lang)
            x += f.getlength(p, language=lang)
    plain, bright = map(np.array, masks)
    ink = cv2.max(plain, bright)
    x, y, w, h = cv2.boundingRect(ink)
    box = (x, y, x + w, y + h)
    assert SAFE[0] <= x and SAFE[1] <= y and box[2] <= SAFE[2] and box[3] <= SAFE[3], f"rule 15: {lines} is outside the safe area: {box}"
    top, bottom = max(0, y - 60), y + h + 60
    shadow = cv2.convertScaleAbs(cv2.GaussianBlur(cv2.dilate(ink, np.ones((11, 11))), (0, 0), 12), alpha=.9)
    return SimpleNamespace(box=box, top=top, rgb=cv2.add(paint(plain, colours[0]), paint(bright, colours[1]))[top:bottom], cover=cv2.max(ink, shadow)[top:bottom])


def overlays(script, d):
    """Every piece of on-screen text, with .a and .b times."""
    out, t, dur = [], {n: SimpleNamespace(**x) for n, x in d["lines"].items()}, d["dur"]
    def show(a, b, *args, **kw):
        o = text(*args, **kw)
        o.a, o.b = a, b
        for p in out:  # rule 14, for text on text
            if p.a < b and a < p.b and max(p.box[0], o.box[0]) < min(p.box[2], o.box[2]) and max(p.box[1], o.box[1]) < min(p.box[3], o.box[3]):
                raise AssertionError(f"rule 14: {args[0]} overlaps other text")
        out.append(o)
    def caption(a, b, part):
        lines = part.split("\n")
        show(a, b, lines, "cg700.ttf", 84, 1212 - 92 * (len(lines) - 1), 92)

    names = [l[1] for l in script["LINES"]]
    for i, (_, name, _, _, _, cap) in enumerate(script["LINES"]):
        parts, a = caption_parts(cap), t[name].a if i else 0
        end = min(t[names[i + 1]].a, t[name].b + .5) if i + 1 < len(names) else dur
        speech, total = t[name].b - t[name].a, sum(map(len, parts))
        for j, part in enumerate(parts):  # parts share the line's time by length
            b = end if j == len(parts) - 1 else t[name].a + speech * sum(map(len, parts[:j + 1])) / total
            caption(a, b, part)
            a = b
    verse = [t[l[1]] for l in script["LINES"] if l[0] == "verse"]
    if len(script["SANSKRIT"]) == 1:  # only the key word, large
        show(verse[0].a + .2, verse[-1].b + .1, script["SANSKRIT"], "tiro.ttf", 150, 430, 0, colours=(GOLD, ORANGE), lang="sa")
        roman = script.get("ROMAN")  # the same word in English letters
        if roman: show(verse[0].a + .2, verse[-1].b + .1, [roman], "cg700.ttf", 76, 524, 0, colours=(GOLD, ORANGE))
        if "GLOSS" in script: show(verse[0].a + .5, verse[-1].b + .1, [script["GLOSS"]], "cg600.ttf", 54 if roman else 64, 592 if roman else 530, 0)
        if not script["finished"]: show(verse[0].a + .5, verse[-1].b + .1, [f"Bhagavad Gita {script['REF']}"], "cg600.ttf", 40, 656 if roman else 594, 0)
    else:
        a, b = verse[1].a, verse[-1].b + .4  # after the spoken lead-in
        show(a, b, [f"BHAGAVAD GITA  {script['REF']}"], "cg600.ttf", 40, 330, 0)
        for i, line in enumerate(script["SANSKRIT"]):
            show(a + .3 + i * .4, b, [line], "tiro.ttf", 60, 408 + i * 86, 0, colours=(GOLD, ORANGE), lang="sa")
    show(t[names[-1]].b + .1, dur, ["A modern reflection, inspired by", f"Bhagavad Gita {script['REF']}"], "cg600.ttf", 44, 336, 54)
    return out


# ---------- picture
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def style(ep): return runpy.run_path(ep / "script.py").get("STYLE")


BLENDER = "/Applications/Blender.app/Contents/MacOS/Blender"
def blender(ep, out, size, samples, *what):
    with open(out / "log.txt", "w") as log:
        if subprocess.run([BLENDER, *"-b --factory-startup --python-exit-code 1 -P".split(), ROOT / "engine/papercut/play.py", "--", ep, str(size), str(samples), out, *what], stdout=log, stderr=subprocess.STDOUT).returncode: sys.exit(f"Blender failed: see {out}/log.txt")


def poses(ep, out, size, samples, wanted, fresh=True):
    """papercut: Blender draws the poses, 12 a second, as pictures in the folder out. One Blender at a time: several at once
    fight over the graphics chip and leave blank pictures. Blank ones are drawn again; fresh=False draws only those."""
    out.mkdir(exist_ok=True)
    blank = lambda n: not (f := out / f"{n:04d}.png").exists() or cv2.imread(str(f), 0).std() < 3
    if fresh:
        for f in out.glob("*.png"): f.unlink()
    for _ in range(3):
        left = [str(n) for n in sorted(wanted) if blank(n)]
        if not left: return
        print(len(left), "pictures to draw", flush=True)
        blender(ep, out, size, samples, *left)
    if any(map(blank, wanted)): sys.exit(f"blank pictures in {out}")


def is_anime(ep): return style(ep) == "indian_anime"


def open_page(p, ep):
    """Loads the episode in Chromium. Returns js(call); any JavaScript error stops the run."""
    root, page_file = (ROOT.parent, "anime.html") if is_anime(ep) else (ROOT, "page.html")  # indian_anime draws with ../style-test
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=root))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    gl = ["--use-angle=metal"] if sys.platform == "darwin" else ["--use-angle=swiftshader", "--enable-unsafe-swiftshader"]
    page = p.chromium.launch(args=[*gl, "--ignore-gpu-blocklist"]).new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" and "favicon" not in m.location.get("url", "") else None)
    page.goto(f"http://127.0.0.1:{srv.server_port}/{(ROOT / "engine" / page_file).relative_to(root)}?ep=/{ep.relative_to(root)}")
    try: page.wait_for_function("window.ready", timeout=30000)
    except Exception as e: sys.exit("\n".join(errors) or str(e))
    def js(call):
        result = page.evaluate(call)
        if errors: sys.exit("\n".join(errors))
        return result
    return js


def grab(js, call):
    im = cv2.imdecode(np.frombuffer(base64.b64decode(js(call).split(",")[1]), "u1"), 1)[..., ::-1]
    if js("!!window.ownGlow"): return im.copy()  # indian_anime adds its own glow
    small = cv2.subtract(cv2.resize(im, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (150, 150, 150, 0))
    bloom = cv2.add(cv2.GaussianBlur(small, (0, 0), 4), cv2.GaussianBlur(small, (0, 0), 14))
    return cv2.add(im, cv2.resize(cv2.convertScaleAbs(bloom, alpha=.32), im.shape[1::-1]))


def frames(js, script, d, paper=None):
    """Returns frame(n): the finished picture, with vignette, text, grain and end fade. paper = the folder of papercut poses."""
    texts, dur = overlays(script, d), d["dur"]
    grain = np.random.default_rng(5).integers(0, 7, (6, H, W, 1), "u1").repeat(3, 3)
    y, x = np.mgrid[0:H, 0:W]
    vignette = np.clip(255 * (1 - .3 * (((x - W / 2) / (W * .78)) ** 2 + ((y - H / 2) / (H * .7)) ** 2) ** 1.5), 0, 255).astype("u1")[..., None].repeat(3, 2)
    def frame(n):
        t = n / FPS
        if paper: im = cv2.resize(cv2.imread(str(paper / f"{n // 2:04d}.png")), (W, H), interpolation=cv2.INTER_CUBIC)[..., ::-1].copy()
        else: im = cv2.multiply(grab(js, f"draw({t})"), vignette, scale=1 / 255)
        for o in texts:
            k = (ss(o.a, o.a + .12, t) if o.a else 1) * (t < o.b)  # text at 0s is fully visible on frame 1
            if k:
                band = slice(o.top, o.top + len(o.cover))
                keep = 255 - cv2.convertScaleAbs(o.cover, alpha=k)
                im[band] = cv2.add(cv2.multiply(im[band], keep[..., None].repeat(3, 2), scale=1 / 255), cv2.convertScaleAbs(o.rgb, alpha=k))
        if not paper: im = cv2.add(im, grain[n % 6])  # paper has its own
        return cv2.convertScaleAbs(im, alpha=min(1, (dur - t) / .4))
    return frame


def load(ep):
    assert features.check("raqm"), "Sanskrit letters would join wrongly: activate .venv, or rerun setup.sh"
    d = json.loads((ep / "t.json").read_text())
    assert d["source"] == (ep / "script.py").read_text(), "script.py changed: run voice again first"
    return {**runpy.run_path(ep / "script.py"), "finished": ep.name in FINISHED}, d


@contextlib.contextmanager
def picture(ep, script, d, folder="poses"):
    if style(ep) == "papercut": yield frames(None, script, d, ep / folder)
    else:
        with sync_playwright() as p: yield frames(open_page(p, ep), script, d)


def stills(ep, *seconds):
    script, d = load(ep)
    times = [float(s) for s in seconds] or [0, .5, 1, *range(2, int(d["dur"]), 2)]
    if style(ep) == "papercut": poses(ep, ep / "poses", .5, 48, {int(t * FPS) // 2 for t in times})
    with picture(ep, script, d) as frame:
        shots = [cv2.resize(frame(int(t * FPS)), (432, 768), interpolation=cv2.INTER_AREA) for t in times]
    shots += [np.zeros_like(shots[0])] * (-len(shots) % 5)
    sheet = np.vstack([np.hstack(shots[i:i + 5]) for i in range(0, len(shots), 5)])
    Image.fromarray(sheet).save(ep / "stills.jpg", quality=90)
    print("stills at", times)


def half(ep, i, folder="poses"):
    """Renders the first or second half of the picture; render() runs both at once."""
    script, d = load(ep)
    total = round(d["dur"] * FPS); middle = total // 2
    cmd = f"ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
    with picture(ep, script, d, folder) as frame:
        enc = subprocess.Popen([*cmd.split(), ep / f"half{i}.mp4"], stdin=subprocess.PIPE)
        for n in range(middle) if i == "0" else range(middle, total): enc.stdin.write(frame(n).tobytes())
        enc.stdin.close()
        assert enc.wait() == 0, "ffmpeg failed"


def render(ep, folder="poses", film="final.mp4", size=1, samples=192, fresh=True):
    import sound
    voice(ep)  # so the audio can never be older than the script
    sound.mix(ep, load(ep)[1], runpy.run_path(ep / "sound.py")["score"])
    if style(ep) == "papercut": poses(ep, ep / folder, size, samples, range(int(load(ep)[1]["dur"] * FPS) // 2 + 1), fresh)
    jobs = [subprocess.Popen([sys.executable, __file__, "half", ep, i, folder]) for i in "01"]
    if any([j.wait() for j in jobs]): sys.exit("render failed")
    (ep / "halves.txt").write_text("file half0.mp4\nfile half1.mp4\n")
    subprocess.run([*"ffmpeg -y -v error -f concat -i halves.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -shortest -movflags +faststart".split(), film], cwd=ep, check=True)
    print("wrote", ep / film)


def previs(ep): render(ep, "previs", "previs.mp4", .45, 24)


def thumb(ep):
    """2160x3840, from thumb() in scene.js and THUMB in script.py: (words, top, size, colour) per line."""
    script, _ = load(ep)
    if style(ep) == "papercut":
        (ep / "poses").mkdir(exist_ok=True); blender(ep, ep / "poses", 2, 128, "thumb"); im = Image.open(ep / "poses/thumb.png").convert("RGB")
    else:
        with sync_playwright() as p: im = Image.fromarray(grab(open_page(p, ep), "thumb()"))
    for words, top, size, colour in script["THUMB"]:
        f = ImageFont.truetype(str(ROOT / "assets/fonts/anton.ttf"), size)
        at, look = (im.width // 2, top), dict(font=f, anchor="mt", stroke_width=16)
        assert f.getlength(words) < im.width - 120, f"thumbnail text too wide: {words}"
        shade = Image.new("L", im.size); ImageDraw.Draw(shade).text((at[0] + 10, at[1] + 18), words, fill=230, **look)
        im.paste((0, 0, 0), mask=shade.filter(ImageFilter.GaussianBlur(14)))
        ImageDraw.Draw(im).text(at, words, fill=colour, stroke_fill="#0c0618", **look)
    im.save(ep / "thumbnail.jpg", quality=93)


if __name__ == "__main__":
    command, ep, *rest = sys.argv[1:]
    if style(Path(ep).resolve()) == "papercut": FPS = 24
    dict(voice=voice, stills=stills, render=render, half=half, thumb=thumb, previs=previs)[command](Path(ep).resolve(), *rest)
