"""One-time migration (Nov 2026): store each page's finished <main> as data.
  python3 tools/freeze_pages.py profiles            -> data/profiles/<slug>.html (meta + sections)
  python3 tools/freeze_pages.py page <path.html>... -> data/pages/<path.html>
Media URLs are stored as relative paths ({P}assets/...), so ASSET_BASE_URL still decides where they load from."""
import re, sys, os, json
from bs4 import BeautifulSoup

def _asset_base():
    m = re.search(r'const\s+ASSET_BASE_URL\s*=\s*"([^"]*)"', open("config.js").read())
    return m.group(1).rstrip("/") if m else ""

def relativize(html, pre):
    base = _asset_base()
    if base.startswith("http"):
        html = re.sub(re.escape(base) + r"/((?:assets|sources/images)/)", "{P}\\1", html)
    html = html.replace('href="' + pre, 'href="{P}').replace('src="' + pre, 'src="{P}') if pre else html
    return html

def main_inner(h):
    i, j = h.find("<main>"), h.find("</main>")
    inner = h[i + 6:j]
    inner = re.sub(r'<nav class="toc".*?</nav>\s*', "", inner, count=1, flags=re.S)
    return inner.strip()

def strip_icons(s):
    return re.sub(r'<img[^>]*class="rw-icon"[^>]*/?>', "", s)

def freeze_profile(slug):
    h = open(f"profiles/{slug}.html").read()
    if 'http-equiv="refresh"' in h: return False
    soup = BeautifulSoup(h[:h.find("<main>")], "html.parser")
    hd = soup.find("header")
    meta = dict(
        title=re.search(r"<title>(.*?)</title>", h, re.S).group(1),
        desc=re.search(r'<meta name="description" content="(.*?)">', h, re.S).group(1),
        kicker=hd.find("div", class_="kicker").decode_contents(),
        h1=strip_icons(hd.find("h1").decode_contents()),
        sub=hd.find_all("div", recursive=False)[-1].decode_contents())
    meta = {k: strip_icons(v) for k, v in meta.items()}
    body = relativize(main_inner(h), "../")
    os.makedirs("data/profiles", exist_ok=True)
    open(f"data/profiles/{slug}.html", "w").write("<!--meta " + json.dumps(meta, ensure_ascii=False) + " -->\n" + body + "\n")
    return True

def freeze_page(path):
    h = open(path).read()
    pre = "../" * path.count("/")
    os.makedirs(os.path.dirname("data/pages/" + path) or "data/pages", exist_ok=True)
    open("data/pages/" + path, "w").write(relativize(main_inner(h), pre) + "\n")

if __name__ == "__main__":
    if sys.argv[1] == "profiles":
        n = sum(freeze_profile(f[:-5]) for f in sorted(os.listdir("profiles")) if f.endswith(".html") and not f.startswith("_"))
        print("profiles frozen:", n)
    else:
        for p in sys.argv[2:]: freeze_page(p)
        print("pages frozen:", len(sys.argv) - 2)
