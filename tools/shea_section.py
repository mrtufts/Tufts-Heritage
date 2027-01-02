
# Shea family section (Dec 31, 2026). A separate set of pages under shea/ with its own header,
# navigation and people index, built from data/shea/. It shares the site CSS and image storage.
# The Shea section and the Tufts pages do not link to each other. Relatives in the Selee section are linked across both sections.
# Runs at the end of tools/build_pages.py, after every Tufts pass.
import os as _sh_os, re as _sh_re, json as _sh_json, html as _sh_html

SH_CREST = '''<svg class="crest shamrock" viewBox="-1 -1 66 70" aria-hidden="true"><defs><linearGradient id="sgGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1b8"/><stop offset=".45" stop-color="#d4af4a"/><stop offset="1" stop-color="#8a6a1c"/></linearGradient><radialGradient id="sgLeaf" cx=".5" cy=".35" r=".75"><stop offset="0" stop-color="#3fae68"/><stop offset=".6" stop-color="#1f7a45"/><stop offset="1" stop-color="#0f4d2b"/></radialGradient></defs><circle cx="32" cy="33" r="30" fill="none" stroke="url(#sgGold)" stroke-width="1.6"/><circle cx="59.0" cy="33.0" r="1.1" fill="url(#sgGold)"/><circle cx="57.37170076121953" cy="42.23454386979306" r="1.1" fill="url(#sgGold)"/><circle cx="52.683199964212406" cy="50.35526546153656" r="1.1" fill="url(#sgGold)"/><circle cx="45.5" cy="56.382685902179844" r="1.1" fill="url(#sgGold)"/><circle cx="36.68850079700712" cy="59.58980933132962" r="1.1" fill="url(#sgGold)"/><circle cx="27.31149920299288" cy="59.58980933132962" r="1.1" fill="url(#sgGold)"/><circle cx="18.500000000000007" cy="56.382685902179844" r="1.1" fill="url(#sgGold)"/><circle cx="11.316800035787598" cy="50.35526546153656" r="1.1" fill="url(#sgGold)"/><circle cx="6.628299238780475" cy="42.23454386979306" r="1.1" fill="url(#sgGold)"/><circle cx="5.0" cy="33.0" r="1.1" fill="url(#sgGold)"/><circle cx="6.628299238780471" cy="23.765456130206946" r="1.1" fill="url(#sgGold)"/><circle cx="11.316800035787594" cy="15.644734538463439" r="1.1" fill="url(#sgGold)"/><circle cx="18.499999999999986" cy="9.617314097820163" r="1.1" fill="url(#sgGold)"/><circle cx="27.31149920299288" cy="6.410190668670385" r="1.1" fill="url(#sgGold)"/><circle cx="36.68850079700711" cy="6.410190668670381" r="1.1" fill="url(#sgGold)"/><circle cx="45.5" cy="9.61731409782016" r="1.1" fill="url(#sgGold)"/><circle cx="52.6831999642124" cy="15.644734538463432" r="1.1" fill="url(#sgGold)"/><circle cx="57.37170076121953" cy="23.76545613020695" r="1.1" fill="url(#sgGold)"/><path d="M32 33 C34 47 38 56 45 64" fill="none" stroke="url(#sgGold)" stroke-width="6.5" stroke-linecap="round"/><path d="M32 33 C34 47 38 56 45 64" fill="none" stroke="#1f7a45" stroke-width="2.8" stroke-linecap="round"/><path transform="rotate(0 32 32)" d="M32 32 C30 28 20.5 25 20.5 16.5 C20.5 10.5 28 8.5 32 13.5 C36 8.5 43.5 10.5 43.5 16.5 C43.5 25 34 28 32 32 Z" fill="none" stroke="url(#sgGold)" stroke-width="4.6" stroke-linejoin="round"/><path transform="rotate(120 32 32)" d="M32 32 C30 28 20.5 25 20.5 16.5 C20.5 10.5 28 8.5 32 13.5 C36 8.5 43.5 10.5 43.5 16.5 C43.5 25 34 28 32 32 Z" fill="none" stroke="url(#sgGold)" stroke-width="4.6" stroke-linejoin="round"/><path transform="rotate(240 32 32)" d="M32 32 C30 28 20.5 25 20.5 16.5 C20.5 10.5 28 8.5 32 13.5 C36 8.5 43.5 10.5 43.5 16.5 C43.5 25 34 28 32 32 Z" fill="none" stroke="url(#sgGold)" stroke-width="4.6" stroke-linejoin="round"/><path transform="rotate(0 32 32)" d="M32 32 C30 28 20.5 25 20.5 16.5 C20.5 10.5 28 8.5 32 13.5 C36 8.5 43.5 10.5 43.5 16.5 C43.5 25 34 28 32 32 Z" fill="url(#sgLeaf)" stroke="#0f4d2b" stroke-width="0.9" stroke-linejoin="round"/><path transform="rotate(120 32 32)" d="M32 32 C30 28 20.5 25 20.5 16.5 C20.5 10.5 28 8.5 32 13.5 C36 8.5 43.5 10.5 43.5 16.5 C43.5 25 34 28 32 32 Z" fill="url(#sgLeaf)" stroke="#0f4d2b" stroke-width="0.9" stroke-linejoin="round"/><path transform="rotate(240 32 32)" d="M32 32 C30 28 20.5 25 20.5 16.5 C20.5 10.5 28 8.5 32 13.5 C36 8.5 43.5 10.5 43.5 16.5 C43.5 25 34 28 32 32 Z" fill="url(#sgLeaf)" stroke="#0f4d2b" stroke-width="0.9" stroke-linejoin="round"/><path transform="rotate(0 32 32)" d="M32 30 L32 16.5 M32 24 L27 19 M32 24 L37 19" fill="none" stroke="url(#sgGold)" stroke-width="0.9" stroke-linecap="round"/><path transform="rotate(120 32 32)" d="M32 30 L32 16.5 M32 24 L27 19 M32 24 L37 19" fill="none" stroke="url(#sgGold)" stroke-width="0.9" stroke-linecap="round"/><path transform="rotate(240 32 32)" d="M32 30 L32 16.5 M32 24 L27 19 M32 24 L37 19" fill="none" stroke="url(#sgGold)" stroke-width="0.9" stroke-linecap="round"/><circle cx="32" cy="32" r="2.6" fill="url(#sgGold)" stroke="#8a6a1c" stroke-width=".6"/></svg>'''
SH_DIV = '''<svg class="divider celtic" viewBox="0 0 380 44" role="img" aria-label="Celtic knot divider"><line x1="0" y1="22" x2="146" y2="22" stroke="#d4af4a" stroke-width="2"/><line x1="234" y1="22" x2="380" y2="22" stroke="#d4af4a" stroke-width="2"/><g fill="none" stroke="#145233" stroke-width="3" stroke-linecap="round"><path d="M160 22 C160 8 176 8 190 22 C204 36 220 36 220 22 C220 8 204 8 190 22 C176 36 160 36 160 22 Z"/><path d="M150 22 h10 M220 22 h10"/></g><circle cx="190" cy="22" r="3" fill="#e8a33d" stroke="#145233" stroke-width="1.5"/></svg>'''
SH_ROOT = "shea"
SH_DATA = "data/shea"
SH_SITE = "Shea Family of Annascaul and Lake Placid"
SH_NAV = [("Home", "shea/index.html"), ("People", "shea/people.html"), ("Lineage", "shea/lineage.html"),
          ("Places", "shea/places.html"), ("Sources", "shea/sources.html"), ("About", "shea/about.html")]
SH_PAGES = {
    "shea/index.html": ("Shea Family of Annascaul and Lake Placid", "Shea Family", SH_SITE,
                        "Annascaul, Black Brook, and Lake Placid",
                        "The Shea family of Annascaul, County Kerry, Black Brook and Lake Placid, New York, and by marriage the Selee family of Michigan."),
    "shea/people.html": ("People | " + SH_SITE, "A&ndash;Z Index", "People", "Index of the Shea family",
                         "Index of profiles in the Shea family."),
    "shea/lineage.html": ("Shea Lineage | " + SH_SITE, "A family line", "Shea Lineage",
                          "Annascaul, Black Brook, and Lake Placid",
                          "The Shea line of Annascaul, County Kerry, Black Brook, and Lake Placid."),
    "shea/places.html": ("Places | " + SH_SITE, "Places", "Places", "Annascaul, Black Brook, and Lake Placid",
                         "Places associated with the Shea family."),
    "shea/sources.html": ("Sources | " + SH_SITE, "Sources", "Sources", "Records, books, newspapers, and memorials",
                          "Sources used for the Shea family."),
    "shea/about.html": ("About | " + SH_SITE, "About", "About", "Annascaul, Black Brook, and Lake Placid",
                        "About the Shea family pages and their steward, Shannon Tufts."),
}

SH_VER_CSS = _bp_ver("css/shea.css")

import re, sys as _sh_sys, os as _sh_os_icons
if "tools" not in _sh_sys.path:
    _sh_sys.path.insert(0, _sh_os_icons.path.abspath("tools"))

def _sh_icons(html, path, pre):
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

def _sh_strip(s):
    s = _sh_re.sub(r"<[^>]+>", "", s)
    return _sh_re.sub(r"\s+", " ", s).strip()

def _sh_nav(pre, cur):
    out = ['<nav aria-label="Shea family"><ul>']
    for label, path in SH_NAV:
        ac = ' aria-current="page"' if path == cur else ''
        out.append(f'<li><a href="{pre}{path}"{ac}>{label}</a></li>')
    out.append("</ul></nav>")
    return "\n".join(out)

def _sh_era_bar(meta):
    es = meta.get("era_span")
    if es is False:
        return ""
    born = died = None
    if isinstance(es, dict):
        born, died = es.get("born"), es.get("died")
    else:
        t = _sh_strip(meta.get("h1", ""))
        m = _sh_re.search(r"\((\d{4})\s*(?:&ndash;|\u2013|-)\s*(\d{4})\)", t)
        if m:
            born, died = int(m.group(1)), int(m.group(2))
    if not (isinstance(born, int) and isinstance(died, int)) or died <= born:
        return ""
    label = f"Lived {born} to {died}."
    return (f'<div class="era-span" role="img" aria-label="{label}"><span class="visually-hidden">{label}</span>'
            f'<span class="era-span-track" aria-hidden="true"></span></div>')

def _sh_toc(body):
    heads = []
    for m in _sh_re.finditer(r'<(section|div)\b([^>]*)>\s*<h2([^>]*)>(.*?)</h2>|<h2([^>]*)>(.*?)</h2>', body, _sh_re.S):
        pass
    # simpler: every h2 in order, with id from the h2 or its enclosing section
    out = []
    for m in _sh_re.finditer(r'<h2\b([^>]*)>(.*?)</h2>', body, _sh_re.S):
        idm = _sh_re.search(r'\bid="([^"]+)"', m.group(1))
        if idm:
            hid = idm.group(1)
        else:
            before = body[:m.start()]
            sm = None
            for s in _sh_re.finditer(r'<(?:section|div)\b[^>]*\bid="([^"]+)"[^>]*>', before):
                sm = s
            hid = sm.group(1) if sm else None
        if hid:
            out.append((hid, _sh_strip(m.group(2))))
    return out

def _sh_page(path, title, kicker, h1, sub, body, desc, meta=None):
    pre = "../" * path.count("/")
    slug_attr = ""
    if path.startswith("shea/profiles/"):
        slug_attr = f' data-id="{path[len("shea/profiles/"):-5]}"'
    bar = _sh_era_bar(meta) if meta is not None else ""
    subline = f"\n  <div>{sub}</div>" if sub else ""
    body = body.replace("{P}", pre).replace("{DIV}", SH_DIV).replace("{SOON}", SOON)
    heads = _sh_toc(body)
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
<meta property="og:site_name" content="{SH_SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
{FONTS}
<link rel="stylesheet" href="{pre}css/style.css?v={BP_VER_CSS}">
<link rel="stylesheet" href="{pre}css/shea.css?v={SH_VER_CSS}">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pre}favicon.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
</head>
<body{slug_attr}>
<header class="chainmail" id="top">
  {SH_CREST}
  <div class="kicker">{kicker}</div>
  <h1>{h1}</h1>{subline}
{("  " + bar) if bar else ""}
</header>
{_sh_nav(pre, path)}
<main>
{toc}{body}
</main>
<footer class="chainmail">
  &copy; <span id="year">2026</span> {SH_SITE}
</footer>
<script src="{pre}config.js?v={BP_VER_CFG}"></script>
<script src="{pre}js/main.js?v={BP_VER_JS}"></script>
</body>
</html>
'''
    html = _sh_re.sub(r'\n\n(?=<footer)', '\n', html)
    _sh_os.makedirs(_sh_os.path.dirname(path), exist_ok=True)
    html = _sh_icons(html, path, pre)
    open(path, "w").write(rewrite_media_html(html))

def sh_build():
    n = 0
    for path, (title, kicker, h1, sub, desc) in SH_PAGES.items():
        body = open(f"{SH_DATA}/pages/{path[len('shea/'):]}", encoding="utf-8").read()
        _sh_page(path, title, kicker, h1, sub, body, desc)
        n += 1
    pdir = f"{SH_DATA}/profiles"
    for f in sorted(_sh_os.listdir(pdir)):
        if not f.endswith(".html"):
            continue
        txt = open(f"{pdir}/{f}", encoding="utf-8").read()
        first, rest = txt.split("\n", 1)
        m = _sh_re.match(r"<!--meta (.*) -->", first)
        meta = _sh_json.loads(m.group(1))
        sub = meta.get("sub", "")
        # header sub-line shows places only when the h1 carries the life years
        if _sh_re.search(r"\(\d{4}\s*(?:&ndash;|\u2013|-)\s*\d{4}\)", meta.get("h1", "")):
            parts = _sh_re.split(r"\s*(?:&middot;|\u00b7)\s*", sub, maxsplit=1)
            if len(parts) == 2:
                sub = parts[1]
            elif _sh_re.search(r"\b\d{4}\b", sub):
                sub = ""
        _sh_page(f"shea/profiles/{f}", meta["title"], meta["kicker"], meta["h1"], sub, rest, meta["desc"], meta)
        n += 1
    # Redirect stubs at the former addresses. Not linked from any page.
    stub = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | {site}</title>'
            '<link rel="canonical" href="{to}"><meta http-equiv="refresh" content="0; url={to}">'
            '<meta name="robots" content="noindex"></head><body><p>This page has moved to <a href="{to}">{to}</a>.</p></body></html>\n')
    open("shea-selee-lineage.html", "w").write(stub.format(site=SH_SITE, to="shea/lineage.html"))
    open("profiles/jack-shea-1910.html", "w").write(stub.format(site=SH_SITE, to="../shea/profiles/jack-shea-1910.html"))
    for slug in ['ina-mae-selee-shea', 'norman-selee', 'gladys-smith-selee', 'peter-william-selee', 'mary-anna-ziegler-selee', 'johann-frederich-ziegler', 'catherine-layer-ziegler']:
        open(f"shea/profiles/{slug}.html", "w").write(stub.format(site=SH_SITE, to=f"../../selee/profiles/{slug}.html"))
    print("shea_section:", n, "pages built")

sh_build()
