"""One-time source edit (9 Dec 2026): put the picture galleries from tools/images_1209.py into the data/ bodies
(profiles and data pages), since the central renderer ignores EXTRA() for data pages.
Idempotent: a <!--gallery-1209--> marker is written; images already on the page are skipped.
Run, then python3 tools/build_pages.py."""
import os, re, builtins
g = {"__builtins__": builtins}
exec(open("tools/images.py").read().split("PAGE_FIGS = {")[0], g)
src = open("tools/images_1209.py").read()
exec(src.split("_NEW = {")[0], g)
NEW = eval("{" + src.split("_NEW = {")[1].split("\n}\n")[0] + "}")
FIG, IMAGES = g["FIG"], g["IMAGES"]
done = []
for path, files in NEW.items():
    if path.startswith("profiles/"): f = "data/profiles/" + path[9:]
    else: f = "data/pages/" + path
    if not os.path.exists(f): continue
    t = open(f).read()
    if "<!--gallery-1209-->" in t: continue
    files = [x for x in files if x not in t and f"assets/images/{x}" not in t]
    if not files: continue
    figs = "".join(FIG(x) for x in files)
    if path.startswith("profiles/"):
        block = ('<!--gallery-1209--><section id="pictures"><h2>Pictures</h2>'
                 f'<div class="figs">{figs}</div></section>')
        t = t.rstrip("\n") + "\n" + block + "\n"
    else:
        m = re.search(r'(<section id="images"[^>]*>.*?<div class="figs">)(.*?)(</div></section>)', t, re.S)
        if m:
            t = t[:m.end(2)] + "<!--gallery-1209-->" + figs + t[m.end(2):]
            open(f, "w").write(t); done.append((path, len(files))); continue
        block = f'<!--gallery-1209--><section id="images" class="gallery"><h2>Illustrations</h2><div class="figs">{figs}</div></section>\n'
        m = re.search(r'<section id="sources"', t)
        t = (t[:m.start()] + block + t[m.start():]) if m else (t.rstrip("\n") + "\n" + block)
    open(f, "w").write(t); done.append((path, len(files)))
print(done)
