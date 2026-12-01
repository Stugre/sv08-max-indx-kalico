"""Render each plate of a Bambu Studio 3mf as a labelled 3D image with a part count."""
import re, sys, json, os, collections
import numpy as np
import pyvista as pv
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
pv.OFF_SCREEN = True

def mat(t):
    v = [float(x) for x in t.split()]
    m = np.eye(4); m[:3, :3] = np.array(v[:9]).reshape(3, 3); m[:3, 3] = v[9:12]
    return m  # 3mf: row vectors -> p' = p @ M3 + t

def apply(m, pts):
    return pts @ m[:3, :3] + m[:3, 3]

root = open(f'{SRC}/3D/3dmodel.model').read()
settings = open(f'{SRC}/Metadata/model_settings.config').read()
ps = json.load(open(f'{SRC}/Metadata/project_settings.config'))
bw, bh = [float(x) for x in ps['printable_area'][2].split('x')]

names = dict(re.findall(r'<object id="(\d+)">\s*<metadata key="name" value="([^"]*)"', settings))
comps = {}
for oid, body in re.findall(r'<object id="(\d+)"[^>]*type="model">(.*?)</object>', root, re.S):
    comps[oid] = [(p, mat(t)) for p, t in re.findall(r'p:path="([^"]+)"[^>]*transform="([^"]+)"', body)]
items = {o: mat(t) for o, t in re.findall(r'<item objectid="(\d+)"[^>]*transform="([^"]+)"', root)}
plates = []
for pid, pname, body in re.findall(
        r'<plate>\s*<metadata key="plater_id" value="(\d+)"/>\s*<metadata key="plater_name" value="([^"]*)"(.*?)</plate>',
        settings, re.S):
    plates.append((int(pid), pname, re.findall(r'key="object_id" value="(\d+)"', body)))

meshcache = {}
def load(path):
    if path not in meshcache:
        s = open(SRC + path).read()
        v = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', s), float)
        f = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', s), int)
        meshcache[path] = (v, f)
    return meshcache[path]

def group(n):
    n = re.sub(r'\s+\d+$', '', n)
    return 'Rear PTFE holder (10 mm thread)' if n == 'Rear PTFE holder thread' else n

PALETTE = ['#e4572e', '#29335c', '#f3a712', '#669bbc', '#a8c686', '#8e5572',
           '#2a9d8f', '#e76f51', '#457b9d', '#c9ada7', '#6d597a', '#b56576']

summary = []
for i, (pid, pname, oids) in enumerate(plates):
    # Bambu places plate n in a grid, 20 % spacing between beds
    cols = int(np.ceil(np.sqrt(len(plates))))
    x0, y0 = (i % cols) * bw * 1.2, -(i // cols) * bh * 1.2
    pl = pv.Plotter(off_screen=True, window_size=(1600, 1200))
    pl.set_background('white')
    bed = pv.Box(bounds=(0, bw, 0, bh, -3, 0))
    pl.add_mesh(bed, color='#2b2d31')
    pl.add_mesh(pv.Plane(center=(bw / 2, bh / 2, 0.05), i_size=bw - 6, j_size=bh - 6), color='#3a3d42')
    counts = collections.OrderedDict()
    sigs = {}
    colours = {}
    for oid in oids:
        full = names.get(oid, f'object {oid}')
        sig = tuple(hash(load(pth)[0].round(3).tobytes()) for pth, _ in comps[oid])
        base = group(full)
        n = base if sigs.setdefault(base, sig) == sig else full
        if n == full and base in counts and base != full:   # first one was grouped under base, keep its own name
            pass
        counts[n] = counts.get(n, 0) + 1
        if n not in colours:
            colours[n] = PALETTE[len(colours) % len(PALETTE)]
        for path, cm in comps[oid]:
            v, f = load(path)
            pts = apply(items[oid], apply(cm, v)) - [x0, y0, 0]
            faces = np.hstack([np.full((len(f), 1), 3), f]).ravel()
            pl.add_mesh(pv.PolyData(pts, faces), color=colours[n], smooth_shading=False,
                        specular=0.25, ambient=0.25)
    pl.camera_position = [(bw * 0.5 + 260, -330, 430), (bw / 2, bh / 2, 0), (0, 0, 1)]
    pl.camera.zoom(0.92)
    pl.enable_shadows() if False else None
    img = pl.screenshot(return_img=True)
    pl.close()

    # caption panel
    im = Image.fromarray(img)
    W, H = im.size
    pane = 560
    canvas = Image.new('RGB', (W + pane, H), 'white')
    canvas.paste(im, (0, 0))
    d = ImageDraw.Draw(canvas)
    try:
        fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44)
        fr = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 30)
        fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 24)
    except OSError:
        fb = fr = fs = ImageFont.load_default()
    title = re.sub(r'^\d+\s*', '', pname)
    d.text((40, 30), f'Plate {pid}', font=fb, fill='#111')
    d.text((40, 88), title, font=fr, fill='#444')
    x, y = W + 10, 60
    d.text((x, y), 'Parts on this plate', font=fr, fill='#111'); y += 60
    total = 0
    for n, c in counts.items():
        d.rectangle([x, y + 6, x + 26, y + 32], fill=colours[n])
        d.text((x + 40, y), f'{c} ×', font=fr, fill='#111')
        # wrap long names
        words, line, lines = n.split(), '', []
        for w in words:
            if d.textlength(line + ' ' + w, font=fr) > pane - 130:
                lines.append(line); line = w
            else:
                line = (line + ' ' + w).strip()
        lines.append(line)
        for k, ln in enumerate(lines):
            d.text((x + 100, y + k * 36), ln, font=fr, fill='#111')
        y += 36 * len(lines) + 14
        total += c
    d.line([x, y + 4, x + pane - 40, y + 4], fill='#999', width=2)
    d.text((x, y + 16), f'{total} parts', font=fb, fill='#111')
    d.text((40, H - 50), 'SV08 Max INDX 4-tool set · Bambu Lab H3C bed 330 × 320 mm', font=fs, fill='#777')
    out = f'{OUT}/plate_{pid}.png'
    canvas.save(out, optimize=True)
    summary.append((pid, title, counts, total))
    print(out, total)

json.dump([(p, t, list(c.items()), n) for p, t, c, n in summary], open(f'{OUT}/summary.json', 'w'), indent=1)
