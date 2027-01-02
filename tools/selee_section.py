# Selee and Ziegler family section (Jan 1, 2027). Separate pages under selee/, built from data/selee/.
# Relatives are linked wherever their profiles are, including the Shea section.
# Runs at the end of tools/build_pages.py, after the Shea section.
import os as _sl_os, re as _sl_re, json as _sl_json, html as _sl_html

SL_CREST = '''<svg class="crest selee-oak" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 220" aria-hidden="true"><defs><linearGradient id="slGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e3aa"/><stop offset=".5" stop-color="#d2aa55"/><stop offset="1" stop-color="#a77d2d"/></linearGradient></defs><path d="M27 18 Q100 8 173 18 L180 22 L176 112 Q171 170 100 211 Q29 170 24 112 L20 22 Z" fill="#292622" stroke="url(#slGold)" stroke-width="5"/><path d="M32 28 Q100 18 168 28 L166 111 Q162 164 100 199 Q38 164 34 111 Z" fill="#701f27" stroke="url(#slGold)" stroke-width="2"/><g transform="translate(100 143) rotate(-36) scale(1.0) translate(-100 -116)"><path d="M100 12C94 23 85 22 82 31 C80 38 88 40 88 44C76 38 66 43 65 52 C64 59 74 61 77 65C64 65 57 72 61 81 C64 88 74 87 80 88C71 95 73 105 81 108 C88 110 94 103 100 116C106 103 112 110 119 108 C127 105 129 95 120 88C126 87 136 88 139 81 C143 72 136 65 123 65C126 61 136 59 135 52 C134 43 124 38 112 44C112 40 120 38 118 31 C115 22 106 23 100 12 Z" fill="url(#slGold)" stroke="#3d1717" stroke-width="2.2" stroke-linejoin="round"/><path d="M100 127 L100 29 M100 96 L82 94 M100 96 L119 94 M100 75 L76 77 M100 75 L125 77 M100 55 L81 51 M100 55 L120 51 M100 39 L91 32 M100 39 L110 32" fill="none" stroke="#701f27" stroke-width="3.2" stroke-linecap="round"/></g><g transform="translate(100 143) rotate(36) scale(1.0) translate(-100 -116)"><path d="M100 12C94 23 85 22 82 31 C80 38 88 40 88 44C76 38 66 43 65 52 C64 59 74 61 77 65C64 65 57 72 61 81 C64 88 74 87 80 88C71 95 73 105 81 108 C88 110 94 103 100 116C106 103 112 110 119 108 C127 105 129 95 120 88C126 87 136 88 139 81 C143 72 136 65 123 65C126 61 136 59 135 52 C134 43 124 38 112 44C112 40 120 38 118 31 C115 22 106 23 100 12 Z" fill="url(#slGold)" stroke="#3d1717" stroke-width="2.2" stroke-linejoin="round"/><path d="M100 127 L100 29 M100 96 L82 94 M100 96 L119 94 M100 75 L76 77 M100 75 L125 77 M100 55 L81 51 M100 55 L120 51 M100 39 L91 32 M100 39 L110 32" fill="none" stroke="#701f27" stroke-width="3.2" stroke-linecap="round"/></g><g transform="translate(100 185) scale(.76) translate(-100 -184)"><path d="M100 133 Q99 108 108 99" fill="none" stroke="url(#slGold)" stroke-width="6" stroke-linecap="round"/><path d="M72 133 Q70 161 100 184 Q130 161 128 133 Z" fill="url(#slGold)" stroke="#3d1717" stroke-width="3.5"/><path d="M100 139 L100 174 M87 139 Q88 158 98 170 M113 139 Q112 158 102 170" fill="none" stroke="#a47a2c" stroke-width="2"/><path d="M65 130 Q67 108 100 107 Q133 108 135 130 Q134 141 123 142 L77 142 Q66 141 65 130 Z" fill="#e5c77f" stroke="#3d1717" stroke-width="3.5"/><path d="M78 116 L96 141 M94 110 L114 141 M114 111 L130 134 M122 116 L104 141 M106 110 L86 141 M86 111 L70 134" fill="none" stroke="#805927" stroke-width="2.2"/><path d="M70 141 Q100 147 131 141" fill="none" stroke="#3d1717" stroke-width="3"/></g></svg>'''
SL_DIV = '''<svg class="divider selee-divider" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 44" role="img" aria-label="Oak leaves and acorn divider"><path d="M0 22 H130 M250 22 H380" stroke="#a77d2d" stroke-width="2"/><path d="M15 26 H130 M250 26 H365" stroke="#701f27" stroke-width=".8"/><g fill="#701f27"><path d="M181 28 C166 29 153 22 137 22 C145 17 147 18 151 19 C151 13 157 12 162 15 C165 10 170 12 173 16 C178 15 182 21 181 28Z"/><path d="M199 28 C214 29 227 22 243 22 C235 17 233 18 229 19 C229 13 223 12 218 15 C215 10 210 12 207 16 C202 15 198 21 199 28Z"/></g><path d="M181 20 Q181 31 190 38 Q199 31 199 20Z" fill="#a77d2d"/><path d="M179 20 Q180 12 190 12 Q200 12 201 20Z" fill="#701f27"/><path d="M190 12 L192 6" stroke="#701f27" stroke-width="2"/><path d="M130 22 l5 -4 5 4 -5 4Z M240 22 l5 -4 5 4 -5 4Z" fill="#a77d2d"/></svg>'''
SL_ROOT = "selee"
SL_DATA = "data/selee"
SL_SITE = 'Selee and Ziegler Families of Sebewaing, Michigan'
SL_NAV = [("Home", "selee/index.html"), ("People", "selee/people.html"), ("Lineage", "selee/lineage.html"),
          ("Places", "selee/places.html"), ("Sources", "selee/sources.html"), ("About", "selee/about.html")]
SL_PAGES = {
    "selee/index.html": [
        "Selee and Ziegler Families of Sebewaing, Michigan",
        "Selee and Ziegler Families",
        "Selee and Ziegler Families of Sebewaing, Michigan",
        "Sebewaing, Huron County, Michigan",
        "The Selee family and the Ziegler and Layer families of Sebewaing, Michigan."
    ],
    "selee/people.html": [
        "People | Selee and Ziegler Families of Sebewaing, Michigan",
        "A&ndash;Z Index",
        "People",
        "Index of the Selee, Ziegler, and Layer families",
        "Index of profiles in the Selee, Ziegler, and Layer families."
    ],
    "selee/lineage.html": [
        "Selee and Ziegler Lineage | Selee and Ziegler Families of Sebewaing, Michigan",
        "A family line",
        "Selee and Ziegler Lineage",
        "Germany; Sebewaing, Michigan",
        "The Selee, Ziegler, and Layer lines of Sebewaing, Michigan."
    ],
    "selee/places.html": [
        "Places | Selee and Ziegler Families of Sebewaing, Michigan",
        "Places",
        "Places",
        "Michigan, Germany, New York, and Florida",
        "Places associated with the Selee and Ziegler families."
    ],
    "selee/sources.html": [
        "Sources | Selee and Ziegler Families of Sebewaing, Michigan",
        "Sources",
        "Sources",
        "Records, maps, family charts, and memorials",
        "Sources used for the Selee and Ziegler families."
    ],
    "selee/about.html": [
        "About | Selee and Ziegler Families of Sebewaing, Michigan",
        "About",
        "About",
        "Germany; Sebewaing, Huron County, Michigan",
        "About the Selee and Ziegler family pages and their steward, Shannon Tufts."
    ]
}

SL_VER_CSS = _bp_ver("css/selee.css")

import re, sys as _sl_sys, os as _sl_os_icons
if "tools" not in _sl_sys.path:
    _sl_sys.path.insert(0, _sl_os_icons.path.abspath("tools"))

def _sl_icons(html, path, pre):
    from rw_icons import RW_icon, WS_SERVICE, RW_SERVICE
    def anchor(m):
        attrs, slug, inner=m.group(1),m.group(2),m.group(3)
        icon=RW_icon(slug,pre)
        if not icon or 'class="rw-icon"' in inner:
            return m.group(0)
        return f'<a {attrs}>{inner}{icon}</a>'
    parts=re.split(r'(<figcaption\b.*?</figcaption>)',html,flags=re.S)
    for i in range(0,len(parts),2):
        parts[i]=re.sub(r'<a\s+([^>]*href="(?:(?:\.\./)*)(?:selee|shea)/profiles/([a-z0-9-]+)\.html"[^>]*)>(.*?)</a>',anchor,parts[i],flags=re.S)
    html="".join(parts)
    m=re.match(r'(?:selee|shea)/profiles/([a-z0-9-]+)\.html$',path)
    if m:
        icon=RW_icon(m.group(1),pre)
        if icon:
            html=re.sub(r'(<header\b.*?<h1>.*?)(</h1>)',lambda h:h.group(1)+icon+h.group(2),html,count=1,flags=re.S)
    return html

def _sl_strip(s):
    s = _sl_re.sub(r"<[^>]+>", "", s)
    return _sl_re.sub(r"\s+", " ", s).strip()

def _sl_nav(pre, cur):
    out = ['<nav aria-label="Selee and Ziegler families"><ul>']
    for label, path in SL_NAV:
        ac = ' aria-current="page"' if path == cur else ''
        out.append(f'<li><a href="{pre}{path}"{ac}>{label}</a></li>')
    out.append("</ul></nav>")
    return "\n".join(out)

def _sl_era_bar(meta):
    es = meta.get("era_span")
    if es is False:
        return ""
    born = died = None
    if isinstance(es, dict):
        born, died = es.get("born"), es.get("died")
    else:
        t = _sl_strip(meta.get("h1", ""))
        m = _sl_re.search(r"\((\d{4})\s*(?:&ndash;|\u2013|-)\s*(\d{4})\)", t)
        if m:
            born, died = int(m.group(1)), int(m.group(2))
    if not (isinstance(born, int) and isinstance(died, int)) or died <= born:
        return ""
    label = f"Lived {born} to {died}."
    return (f'<div class="era-span" role="img" aria-label="{label}"><span class="visually-hidden">{label}</span>'
            f'<span class="era-span-track" aria-hidden="true"></span></div>')

def _sl_toc(body):
    heads = []
    for m in _sl_re.finditer(r'<(section|div)\b([^>]*)>\s*<h2([^>]*)>(.*?)</h2>|<h2([^>]*)>(.*?)</h2>', body, _sl_re.S):
        pass
    # simpler: every h2 in order, with id from the h2 or its enclosing section
    out = []
    for m in _sl_re.finditer(r'<h2\b([^>]*)>(.*?)</h2>', body, _sl_re.S):
        idm = _sl_re.search(r'\bid="([^"]+)"', m.group(1))
        if idm:
            hid = idm.group(1)
        else:
            before = body[:m.start()]
            sm = None
            for s in _sl_re.finditer(r'<(?:section|div)\b[^>]*\bid="([^"]+)"[^>]*>', before):
                sm = s
            hid = sm.group(1) if sm else None
        if hid:
            out.append((hid, _sl_strip(m.group(2))))
    return out

def _sl_page(path, title, kicker, h1, sub, body, desc, meta=None):
    pre = "../" * path.count("/")
    slug_attr = ""
    if path.startswith("selee/profiles/"):
        slug_attr = f' data-id="{path[len("selee/profiles/"):-5]}"'
    bar = _sl_era_bar(meta) if meta is not None else ""
    subline = f"\n  <div>{sub}</div>" if sub else ""
    body = body.replace("{P}", pre).replace("{DIV}", SL_DIV).replace("{SOON}", SOON)
    heads = _sl_toc(body)
    toc = ""
    if len(heads) >= 3:
        toc = ('<nav class="toc" aria-label="On this page"><details open><summary>On this page</summary><ol>'
               '<li><a href="#top">Top</a></li>' + "".join(f'<li><a href="#{i}">{l}</a></li>' for i, l in heads)
               + '</ol></details></nav>\n')
        body = body + '\n<p class="to-top"><a href="#top">Back to top &uarr;</a></p>\n'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:site_name" content="{SL_SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
{FONTS}
<link rel="stylesheet" href="{pre}css/style.css?v={BP_VER_CSS}">
<link rel="stylesheet" href="{pre}css/selee.css?v={SL_VER_CSS}">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pre}favicon.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
</head>
<body{slug_attr}>
<header class="chainmail" id="top">
  {SL_CREST}
  <div class="kicker">{kicker}</div>
  <h1>{h1}</h1>{subline}
{("  " + bar) if bar else ""}
</header>
{_sl_nav(pre, path)}
<main>
{toc}{body}
</main>
<footer class="chainmail">
  &copy; <span id="year">2026</span> {SL_SITE}
</footer>
<script src="{pre}config.js?v={BP_VER_CFG}"></script>
<script src="{pre}js/main.js?v={BP_VER_JS}"></script>
</body>
</html>
'''
    html = _sl_re.sub(r'\n\n(?=<footer)', '\n', html)
    _sl_os.makedirs(_sl_os.path.dirname(path), exist_ok=True)
    html = _sl_icons(html, path, pre)
    open(path, "w").write(rewrite_media_html(html))

def sl_build():
    n = 0
    for path, (title, kicker, h1, sub, desc) in SL_PAGES.items():
        body = open(f"{SL_DATA}/pages/{path[len('selee/'):]}", encoding="utf-8").read()
        _sl_page(path, title, kicker, h1, sub, body, desc)
        n += 1
    pdir = f"{SL_DATA}/profiles"
    for f in sorted(_sl_os.listdir(pdir)):
        if not f.endswith(".html"):
            continue
        txt = open(f"{pdir}/{f}", encoding="utf-8").read()
        first, rest = txt.split("\n", 1)
        m = _sl_re.match(r"<!--meta (.*) -->", first)
        meta = _sl_json.loads(m.group(1))
        sub = meta.get("sub", "")
        # header sub-line shows places only when the h1 carries the life years
        if _sl_re.search(r"\(\d{4}\s*(?:&ndash;|\u2013|-)\s*\d{4}\)", meta.get("h1", "")):
            parts = _sl_re.split(r"\s*(?:&middot;|\u00b7)\s*", sub, maxsplit=1)
            if len(parts) == 2:
                sub = parts[1]
            elif _sl_re.search(r"\b\d{4}\b", sub):
                sub = ""
        _sl_page(f"selee/profiles/{f}", meta["title"], meta["kicker"], meta["h1"], sub, rest, meta["desc"], meta)
        n += 1
    print("selee_section:", n, "pages built")

sl_build()
