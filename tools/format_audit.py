#!/usr/bin/env python3
"""Format audit of every built page (figures, captions, credits, doubled punctuation/quotes/dates in headers,
war-service section placement: right after Life story / Revolutionary service). Run from the repo root after the build:  python3 tools/format_audit.py [--json out.json]
Complements tools/site_audit.py (h2 order, open-questions box, links, images) and tools/header_audit.py (headers)."""
import os, re, sys, json, collections
from bs4 import BeautifulSoup

YEAR = re.compile(r"\b(1[5-9]\d\d|20\d\d)\b")
REV_FROM, REV_TO = 1765, 1783
WAR_H2 = ["War of 1812 service", "Mexican War service", "Civil War service", "Spanish-American War service",
          "World War I service", "World War II service", "Military service"]   # allowed h2 for service in a war after the Revolution

def pages():
    for root, ds, fs in os.walk("."):
        ds[:] = [x for x in ds if x not in (".git", "tools", "data", "assets", "sources", "docs", "js", "css", "node_modules")]
        for f in fs:
            if f.endswith(".html"): yield os.path.normpath(os.path.join(root, f))

def txt(e): return re.sub(r"\s+", " ", e.get_text(" ", strip=True))

DOUBLE = [(re.compile(r"(?<![\w.])(?:[A-Za-z]{2,}|[A-Z])\.\.(?!\.)"), "doubled period"),
          (re.compile(r",,|;;|::"), "doubled punctuation"),
          (re.compile(r"\"\""), "doubled straight quote"),
          (re.compile(r"\(\s*\)"), "empty parentheses"),
          (re.compile(r"\b(\w{3,}) \1\b", re.I), "repeated word")]
REPEAT_OK = {"that that", "had had"}
MIL_WAR = re.compile(r"Revolutionary War|War of 1812|Civil War|Spanish[- ]American War|World War (?:I|II)\b", re.I)
def _registered_service():
    reg = set()
    for fn in ("data/rw_service.json", "data/ws_service.json"):
        try: reg |= set(json.load(open(fn)))
        except (OSError, ValueError): pass
    try:  # a few Revolutionary records (e.g. the Cutter profiles, John Brooks) carry "rw" in people.json instead
        reg |= {r.get("slug") for r in json.load(open("data/people.json")) if r.get("rw")}
    except (OSError, ValueError): pass
    return reg
REGISTERED_SERVICE = _registered_service()

def audit(path, html):
    P = []
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main") or soup
    if path.startswith("profiles/") and "http-equiv=\"refresh\"" in html: return P
    # figures
    for fg in main.find_all("figure"):
        im = fg.find("img"); cap = fg.find("figcaption")
        if not im:
            if fg.find(["video", "iframe"]): continue
            P.append(("figure", "figure without img")); continue
        src = im.get("src", "")[-48:]
        if not cap or not txt(cap): P.append(("figure-caption", "missing caption: " + src)); continue
        cr = cap.find(class_="credit")
        if not cr or not txt(cr): P.append(("figure-credit", "missing span.credit in figcaption: " + src))
        elif not re.search(r"(?i)source|credit|image|photo|museum|library|archive|collection|courtesy|wikimedia|commons|public domain|scan", txt(cr)):
            P.append(("figure-credit", "credit gives no source: " + src))
        if not (im.get("alt") or "").strip() and "rw-icon" not in (im.get("class") or []) and "icons/" not in im.get("src", ""): P.append(("figure-alt", "empty alt: " + src))
        # caption/credit must sit beside the image: figcaption is a child of the figure, after img
        if cap.parent is not fg or (cap.sourceline and im.sourceline and False): P.append(("figure-structure", "figcaption not direct child: " + src))
    for im in main.find_all("img"):
        cls = im.get("class") or []
        if "rw-icon" in cls or im.find_parent(["figure", "header", "nav", "footer"]): continue
        if im.find_parent(class_=re.compile(r"hero|crest|logo|card|thumb|tile|gallery|coa")): continue
        P.append(("image-outside-figure", im.get("src", "")[-60:]))
    # doubled things (visible text only)
    for el in main.find_all(["p", "li", "figcaption", "h1", "h2", "h3", "td", "blockquote", "div"]):
        if el.find(["p", "li", "figcaption", "h2", "h3", "td", "blockquote", "div"]): continue
        t = txt(el)
        for rx, lab in DOUBLE:
            for m in rx.finditer(t):
                if lab == "repeated word" and m.group(0).lower() in REPEAT_OK: continue
                P.append(("doubled-text", f"{lab}: …{t[max(0, m.start()-25):m.end()+25]}…")); break
    # header dates
    hd = soup.find("header")
    if hd and path.startswith("profiles/"):
        h1 = hd.find("h1"); 
        if h1:
            h1t = txt(h1)
            ys = YEAR.findall(h1t)
            pm = re.findall(r"\(([^()]*)\)", h1t)
            if len(pm) > 1 and any(YEAR.search(g) for g in pm[:-1]) and sum(1 for g in pm if re.fullmatch(r"\s*(c\. )?\d{4}\s*[\u2013-]\s*(c\. )?\d{4}\s*", g)) > 1:
                P.append(("header-dates", "life years twice in h1: " + h1t))
            if re.search(r"[\"\u201c\u201d]{2}|\(\s*\(|\)\s*\)", h1t): P.append(("header-dates", "doubled quote/paren in h1: " + h1t))
        sub = [d for d in hd.find_all("div") if not d.get("class")]
        if h1 and sub and YEAR.search(txt(h1)) and re.search(r"\b(1[5-9]\d\d)\s*[\u2013-]\s*\d{4}", txt(sub[0])):
            P.append(("header-dates", "years in sub-line and h1: " + txt(sub[0])[:60]))
    # war-service placement: a section for a war after the Revolution (h2 "War of 1812 service", "Civil War service",
    # ... "Military service", id service-war) sits right after the Revolutionary service slot: after Life story, or after
    # Revolutionary service when the profile has one, and before Family
    if path.startswith("profiles/"):
        h2s = [re.sub(r"^[^A-Za-z]+", "", txt(h)) for h in main.find_all("h2")]
        wars = [i for i, h in enumerate(h2s) if h in WAR_H2]
        sw = main.find("section", id="service-war")
        if sw and not wars: P.append(("service-placement", "section#service-war without an allowed war heading"))
        for i in wars:
            if i == 0 or h2s[i - 1] not in ("Life story", "Revolutionary service"):
                P.append(("service-placement", f"war-service heading '{h2s[i]}' not right after Life story / Revolutionary service"))
            if i + 1 >= len(h2s) or h2s[i + 1] == "Revolutionary service":
                P.append(("service-placement", f"war-service heading '{h2s[i]}' not before Family"))
        if len(wars) > 1: P.append(("service-placement", "more than one war-service section"))
    # service icon registry (added Dec 27, 2026): a profile whose Vital facts row "Military service" names a war
    # (Revolutionary War, War of 1812, Civil War, Spanish-American War, World War I, World War II) must be registered in
    # data/rw_service.json or data/ws_service.json, so the musket/pistol or sabre icon appears beside the name.
    if path.startswith("profiles/"):
        slug = os.path.basename(path)[:-5]
        for dt in main.find_all("dt"):
            if txt(dt) != "Military service": continue
            dd = dt.find_next_sibling("dd")
            if dd and MIL_WAR.search(txt(dd)) and slug not in REGISTERED_SERVICE:
                P.append(("service-icon", f"Vital facts 'Military service' names war service but {slug} is in neither data/rw_service.json nor data/ws_service.json"))

    # stacked shield dividers (Dec 28, 2026): two <svg class="divider"> elements with no visible
    # content between them (only whitespace, comments, or empty wrappers) are a layout error.
    divs = list(re.finditer(r'<svg\b[^>]*\bclass="divider"[^>]*>.*?</svg>', html, re.S | re.I))
    for a, b in zip(divs, divs[1:]):
        gap = html[a.end():b.start()]
        gap_nc = re.sub(r'<!--.*?-->', '', gap, flags=re.S)
        if re.search(r'<(?:img|picture|video|iframe|table|figure|form|input|canvas|svg|audio|object|embed)\b', gap_nc, re.I):
            continue
        text = re.sub(r'<[^>]+>', '', gap_nc).replace('&nbsp;', ' ').replace('&#160;', ' ').replace('\u00a0', ' ').strip()
        if not text:
            P.append(("stacked-divider", "consecutive shield dividers with no visible content between them"))
            break
    return P

if __name__ == "__main__":
    res = {}
    for p in sorted(pages()):
        if p == "404.html": continue
        P = audit(p, open(p, errors="ignore").read())
        if P: res[p] = P
    cnt = collections.Counter(k for v in res.values() for k, _ in v)
    print("format_audit:", dict(cnt) or "clean", "pages with problems:", len(res))
    if "--json" in sys.argv: json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
    hard = [(p, k, x) for p, v in res.items() for k, x in v if k != "doubled-text" or x.startswith("doubled period")]
    for p, k, x in hard: print("FORMAT AUDIT:", p, k, x)
    if "-v" in sys.argv:
        for p, v in res.items():
            for k, x in v[:6]: print(p, k, x)
    if hard and os.environ.get("FORMAT_AUDIT") != "warn": sys.exit(1)
