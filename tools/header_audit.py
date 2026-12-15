#!/usr/bin/env python3
"""Header audit for every built profile page (added Dec 13, 2026). Run from the repo root, after the build:

    python3 tools/header_audit.py [ROOT]        exit status 1 when any profile header deviates

The one header standard (see HANDOFF.md, "Profile header standard"):
  1. kicker, then the h1 (name plus life years in parentheses when known), then the places sub-line,
     then the era-span bar, in that order, all inside <header>.
  2. At most ONE service icon (musket or pistol; sabre for a later war), inside the h1, and only when the person has a
     service record (data/rw_service.json or data/ws_service.json). None in the sub-line, and no other icon, flag or image in the header
     besides the crest.
  3. The sub-line (a plain <div>) shows the places from the profile's dates/places line. When the h1
     already carries life years it holds no year at all, so dates appear once. It is present whenever the
     data has places, and absent when it has none.
  4. The era-span bar appears exactly once whenever the birth and death years are known (from the h1, or
     else from the dates line), and its aria-label states those years. A profile whose meta has
     "era_span": false is a deliberate opt-out and must have no bar.
Redirect stubs are skipped. build_pages.py runs this at the end of every build and fails on a deviation
(set HEADER_AUDIT=warn to print without failing)."""
import re, os, sys, json, glob

YEAR = r"(?:1[5-9]|20)\d\d"
DASH = r"(?:&ndash;|&#8211;|\u2013|\u2014|-)"
MID = re.compile(r"\s*(?:&middot;|\u00b7)\s*")


def _text(h):
    return re.sub(r"<[^>]+>", "", h)


def h1_years(h1):
    for grp in re.findall(r"\(([^()]*)\)", _text(h1)):
        if "harvard" in grp.lower():
            continue
        m = re.fullmatch(r"\s*(?:c\.\s*|ca\.\s*)?(" + YEAR + r")\s*" + DASH + r"\s*(?:c\.\s*|ca\.\s*)?(" + YEAR + r")\s*", grp)
        if m and int(m.group(2)) > int(m.group(1)):
            return int(m.group(1)), int(m.group(2))
    return None


def meta_of(root, slug):
    f = os.path.join(root, "data", "profiles", slug + ".html")
    if not os.path.exists(f):
        return {}
    m = re.match(r"<!--meta (.*) -->", open(f, encoding="utf-8").readline())
    return json.loads(m.group(1)) if m else {}


def expected_places(meta, h1):
    sub = meta.get("sub", "") or ""
    if h1_years(h1) is None:
        return sub.strip() or None    # kept unchanged when the h1 has no life years
    parts = MID.split(sub, maxsplit=1)
    if len(parts) == 2:
        return parts[1].strip() or None
    return None if re.search(r"\b" + YEAR + r"\b", sub) else (sub.strip() or None)


def audit_page(root, path, rw):
    """Return a list of deviation strings for one built profile page."""
    slug = os.path.basename(path)[:-5]
    html = open(path, encoding="utf-8").read()
    if 'http-equiv="refresh"' in html:
        return None
    out = []
    hm = re.search(r"<header\b[^>]*>(.*?)</header>", html, re.S)
    if not hm:
        return ["no <header>"]
    hd = hm.group(1)
    h1m = re.search(r"<h1>(.*?)</h1>", hd, re.S)
    if not h1m:
        return ["no <h1> in the header"]
    h1 = h1m.group(1)
    meta = meta_of(root, slug)

    # order: kicker, h1, sub-line, era-span
    order = []
    for m in re.finditer(r'<div class="kicker">|<h1>|<div class="era-span"|<div>', hd):
        t = m.group(0)
        order.append("kicker" if "kicker" in t else "h1" if t == "<h1>" else "era" if "era-span" in t else "sub")
    want = ["kicker", "h1"] + (["sub"] if "sub" in order else []) + (["era"] if "era" in order else [])
    if order != want:
        out.append("header parts out of order or repeated: " + ",".join(order))

    # icons
    icons_h1 = len(re.findall(r'class="rw-icon"', h1))
    icons_all = len(re.findall(r'class="rw-icon"', hd))
    has_service = slug in rw
    if icons_all > 1:
        out.append(f"{icons_all} service icons in the header (max 1)")
    if icons_all != icons_h1:
        out.append("service icon outside the h1")
    if has_service and icons_h1 == 0:
        out.append("has a service record but no icon in the h1")
    if not has_service and icons_all:
        out.append("service icon but no service record")
    if 'review-flag' in hd:
        out.append("review-flag glyph in the header (looks like a second icon)")
    rest = re.sub(r'<svg class="crest".*?</svg>', "", hd, flags=re.S)
    rest = re.sub(r'<img class="rw-icon"[^>]*>', "", rest)
    if re.search(r"<(?:img|svg|picture|i)\b", rest):
        out.append("extra image or icon in the header")

    # sub-line
    subm = re.search(r"</h1>.*?<div>(.*?)</div>", hd, re.S)
    sub_html = subm.group(1).strip() if subm else None
    yrs = h1_years(h1)
    want_places = expected_places(meta, h1) if meta else None
    if sub_html is not None:
        if 'rw-icon' in sub_html:
            out.append("service icon in the sub-line")
        if yrs and re.search(r"\b" + YEAR + r"\b", _text(sub_html)):
            out.append("sub-line repeats years the h1 already shows: " + _text(sub_html)[:60])
        if not _text(sub_html).strip():
            out.append("empty sub-line")
    if meta:
        if want_places and sub_html is None:
            out.append("places missing from the header: " + want_places[:60])
        if not want_places and sub_html is not None and _text(sub_html).strip():
            out.append("sub-line present but data has no places to show")

    # era-span
    bars = re.findall(r'<div class="era-span"[^>]*aria-label="([^"]*)"', hd)
    exp = yrs
    es = meta.get("era_span")
    if isinstance(es, dict):
        try:
            exp = (int(es["born"]), int(es["died"]))   # an explicit era_span in the meta wins
        except (KeyError, TypeError, ValueError):
            exp = None                                  # a year is unknown (null): no bar
    if exp is None and meta:
        parts = re.split(r"\s*" + DASH + r"\s*", MID.split(meta.get("sub", "") or "")[0])
        if len(parts) == 2:
            a, b = (re.findall(YEAR, parts[0]), re.findall(YEAR, parts[1]))
            if len(a) == 1 and len(b) == 1:
                def _ns(y, part):   # Old Style double date 1742/3 is read as the new-style year 1743
                    m = re.search(y + r"/(\d{1,2})\b", part)
                    return int(y) + 1 if m and m.group(1) == str(int(y) + 1)[-len(m.group(1)):] else int(y)
                a, b = [str(_ns(a[0], parts[0]))], [str(_ns(b[0], parts[1]))]
            if len(a) == 1 and len(b) == 1 and int(b[0]) > int(a[0]) and not re.search(r"\?|after|before|living|not|class of|fl\.|flourished|ordained", parts[0] + parts[1], re.I):
                exp = (int(a[0]), int(b[0]))
    if isinstance(es, dict) and exp and yrs and exp != yrs:
        out.append(f"meta era_span {exp[0]}-{exp[1]} disagrees with the h1 years {yrs[0]}-{yrs[1]}")
    opt_out = meta.get("era_span") is False or (isinstance(es, dict) and exp is None)
    if len(bars) > 1:
        out.append(f"{len(bars)} era-span bars")
    if opt_out:
        if bars:
            out.append("era-span bar present but the profile opts out")
    elif exp:
        if not bars:
            out.append(f"era-span bar missing (years known: {exp[0]}-{exp[1]})")
        elif f"Lived {exp[0]} to {exp[1]}." not in bars[0]:
            out.append(f"era-span years differ from the h1 ({exp[0]}-{exp[1]}): {bars[0][:40]}")
    elif bars and yrs is None and not meta.get("era_span"):
        out.append("era-span bar present but no known years")
    return out


def audit(root="."):
    rw = dict(json.load(open(os.path.join(root, "data", "rw_service.json"))))
    _ws = os.path.join(root, "data", "ws_service.json")      # later-war service (sabre icon), same one-icon rule
    if os.path.exists(_ws):
        for _s in json.load(open(_ws)):
            rw.setdefault(_s, "sabre")
    for rec in json.load(open(os.path.join(root, "data", "people.json"))):
        if rec.get("rw"):
            rw.setdefault(rec["slug"], rec["rw"])
    bad, checked, optouts = {}, 0, []
    for path in sorted(glob.glob(os.path.join(root, "profiles", "*.html"))):
        r = audit_page(root, path, rw)
        if r is None:
            continue
        checked += 1
        if r:
            bad[os.path.basename(path)[:-5]] = r
        _es = meta_of(root, os.path.basename(path)[:-5]).get("era_span")
        if _es is False or (isinstance(_es, dict) and not all(isinstance(_es.get(k), int) for k in ("born", "died"))):
            optouts.append(os.path.basename(path)[:-5])
    return checked, bad, optouts


def no_picture(root="."):
    """Profiles whose body has no picture (the old review-flag rule); a warning, not a header deviation."""
    out = []
    for path in sorted(glob.glob(os.path.join(root, "profiles", "*.html"))):
        h = open(path, encoding="utf-8").read()
        if 'http-equiv="refresh"' in h or "<main>" not in h:
            continue
        if not re.search(r"<img(?![^>]*rw-icon)", h[h.find("<main>"):]):
            out.append(os.path.basename(path)[:-5])
    return out


def main(root="."):
    checked, bad, optouts = audit(root)
    nopic = no_picture(root)
    print(f"header_audit: {checked} profiles checked, {len(bad)} deviate; era-span opt-outs: {', '.join(optouts) or 'none'}")
    for slug, why in bad.items():
        for w in why:
            print(f"  HEADER DEVIATION  {slug}: {w}")
    if nopic:
        print(f"  WARNING  {len(nopic)} profile(s) have no picture: " + ", ".join(nopic))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
