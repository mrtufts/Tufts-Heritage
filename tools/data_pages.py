"""Pages rendered from data (the central renderer's input).
- data/profiles/<slug>.html : one file per person. First line <!--meta {...}--> holds the page title,
  kicker, heading and dates line; the rest is the page body in the standard section order.
- data/pages/<path>.html     : the body of a non-profile page whose content is kept as data.
build_pages.py writes every page's shell (head, header, nav, footer) as before, then dp_apply_main()
puts the data body into <main>; profile_format then fixes the section order and the menu.
data/people.json is data too: it is no longer rebuilt from the scripts."""
import os, re, json

DP_PROFILES = "data/profiles"
DP_PAGES = "data/pages"
DP_PEOPLE_TEXT = open("data/people.json").read()
DP_PEOPLE = json.loads(DP_PEOPLE_TEXT)
DP_FLAGGED = set(json.load(open("data/review-flagged.json")))


def h1_life_years(h1):
    """(born, died) from a life-years parenthesis in the h1, e.g. "Name (1728–1797)"; None when the h1
    has no complete pair of years (a Harvard class year, "b. 1757" or "d. 1800" alone do not count)."""
    t = re.sub(r"<[^>]+>", "", h1 or "")
    for grp in re.findall(r"\(([^()]*)\)", t):
        if "harvard" in grp.lower():
            continue
        m = re.fullmatch(r"\s*(?:c\.\s*|ca\.\s*)?((?:1[5-9]|20)\d\d)\s*(?:&ndash;|&#8211;|\u2013|\u2014|-)\s*(?:c\.\s*|ca\.\s*)?((?:1[5-9]|20)\d\d)\s*", grp)
        if m and int(m.group(2)) > int(m.group(1)):
            return {"born": int(m.group(1)), "died": int(m.group(2))}
    return None


def era_span_html(meta):
    """Thin lifespan bar for the profile header. Uses meta era_span when present; otherwise derives
    the birth and death years from the profile's dates line (meta "sub") (Dec 9, 2026)."""
    es = meta.get("era_span") if meta else None
    if es is False:   # explicit opt-out: no bar (e.g. death year unconfirmed)
        return ""
    if es is None and meta:
        # The h1's life years come first, so the bar always agrees with the heading (Old Style double dates
        # such as 1703/4 print the Kinsmen year in the h1); then the dates line (Dec 13, 2026).
        es = h1_life_years(meta.get("h1", "")) or era_span_from_dates(meta.get("sub", ""))
    if not isinstance(es, dict) or "born" not in es or "died" not in es:
        return ""
    try:
        born = int(es["born"])
        died = int(es["died"])
    except (TypeError, ValueError):
        return ""
    span = died - born
    if span <= 0:
        return ""
    war_start = int(es.get("war_start", 1775))
    war_end = int(es.get("war_end", 1783))
    ws = max(born, min(died, war_start))
    we = max(born, min(died, war_end))
    if we > ws:
        left = (ws - born) / span * 100
        width = (we - ws) / span * 100
        war = f'<span class="era-span-war" style="left:{left:.2f}%;width:{width:.2f}%"></span>'
        label = f"Lived {born} to {died}. Revolutionary War years {war_start} to {war_end} marked."
    else:
        war = ""
        label = f"Lived {born} to {died}."
    return (
        f'<div class="era-span" role="img" aria-label="{label}">'
        f'<span class="visually-hidden">{label}</span>'
        f'<span class="era-span-track" aria-hidden="true">{war}</span>'
        f'</div>'
    )


_ES_DASH = r"\s*(?:&ndash;|&#8211;|&mdash;|\u2013|\u2014|-)\s*"
_ES_BAD = re.compile(r"\?|\bafter\b|\bbefore\b|\b(?:fl\.|flourished)\b|\bliving\b|\bnot\b|\bpending\b|\balarm\b|\bclass of\b|\bordained\b", re.I)
_ES_OK_PREFIX = re.compile(r"^(?:\[?\s*)?(?:(?:b\.|bp\.|baptized|born|died|d\.|c\.|ca\.|abt\.?|about)\s*)*", re.I)


def _es_year(part):
    """Year from one side of a dates line, or None when missing, uncertain or ambiguous."""
    t = part.strip().rstrip("]").strip()
    if not t or _ES_BAD.search(t):
        return None
    if re.search(r"\b(?:after|before|fl\.|flourished|living|not|pending|alarm|class of|ordained)\b", t, re.I):
        return None
    # a parenthetical that gives another year (e.g. "(Wild: 1836)") is a conflict: skip
    if any(re.search(r"\b(?:1[5-9]|20)\d\d\b", x) for x in re.findall(r"\(([^)]*)\)", t)):
        return None
    years = re.findall(r"\b(?:1[5-9]|20)\d\d\b", t)
    if len(years) != 1:
        return None   # none, or two alternatives joined by "or"
    y = int(years[0])
    m = re.search(r"\b" + years[0] + r"/(\d{1,2})\b", t)   # Old Style double date, e.g. 1703/4
    if m:
        suf = m.group(1)
        if suf == str(y + 1)[-len(suf):]:
            y += 1
        else:
            return None
    # anything left after removing the date itself must be an allowed qualifier (c., about, b., bp. ...)
    rest = re.sub(r"\b" + years[0] + r"(?:/\d{1,2})?\b", " ", t, count=1)
    rest = _ES_OK_PREFIX.sub("", rest, count=1)
    rest = re.sub(r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept|Sep|Oct|Nov|Dec)\b\.?", " ", rest, flags=re.I)
    rest = re.sub(r"\b\d{1,2}\b", " ", rest)
    rest = re.sub(r"\bor\b", " ", rest)   # day-level "15 or 16 August 1817"; year-level "or" already caught above
    if rest.strip(" ,.;[]"):
        return None
    return y


def era_span_from_dates(sub):
    """Derive {"born": y, "died": y} from a profile dates line such as
    "January 16, 1703/4 – June 11, 1769 · Charlestown"; None when either year is unknown."""
    if not sub:
        return None
    dates = re.split(r"\s*(?:&middot;|\u00b7)\s*", sub)[0]
    parts = re.split(_ES_DASH, dates)
    if len(parts) != 2:
        return None
    b, d = _es_year(parts[0]), _es_year(parts[1])
    if b is None or d is None or d <= b:
        return None
    return {"born": b, "died": d}



_HDR_SEP = re.compile(r"\s*(?:&middot;|\u00b7)\s*")

def header_sub_line(h1, sub):
    """Profile header sub-line (Dec 12, 2026): when the h1 already carries the life years, as a
    parenthesised year such as "(1728-1797)" or "(b. 1757)" (a Harvard class year does not count),
    the sub-line shows only the places, so the dates appear once. Otherwise the sub-line is kept
    unchanged. Returns the places text, or None when nothing is left to show."""
    if not any(re.search(r"\b(?:1[5-9]|20)\d\d\b", p) and "harvard" not in p.lower()
               for p in re.findall(r"\(([^()]*)\)", h1 or "")):
        return sub
    parts = re.split(_HDR_SEP, sub or "", maxsplit=1)
    if len(parts) == 2:
        places = parts[1].strip()
    elif re.search(r"\b(?:1[5-9]|20)\d\d\b", sub or ""):
        places = ""                      # a dates-only line: the h1 already has them
    else:
        places = (sub or "").strip()     # a places-only line (new profiles): keep it
    return places or None


def dp_meta(slug):
    first = open(f"{DP_PROFILES}/{slug}.html").readline()
    m = re.match(r"<!--meta (.*) -->", first)
    return json.loads(m.group(1)) if m else {}

def dp_body(path):
    if path.startswith("profiles/"):
        f = f"{DP_PROFILES}/{path[len('profiles/'):]}"
        txt = open(f).read()
        return txt.split("\n", 1)[1] if txt.startswith("<!--meta") else txt
    return open(f"{DP_PAGES}/{path}").read()

def dp_profile_slugs():
    return sorted(f[:-5] for f in os.listdir(DP_PROFILES) if f.endswith(".html"))

def dp_fill_profiles():
    """Give every data profile an entry in PROFILES (for the lists and indexes the core scripts build)."""
    have = {p["slug"] for p in PROFILES}
    for rec in DP_PEOPLE:
        s = rec["slug"]
        if s in have or not os.path.exists(f"{DP_PROFILES}/{s}.html"):
            continue
        m = dp_meta(s)
        k = re.sub(r"^The Revolution\s*(?:&middot;|·)\s*", "", m.get("kicker", ""))
        k = re.sub(r"\s*Profile$", "", k).strip()
        sub = m.get("sub", "")
        dates = re.split(r"\s*(?:&middot;|·)\s*", sub)[0] if sub else ""
        PROFILES.append(dict(slug=s, name=rec["name"], dates=dates, town=rec.get("town", ""), born=rec.get("born", ""),
                             died=rec.get("died", ""), era=rec.get("era", ""), line=rec.get("line", ""), kicker=k,
                             bio="", service="", family="", unverified=""))
        if rec.get("rw"): RW_SERVICE.setdefault(s, rec["rw"])
    for rec in DP_PEOPLE:
        if rec.get("rw"): RW_SERVICE.setdefault(rec["slug"], rec["rw"])

def dp_restore_people():
    """people.json is source data: undo the rewrite content.py makes from PROFILES."""
    open("data/people.json", "w").write(DP_PEOPLE_TEXT)

def dp_apply_main():
    paths = [f"profiles/{s}.html" for s in dp_profile_slugs()]
    for root, _, files in os.walk(DP_PAGES):
        for f in files:
            paths.append(os.path.relpath(os.path.join(root, f), DP_PAGES))
    n = 0
    for path in paths:
        if not os.path.exists(path): continue
        h = open(path).read()
        i, j = h.find("<main>"), h.find("</main>")
        if i < 0 or j < 0 or 'http-equiv="refresh"' in h: continue
        pre = "../" * path.count("/")
        body = rewrite_media_html(dp_body(path).replace("{P}", pre))
        h = h[:i + 6] + "\n" + body + "\n" + h[j:]
        if path.startswith("profiles/"):   # header from the person's data file
            m = dp_meta(path[9:-5])
            if m:
                h = re.sub(r"<title>.*?</title>", lambda _: f"<title>{m['title']}</title>", h, count=1, flags=re.S)
                h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda mo: mo.group(1) + m["desc"], h)
                h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda mo: mo.group(1) + m["title"], h)
                h = re.sub(r'(<div class="kicker">).*?(</div>)', lambda mo: mo.group(1) + m["kicker"] + mo.group(2), h, count=1, flags=re.S)
                _subline = header_sub_line(m["h1"], m.get("sub", ""))
                if _subline is None:   # no places to show: drop the sub-line div
                    h = re.sub(r'(<header[^>]*>.*?<h1>).*?(</h1>)(.*?)\n\s*<div>.*?</div>',
                               lambda mo: mo.group(1) + m["h1"] + mo.group(2) + mo.group(3), h, count=1, flags=re.S)
                else:
                    h = re.sub(r'(<header[^>]*>.*?<h1>).*?(</h1>)(.*?\n\s*<div>).*?(</div>)',
                               lambda mo: mo.group(1) + m["h1"] + mo.group(2) + mo.group(3) + _subline + mo.group(4), h, count=1, flags=re.S)
        # The gold "flagged for review" glyph is no longer drawn in any header: it looked like a second
        # service icon beside the name (Dec 13, 2026). Pages needing review are listed by header_audit.py.
        h = re.sub(r'<span class="review-flag"[^>]*></span>', "", h)

        # Era-span bar: from meta era_span, else the dates line, else the h1 life years (opt-out: era_span false).
        h = re.sub(r'\s*<div class="era-span"[^>]*>.*?</div>(?=\s*</header>)', '', h, count=1, flags=re.S)
        _bar = era_span_html(m if path.startswith("profiles/") else None)
        if _bar:
            h = re.sub(r'(</header>)', '\n  ' + _bar + r'\n</header>', h, count=1)

        open(path, "w").write(rewrite_media_html(RW_apply(h, pre, path))); n += 1
    print("data_pages:", n, "pages from data")

def dp_write_redirects():
    """data/redirects/<slug>.html: profiles merged into another page; written as-is."""
    d = "data/redirects"
    for f in os.listdir(d):
        if f.endswith(".html"):
            open(f"profiles/{f}", "w").write(open(f"{d}/{f}").read())
