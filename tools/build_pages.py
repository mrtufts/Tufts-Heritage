"""Generates the site's HTML pages with one shared header, nav, and footer.
Run from the repo root: python3 tools/build_pages.py"""
import re
exec(open("tools/rw_icons.py").read())
FONTS = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap">'''
CREST = '<svg class="crest" viewBox="0 0 60 70" aria-hidden="true"><path d="M5 5h50v28c0 18-12 28-25 33C17 61 5 51 5 33z" fill="#6d1a24" stroke="#c9a24a" stroke-width="3"/><path d="M30 5v61M5 30h50" stroke="#c9a24a" stroke-width="2"/></svg>'
DIV = '<svg class="divider" viewBox="0 0 360 40" role="img" aria-label="Heraldic divider: shield with crossed swords"><line x1="0" y1="20" x2="140" y2="20" stroke="#c9a24a" stroke-width="2"/><line x1="220" y1="20" x2="360" y2="20" stroke="#c9a24a" stroke-width="2"/><g stroke="#2e3034" stroke-width="3" stroke-linecap="round"><line x1="150" y1="34" x2="210" y2="4"/><line x1="210" y1="34" x2="150" y2="4"/></g><path d="M168 6h24v14c0 9-6 14-12 17c-6-3-12-8-12-17z" fill="#9b1c2c" stroke="#c9a24a" stroke-width="2"/></svg>'
SOON = '<span class="tag">Coming soon</span>'
# (label, path, coming_soon)
GENS = [("Colonial 1638&ndash;1765", "generations/colonial.html", False),
        ("The Revolution 1765&ndash;1783", "generations/revolution.html", False),
        ("19th Century", "generations/19th-century.html", False),
        ("Modern", "generations/modern.html", False)]
TOP = [("Home", "index.html", False), ("GEN", None, False), ("EXP", None, False), ("People", "people.html", False),
       ("Places", "places.html", False), ("Collections", "collections.html", False), ("Sources", "sources.html", False), ("About", "about.html", False)]

import hashlib as _bp_hl, os as _bp_os
import json as _ab_json
from pathlib import Path as _ab_Path


def _ab_load_base():
    text = open("config.js", encoding="utf-8").read()
    m = re.search(r'const\s+ASSET_BASE_URL\s*=\s*"([^"]*)"', text)
    if not m:
        raise SystemExit("ASSET_BASE_URL not found in config.js")
    return m.group(1)

ASSET_BASE_URL = _ab_load_base()
_AB_ABS = ASSET_BASE_URL.startswith("http://") or ASSET_BASE_URL.startswith("https://")
_AB_MEDIA_RE = re.compile(
    r'(?P<attr>src|href|poster)="(?P<pre>(?:\.\./)*)(?P<path>(?:assets|sources/images)/[^"?#]+)"'
)

def media_url(rel, pre=""):
    """Build a media URL from a repo-relative path using ASSET_BASE_URL."""
    rel = (rel or "").lstrip("/")
    if rel.startswith("./"):
        rel = rel[2:]
    base = ASSET_BASE_URL.rstrip("/")
    if _AB_ABS:
        if not (rel.startswith("assets/") or rel.startswith("sources/")):
            rel = "assets/" + rel
        return base + "/" + rel
    if rel.startswith("assets/") or rel.startswith("sources/"):
        return pre + rel
    return pre + rel


def _rw_icon_ver():
    h = _bp_hl.sha1()
    for rel in ("assets/icons/musket.svg", "assets/icons/pistol.svg"):
        try:
            h.update(open(rel, "rb").read())
        except OSError:
            pass
    return h.hexdigest()[:8]

_ICON_SRC_RE = re.compile(
    r'(?P<pre>(?:src|href)=")'
    r'(?P<url>(?:https?://[^"/]+/|(?:\.\./)*)assets/icons/(?:musket|pistol|sabre)\.svg)'
    r'(?:\?v=[a-f0-9]+)?'
    r'(?P<post>")'
)

def bust_rw_icon_urls(text, ver=None):
    """Append a short content hash so browsers pick up new musket/pistol icons."""
    ver = ver or _rw_icon_ver()
    return _ICON_SRC_RE.sub(lambda m: f'{m.group("pre")}{m.group("url")}?v={ver}{m.group("post")}', text)

def rewrite_media_html(text):
    if _AB_ABS:
        base = ASSET_BASE_URL.rstrip("/")
        def repl(m):
            return f'{m.group("attr")}="{base}/{m.group("path")}"'
        text = _AB_MEDIA_RE.sub(repl, text)
    return bust_rw_icon_urls(text)

def write_storage_manifest():
    root = _ab_Path(".")
    try:
        man = _ab_json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    except Exception:
        man = {}
    base = ASSET_BASE_URL.rstrip("/")
    files = {}
    for folder in (root / "assets", root / "sources" / "images"):
        if not folder.exists():
            continue
        for pth in sorted(folder.rglob("*")):
            if not pth.is_file() or pth.name == ".DS_Store":
                continue
            rel = pth.relative_to(root).as_posix()
            low = rel.lower()
            if "kinsmen" in low or "ebook" in low or low.endswith(".pdf"):
                continue
            files[rel] = (base + "/" + rel) if _AB_ABS else rel
    man["base"] = base if _AB_ABS else ""
    man["files"] = files
    for _name, meta in (man.get("images") or {}).items():
        if isinstance(meta, dict) and meta.get("path"):
            path = meta["path"].lstrip("/")
            meta["url"] = files.get(path, (base + "/" + path) if _AB_ABS else path)
    (root / "manifest.json").write_text(
        _ab_json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def apply_new_findings():
    """Set people.json 'new' from /workspace/new-findings/ if that directory exists."""
    findings_dir = _ab_Path("/workspace/new-findings")
    names = []
    if findings_dir.is_dir():
        for pth in findings_dir.iterdir():
            # Subdirectories, including archive/, are ignored.
            if not pth.is_file():
                continue
            if pth.name.startswith(".") or pth.name.lower() == "readme.md":
                continue
            names.append(pth.name)
    people_path = _ab_Path("data/people.json")
    people = _ab_json.loads(people_path.read_text(encoding="utf-8"))
    matched = set()
    for fname in names:
        hits = [rec.get("slug") for rec in people if rec.get("slug") and fname.startswith(rec["slug"])]
        if hits:
            matched.add(max(hits, key=len))
    changed = False
    for rec in people:
        should = rec.get("slug") in matched
        if should and rec.get("new") is not True:
            rec["new"] = True
            changed = True
        elif not should and "new" in rec:
            del rec["new"]
            changed = True
    if changed:
        # Keep the file's existing serialization (indent, ensure_ascii, trailing newline).
        _raw = people_path.read_text(encoding="utf-8")
        _indent = 2
        for _line in _raw.split("\n")[1:3]:
            _n = len(_line) - len(_line.lstrip(" "))
            if _n:
                _indent = _n
                break
        _ascii = "\\u" in _raw
        _nl = "\n" if _raw.endswith("\n") else ""
        people_path.write_text(_ab_json.dumps(people, indent=_indent, ensure_ascii=_ascii) + _nl, encoding="utf-8")

def rewrite_all_pages():
    for pth in _ab_Path(".").rglob("*.html"):
        if any(part.startswith(".") for part in pth.parts):
            continue
        text = pth.read_text(encoding="utf-8")
        new = rewrite_media_html(text)
        if new != text:
            pth.write_text(new, encoding="utf-8")
    write_storage_manifest()

def _bp_ver(rel):
    # Short content hash so browsers fetch a fresh copy whenever the file changes.
    fp = _bp_os.path.join(_bp_os.path.dirname(_bp_os.path.abspath(__file__)), "..", rel)
    try:
        return _bp_hl.sha1(open(fp, "rb").read()).hexdigest()[:8]
    except OSError:
        return "0"
BP_VER_CSS = _bp_ver("css/style.css")
BP_VER_JS = _bp_ver("js/main.js")
BP_VER_CFG = _bp_ver("config.js")

EXPLORE = [("soldiers", "Soldiers"), ("places", "Places"), ("artifacts", "Artifacts"), ("letters", "Family Letters"), ("genealogy", "Genealogy"), ("stories", "Stories"), ("events", "Battles &amp; Events"), ("top", "All Subjects")]

def link(label, path, soon, pre, cur):
    cls = ' class="soon"' if soon else ''
    ac = ' aria-current="page"' if path == cur else ''
    return f'<a href="{pre}{path}"{cls}{ac}>{label}{SOON if soon else ""}</a>'

def nav(pre, cur):
    out = ['<nav aria-label="Main"><ul>']
    for label, path, soon in TOP:
        if label == "GEN":
            sub = "".join(f"<li>{link(l, p, s, pre, cur)}</li>" for l, p, s in GENS)
            out.append(f'<li class="dropdown"><a href="{pre}generations/revolution.html" aria-haspopup="true" aria-expanded="false">Generations &#9662;</a><ul>{sub}</ul></li>')
        elif label == "EXP":
            sub = "".join(f'<li><a href="{pre}subjects.html#{i}">{l}</a></li>' for i, l in EXPLORE)
            out.append(f'<li class="dropdown explore"><a href="{pre}subjects.html" aria-haspopup="true" aria-expanded="false">Explore &#9662;</a><ul>{sub}</ul></li>')
        else:
            out.append(f"<li>{link(label, path, soon, pre, cur)}</li>")
    out.append("</ul></nav>")
    return "\n".join(out)

def page(path, title, kicker, h1, sub, body, desc="The Tufts family across generations, from colonial New England onward."):
    pre = "../" * path.count("/")
    slug_attr = ""
    if path.startswith("profiles/") and path.endswith(".html"):
        slug_attr = f' data-id="{path[len("profiles/"):-len(".html")]}"'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:site_name" content="Tufts Lineage &amp; Legacy">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
{FONTS}
<link rel="stylesheet" href="{pre}css/style.css?v={BP_VER_CSS}">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pre}favicon.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
</head>
<body{slug_attr}>
<header class="chainmail">
  {CREST}
  <div class="kicker">{kicker}</div>
  <h1>{h1}</h1>
  <div>{sub}</div>
</header>
{nav(pre, path)}
<main>
{(body + EXTRA(path)).replace("{P}", pre).replace("{DIV}", DIV).replace("{SOON}", SOON)}
</main>
<footer class="chainmail">
  &copy; <span id="year">2026</span> Tufts Lineage &amp; Legacy &middot; <a href="{pre}about.html">About</a>
</footer>
<script src="{pre}config.js?v={BP_VER_CFG}"></script>
<script src="{pre}js/main.js?v={BP_VER_JS}"></script>
</body>
</html>
'''
    open(path, "w").write(RW_apply(html, pre, path))

def soon_section(id_, h, note):
    return f'<section id="{id_}" class="soon"><h2>{h}{{SOON}}</h2><p>{note}</p></section>'

exec(open("tools/data_pages.py").read())
exec(open("tools/images.py").read())
exec(open("tools/content.py").read())
exec(open("tools/links_resources.py").read())
RW_finalize()
exec(open("tools/site_nav.py").read())
exec(open("tools/research_tasks.py").read())
exec(open("tools/notfound.py").read())
exec(open("tools/collapse.py").read())
rewrite_all_pages()
apply_new_findings()
dp_apply_main()
dp_write_redirects()
# Profile format: central renderer, runs last over every finished profile (fixed section order).
import os
if os.environ.get("PROFILE_FORMAT", "1") != "0":
    exec(open("tools/profile_format.py").read().split('if __name__ == "__main__":')[0])
    print("profile_format:", format_all("profiles"), "profiles re-ordered")


# Stacked shield dividers (Dec 28, 2026): profile_format.py gathers every top-level divider
# into the page foot, so dividers that once stood between sections end up side by side
# (three before the "All people" back link, and more after the closing divider). Some
# data pages also repeat a divider between sections. Keep the first divider of any run
# that has no visible content between its members, and drop the repeats.
_DIVIDER_RE = re.compile(r'<svg\b[^>]*\bclass="divider"[^>]*>.*?</svg>', re.S | re.I)
_DIV_COMMENT_RE = re.compile(r'<!--.*?-->', re.S)
_DIV_TAG_RE = re.compile(r'<[^>]+>')
_DIV_VISIBLE_RE = re.compile(r'<(?:img|picture|video|iframe|table|figure|form|input|canvas|svg|audio|object|embed)\b', re.I)

def _divider_gap_visible(gap):
    g = _DIV_COMMENT_RE.sub('', gap)
    if _DIV_VISIBLE_RE.search(g):
        return True
    text = _DIV_TAG_RE.sub('', g)
    text = text.replace('&nbsp;', ' ').replace('&#160;', ' ').replace('\u00a0', ' ')
    return bool(text.strip())

def collapse_stacked_dividers(html):
    """Drop repeated shield dividers that have no visible content between them."""
    matches = list(_DIVIDER_RE.finditer(html))
    if len(matches) < 2:
        return html
    drop = []
    prev = matches[0]
    for m in matches[1:]:
        if not _divider_gap_visible(html[prev.end():m.start()]):
            drop.append(m)
        else:
            prev = m
    if not drop:
        return html
    out, last = [], 0
    for m in drop:
        out.append(html[last:m.start()])
        last = m.end()
    out.append(html[last:])
    return ''.join(out)

def collapse_stacked_dividers_site():
    n = 0
    for pth in _ab_Path('.').rglob('*.html'):
        if any(part.startswith('.') or part in ('data', 'tools') for part in pth.parts):
            continue
        text = pth.read_text(encoding='utf-8')
        new = collapse_stacked_dividers(text)
        if new != text:
            pth.write_text(new, encoding='utf-8')
            n += 1
    print('stacked dividers collapsed on', n, 'pages')
    return n

collapse_stacked_dividers_site()

# Header audit (Dec 13, 2026): every profile header must meet the one standard in tools/header_audit.py.
# The build fails loudly on any deviation; HEADER_AUDIT=warn prints without failing.
import subprocess as _ha_sp, sys as _ha_sys
_ha = _ha_sp.run([_ha_sys.executable, "tools/header_audit.py", "."], capture_output=True, text=True)
print(_ha.stdout, end="")
if _ha.returncode != 0:
    print("!" * 70)
    print("HEADER AUDIT FAILED: fix the generator or the profile data, not the built HTML")
    print("!" * 70)
    if os.environ.get("HEADER_AUDIT", "fail") != "warn":
        raise SystemExit(1)

# Format audit (Dec 15, 2026): figures need an image (or video/map), a caption and a span.credit source beside it;
# no doubled periods after abbreviations. FORMAT_AUDIT=warn prints without failing.
_fa = _ha_sp.run([_ha_sys.executable, "tools/format_audit.py"], capture_output=True, text=True)
print(_fa.stdout, end="")
if _fa.returncode != 0:
    print("!" * 70)
    print("FORMAT AUDIT FAILED: fix the generator or the page data, not the built HTML")
    print("!" * 70)
    if os.environ.get("FORMAT_AUDIT", "fail") != "warn":
        raise SystemExit(1)

# Shea family section: separate pages under shea/, built last so no Tufts pass touches them.
exec(open("tools/shea_section.py").read())

# Selee and Ziegler family section: separate pages under selee/.
exec(open("tools/selee_section.py").read())
