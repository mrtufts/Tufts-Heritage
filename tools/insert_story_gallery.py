"""Stories whose built HTML is also their source (no data/pages copy) get their gallery inserted here.
Idempotent. Run after build_pages.py:  python3 tools/insert_story_gallery.py"""
import re, builtins
g = {"__builtins__": builtins}
exec(open("tools/images.py").read().split("PAGE_FIGS = {")[0], g)   # IMAGES, FIG, GALLERY (no build side effects)
exec(open("tools/images_1209.py").read().split("_NEW = {")[0], g)
NEW = eval("{" + open("tools/images_1209.py").read().split("_NEW = {")[1].split("\n}\n")[0] + "}")
for path in ["stories/breymans-redoubt-1777.html"]:
    h = open(path).read()
    if 'id="images"' in h: continue
    files = NEW[path]
    gal = g["GALLERY"]("Illustrations", files).replace("{P}", "../")
    i = h.find('<section id="sources"')
    if i < 0: i = h.rfind("</main>")
    h = h[:i] + gal + "\n" + h[i:]
    open(path, "w").write(h); print("gallery inserted:", path)
