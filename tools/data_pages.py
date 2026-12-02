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


def era_span_html(meta):
    """Thin lifespan bar for the profile header. Renders only when meta includes era_span."""
    es = meta.get("era_span") if meta else None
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
        f'<span class="era-span-year" aria-hidden="true">{born}</span>'
        f'<span class="era-span-track" aria-hidden="true">{war}</span>'
        f'<span class="era-span-year" aria-hidden="true">{died}</span>'
        f'</div>'
    )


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
                h = re.sub(r'(<header[^>]*>.*?<h1>).*?(</h1>)(.*?\n\s*<div>).*?(</div>)',
                           lambda mo: mo.group(1) + m["h1"] + mo.group(2) + mo.group(3) + m["sub"] + mo.group(4), h, count=1, flags=re.S)
        if path.startswith("profiles/"):   # review flag: profile pages with no picture (same rule as site_nav)
            h = h.replace('<span class="review-flag" title="Flagged for review" aria-hidden="true"></span>', "", 1)
            if path[9:-5] in DP_FLAGGED or path in SN_FLAGGED or not re.search(r"<img(?![^>]*rw-icon)", h[h.find("<main>"):]):
                h = re.sub(r"(<header[^>]*>.*?</h1>)", r'\1<span class="review-flag" title="Flagged for review" aria-hidden="true"></span>', h, count=1, flags=re.S)

        # Optional era-span bar, only when the profile meta opts in.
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
