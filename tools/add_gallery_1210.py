"""One-time source edit (10 Dec 2026): put the picture galleries from tools/images_1210.py into the data/ bodies
(profiles and data pages), as tools/add_gallery_to_data.py did for tools/images_1209.py.
Idempotent: a <!--gallery-1210--> marker is written; images already on the page are skipped.
Run, then python3 tools/build_pages.py."""
import os, re, builtins
g = {"__builtins__": builtins}
exec(open("tools/images.py").read(), g)   # whole registry: IMAGES from every images*.py / media_crossing.py
src = open("tools/images_1210.py").read()
head, rest = src.split("_NEW = {", 1)
NEW = eval("{" + rest.split("\n}\nfor _k")[0] + "\n}", g)
FIG, IMAGES = g["FIG"], g["IMAGES"]
done, missing = [], []
for path, files in NEW.items():
    for x in files:
        if x not in IMAGES: missing.append((path, x))
        elif not os.path.exists("assets/images/" + x): missing.append((path, "file " + x))
    f = ("data/profiles/" + path[9:]) if path.startswith("profiles/") else ("data/pages/" + path)
    if not os.path.exists(f): missing.append((path, "no data file")); continue
    t = open(f).read()
    if "<!--gallery-1210-->" in t: continue
    files = [x for x in files if x in IMAGES and x not in t and f"assets/images/{x}" not in t]
    if not files: continue
    figs = "".join(FIG(x) for x in files)
    if path.startswith("profiles/"):
        block = ('<!--gallery-1210--><section id="pictures"><h2>Pictures</h2>'
                 f'<div class="figs">{figs}</div></section>')
        t = t.rstrip("\n") + "\n" + block + "\n"
    else:
        block = f'<!--gallery-1210--><section id="images" class="gallery"><h2>Illustrations</h2><div class="figs">{figs}</div></section>\n'
        m = re.search(r'<p class="to-top">', t)
        t = (t[:m.start()] + block + t[m.start():]) if m else (t.rstrip("\n") + "\n" + block)
    open(f, "w").write(t); done.append((path, len(files)))
print(len(done), "pages edited"); print("missing:", missing)
