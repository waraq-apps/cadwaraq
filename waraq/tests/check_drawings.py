"""CI: opens real and Arabic drawings with the built CLI, renders them and round-trips the Arabic text.
usage: check_drawings.py CADWaraq-cli.exe real-dir arabic-dir out-dir"""
import json, os, re, subprocess, sys
from PIL import Image

cli, real, arabic, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
failures = []

def run(*args):
    r = subprocess.run([cli, *args], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600)
    if r.returncode != 0:
        failures.append(f"{' '.join(args)}: exit {r.returncode}: {r.stderr[-800:]}")
    return r.stdout

def inked(png):
    im = Image.open(png).convert("RGB")
    colors = im.getcolors(im.width * im.height)
    return im.width * im.height - max(n for n, _ in colors)

def render(path, name):
    info = run("info", path, "--compact")
    print(f"== {name}\n{info[:700]}")
    png = os.path.join(out, name + ".png")
    run("convert", path, png)
    if os.path.exists(png):
        n = inked(png)
        print(f"{name}.png: {n} drawn pixels")
        if n < 500:
            failures.append(f"{name}: the rendered image is (nearly) blank")
    else:
        failures.append(f"{name}: no image written")

for f in sorted(os.listdir(real)):
    render(os.path.join(real, f), "real_" + f.replace(".", "_"))

def unescape(s):
    s = re.sub(r"\\U\+([0-9A-Fa-f]{4})", lambda m: chr(int(m.group(1), 16)), s)
    return s

def dxf_text(path):
    raw = open(path, "rb").read()
    try:
        s = raw.decode("utf-8")
    except UnicodeDecodeError:
        s = raw.decode("cp1256", "replace")
    # MTEXT longer than 250 characters is split over group 3 and group 1.
    s = s.replace("\r", "")
    s = re.sub(r"\n  3\n(.*)\n  1\n", r"\1", s)
    return unescape(s)

import make_arabic_dxf as src
wanted = src.LINES + src.MTEXT.split("\\P")
for f in sorted(os.listdir(arabic)):
    path = os.path.join(arabic, f)
    stem = f[:-4]
    render(path, stem)
    run("convert", path, os.path.join(out, stem + ".pdf"))
    dxf = os.path.join(out, stem + "_saved.dxf")
    run("convert", path, dxf)
    dwg = os.path.join(out, stem + "_saved.dwg")
    run("convert", path, dwg)
    back = os.path.join(out, stem + "_from_dwg.dxf")
    if os.path.exists(dwg):
        run("convert", dwg, back)
        render(dwg, stem + "_dwg")
    for p in (dxf, back):
        if not os.path.exists(p):
            failures.append(f"{os.path.basename(p)}: not written")
            continue
        text = dxf_text(p)
        lost = [w for w in wanted if w not in text]
        print(f"{os.path.basename(p)}: {len(wanted) - len(lost)}/{len(wanted)} Arabic strings intact")
        if lost:
            failures.append(f"{os.path.basename(p)}: lost {json.dumps(lost, ensure_ascii=False)}")

for f in failures:
    print("FAIL", f)
sys.exit(1 if failures else 0)
