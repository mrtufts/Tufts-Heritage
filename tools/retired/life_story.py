"""Rewritten Life stories (data/life/<slug>.html).
A file there replaces the page's Summary and the opening Biography text with one merged account.
Inside it, <!--B:n--> re-inserts the n-th original non-prose block (figure, quotation, citation line,
flag box, table) from the generated Biography, so photos and quoted sources are never retyped.
Revolutionary-War icons on profile links are restored automatically.
  python3 tools/life_story.py extract <slug>...   -> /workspace/profile-format/life-work/<slug>.txt"""
import os, re, sys
from bs4 import BeautifulSoup

LIFE_DIR = "data/life"

def _is_prose(el):
    return getattr(el, "name", None) == "p" and not (el.get("class") or []) and not el.find(["img", "figure"], recursive=True) \
        or (getattr(el, "name", None) == "p" and el.find("img", class_="rw-icon") and not el.find("img", class_=lambda c: c != "rw-icon"))

def blocks(bio):
    """Original Biography split into prose paragraphs and kept blocks."""
    out = []
    for el in bio.contents:
        if not getattr(el, "name", None):
            if str(el).strip(): out.append(("p", el))
            continue
        if el.name == "section":            # e.g. story-brief wrapper: walk inside
            for x in el.contents:
                if getattr(x, "name", None): out.append(("p" if _is_prose(x) else "b", x))
            continue
        out.append(("p" if _is_prose(el) else "b", el))
    return out

def strip_icons(html):
    return re.sub(r"<img[^>]*class=\"rw-icon\"[^>]*/?>", "", html)

def apply(slug, summary_secs, bio, new_tag_soup):
    """Called by profile_format: returns True if a rewrite was applied."""
    path = os.path.join(LIFE_DIR, slug + ".html")
    if not os.path.exists(path) or bio is None:
        return False
    icons = {}
    for a in bio.find_all("a") + [a for s in summary_secs for a in s.find_all("a")]:
        im = a.find("img", class_="rw-icon")
        if im and a.get("href"): icons[a["href"]] = str(im)
    kept = [el for k, el in blocks(bio) if k == "b"]
    src = open(path).read()
    def sub(m):
        n = int(m.group(1)); return str(kept[n]) if n < len(kept) else ""
    used = {int(x) for x in re.findall(r"<!--B:(\d+)-->", src)}
    html = re.sub(r"<!--B:(\d+)-->", sub, src)
    html += "".join(str(el) for n, el in enumerate(kept) if n not in used)   # never drop a block
    frag = BeautifulSoup(html, "html.parser")
    for a in frag.find_all("a"):
        if a.get("href") in icons and not a.find("img"):
            a.append(BeautifulSoup(icons[a["href"]], "html.parser"))
    bio.clear()
    for c in list(frag.contents): bio.append(c)
    for s in summary_secs: s.decompose()
    return True

def extract(slug):
    h = open(f"profiles/{slug}.html").read()
    if os.path.exists(f"/workspace/profile-format/stage1-profiles/{slug}.html"):
        h = open(f"/workspace/profile-format/stage1-profiles/{slug}.html").read()
    m = BeautifulSoup(h[h.find("<main>"):h.find("</main>")], "html.parser")
    s, bio = m.find(id="summary"), m.find(id="biography")
    lines = [f"=== {slug}", "--- SUMMARY"]
    for p in (s.find_all("p") if s else []):
        if "narrative-source" in (p.get("class") or []): continue
        lines.append(strip_icons(p.decode_contents()))
    lines.append("--- BIOGRAPHY")
    n = 0
    for k, el in blocks(bio) if bio else []:
        if k == "p":
            lines.append(strip_icons(el.decode_contents() if hasattr(el, "decode_contents") else str(el)))
        else:
            t = re.sub(r"\s+", " ", el.get_text(" "))[:90]
            lines.append(f"<!--B:{n}--> [{el.name}.{'.'.join(el.get('class') or [])}] {t}"); n += 1
    return "\n".join(lines) + "\n"

if __name__ == "__main__" and sys.argv[1] == "extract":
    for slug in sys.argv[2:]:
        open(f"/workspace/profile-format/life-work/{slug}.txt", "w").write(extract(slug))
