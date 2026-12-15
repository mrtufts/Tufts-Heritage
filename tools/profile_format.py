"""Central profile renderer (new section order).
Runs after all older passes: parses each finished profile's <main>, sorts every
block into the fixed order, merges Unverified flags into one Open questions box,
and removes exact repeats. Nothing is rewritten; blocks are moved or de-duplicated.
Order: Vital facts, Summary, Life story, Revolutionary service, [war service: War of 1812 / Civil War / Military], Family,
Artifacts and portraits, Further topics, Sources, Open questions, See also."""
import re, sys, os
from bs4 import BeautifulSoup, NavigableString

SUMMARY = {"narrative-summary", "summary"}
FAMILY = {"family", "spouses"}
SERVICE = {"service"}
SERVICE_WAR = {"service-war"}   # service in a war after the Revolution: h2 "War of 1812 service", "Civil War service", ... "Military service"
IDS = {"ids"}
UNV = {"unverified"}
ART = {"artifacts", "images", "letters-at-auction", "portraits", "pictures"}
FURTHER = {"learned-societies", "diaries", "kinsmen", "letters", "doctor-letters", "gazette",
           "harvard", "find-a-grave", "probate"}
SEE = {"links-resources", "related"}
INTERNAL_H3 = re.compile(r"related pages|genealogy|battles|places|this site", re.I)

def _norm(t):
    return re.sub(r"\s+", " ", t.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')).strip().lower()

def _sents(t):
    return [s for s in (_norm(x) for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\u201c\"(])", t)) if len(s) > 25]

def _key_title(el):
    if el.name == "details":
        sec = el.find("section")
        h2 = el.find("summary")
        title = h2.get_text(" ", strip=True) if h2 else ""
        key = (sec.get("id") if sec else None) or " ".join(sec.get("class", [])) if sec else ""
        return key, title, sec
    if el.name == "section":
        h2 = el.find("h2", recursive=False)
        title = h2.get_text(" ", strip=True) if h2 else ""
        if h2: h2.extract()
        key = el.get("id") or " ".join(el.get("class", []))
        return key, title, el
    return None, None, None

BOILER_P = re.compile(r"^(every source, record, map|other pages on this site that mention)")
NEWIDS = {"facts", "life", "family", "artifacts", "topics", "open-questions", "sources", "see-also"}

def _unformat(soup):
    """Turn an already-formatted <main> back into legacy blocks so a re-run is stable."""
    def mk(id_=None, title=None, bucket=None):
        t = soup.new_tag("section")
        if id_: t["id"] = id_
        if bucket: t["data-bucket"] = bucket
        if title:
            h = soup.new_tag("h2"); h.string = title; t.append(h)
        return t
    for sec in [c for c in soup.find_all("section", recursive=False) if c.get("id") in NEWIDS]:
        sid = sec["id"]; h2 = sec.find("h2", recursive=False)
        if h2: h2.extract()
        if sid == "facts":
            sec["id"] = "ids"; continue
        if sid == "open-questions":
            new = mk("unverified"); d = soup.new_tag("div", **{"class": "flag"}); new.append(d)
            for c in list(sec.contents): d.append(c)
            sec.replace_with(new); continue
        if sid in ("sources", "see-also"):
            sec["id"] = "links-resources" if sid == "sources" else "related"
            sec["data-bucket"] = "see"; continue
        base = {"life": "biography", "family": "family", "artifacts": "artifacts", "topics": None}[sid]
        out, cur = [], (mk(base, None, None) if base else None)
        if cur is not None: out.append(cur)
        for c in list(sec.contents):
            if getattr(c, "name", None) == "div" and c.get("id") == "biography" and sid == "life":
                for x in list(c.contents): cur.append(x)
            elif getattr(c, "name", None) == "div" and "subtopic" in (c.get("class") or []):
                h = c.find("h3", recursive=False); title = h.extract().get_text(" ", strip=True) if h else ""
                for h4 in c.find_all("h4"): h4.name = "h3"
                cur = mk(c.get("id"), title, c.get("data-bucket"))
                for x in list(c.contents): cur.append(x)
                out.append(cur)
            else:
                if cur is None:
                    cur = mk(None, None, "further"); out.append(cur)
                cur.append(c)
        for o in reversed(out): sec.insert_after(o)
        sec.decompose()

SP_RE = re.compile(r"((?:First |Second |Third |Fourth )?(?:[Ww]ife|[Hh]usband|[Ss]pouse)s?: .*?\.)(?=\s+(?:[A-Z][A-Za-z ,]{0,30}):|\s*$)", re.S)
def _fold_spouses(fam, spsec, new):
    lis = spsec.find_all("li")
    if not lis: return
    for p in fam.find_all("p"):
        if "relatives" in (p.get("class") or []): continue
        h = p.decode_contents()
        changed = False
        for m in list(SP_RE.finditer(h)):
            seg = m.group(1); segsoup = BeautifulSoup(seg, "html.parser"); segtxt = segsoup.get_text(" ")
            nums = set(re.findall(r"\d+", segtxt))
            words = {w for w in re.findall(r"[A-Za-z]{4,}", segtxt) if w.lower() not in
                     ("wife", "husband", "spouse", "first", "second", "third", "fourth", "married", "daughter", "son", "widow")}
            for li in lis:
                lt = li.get_text(" ")
                st = li.find(["strong", "a"])
                if st and any(w in st.get_text() for w in re.findall(r"[A-Z][a-z]{2,}", segtxt)) \
                        and nums <= set(re.findall(r"\d+", lt)) and all(w in lt for w in words):
                    a = segsoup.find("a")
                    if a and st and st.name == "strong" and not st.find("a"):
                        a2 = new("a", href=a["href"]); st.wrap(a2)
                    h = h.replace(seg, "", 1); changed = True
                    break
        if changed:
            h = re.sub(r"\s{2,}", " ", h).strip()
            p.clear()
            for c in list(BeautifulSoup(h, "html.parser").contents): p.append(c)
            if not p.get_text(strip=True): p.decompose()

WAR_H2 = ["War of 1812 service", "Mexican War service", "Civil War service", "Spanish-American War service",
          "World War I service", "World War II service", "Military service"]
ALLOWED_H2 = ["Summary", "Life story", "Revolutionary service"] + WAR_H2 + ["Family", "Artifacts and portraits",
              "Further topics", "Sources", "Open questions", "See also", "Vital facts"]
ART_TITLE = re.compile(r"artifact|portrait|letters and papers|auction|relic|photograph|likeness|silhouette|\bimages?\b", re.I)

def h2_ok(title):
    return re.sub(r"^[^A-Za-z]+", "", title or "").strip() in ALLOWED_H2

def _slugid(t):
    return "x-" + re.sub(r"[^a-z0-9]+", "-", _norm(t)).strip("-")[:50]

def _extract_strays(soup):
    """Any h2 nested inside a top-level block (old research-pass sections) is lifted out
    into its own legacy section: artifact-type titles go to Artifacts and portraits,
    everything else to Further topics (rendered as an h3 subtopic there)."""
    for top in [c for c in soup.contents if getattr(c, "name", None)]:
        anchor = top
        while True:
            own = top.find("h2", recursive=False) if top.name == "section" else None
            h2 = next((h for h in top.find_all("h2") if h is not own), None)
            if h2 is None: break
            title = h2.get_text(" ", strip=True)
            par = h2.parent
            if par is not top and par.name in ("section", "div") and par.find("h2") is h2 \
                    and not (par.get("id") in ("biography",) or "subtopic" in (par.get("class") or [])):
                h2.extract(); block = list(par.contents); par.extract(); keep_id = par.get("id")
            else:
                keep_id = None
                block = []
                for sib in list(h2.next_siblings):
                    if getattr(sib, "name", None) == "h2" or (getattr(sib, "name", None) in ("section", "div") and sib.find("h2")): break
                    block.append(sib.extract())
                h2.extract()
            plain = re.sub(r"^[^A-Za-z]+", "", title).strip().lower()
            if plain in ("artifacts", "artifacts and portraits"):
                sid, bucket, ttl = "artifacts", "art", None
            elif ART_TITLE.search(title):
                sid, bucket, ttl = keep_id or _slugid(title), "art", title
            else:
                sid, bucket, ttl = keep_id or _slugid(title), "further", title
            sec = soup.new_tag("section", id=sid); sec["data-bucket"] = bucket
            if ttl:
                hh = soup.new_tag("h2"); hh.string = ttl; sec.append(hh)
            for c in block: sec.append(c)
            anchor.insert_after(sec); anchor = sec

ICON_DUP = re.compile(r'(<img[^>]*class="rw-icon"[^>]*>)(\s*)\1')
def _enforce_h2(html):
    """Last line of defence: any unknown h2 left in <main> becomes an h3; doubled service icons collapse."""
    html = ICON_DUP.sub(r"\1", html)
    i, j = html.find("<main>"), html.find("</main>")
    if i < 0 or j < 0: return html
    m = BeautifulSoup(html[i + 6:j], "html.parser"); ch = False
    for h in m.find_all("h2"):
        if not h2_ok(h.get_text(" ", strip=True)): h.name = "h3"; ch = True
    return html[:i + 6] + str(m) + html[j:] if ch else html

def _format_once(html, slug):
    i, j = html.find("<main>"), html.find("</main>")
    if i < 0 or j < 0 or 'http-equiv="refresh"' in html:
        return html
    soup = BeautifulSoup(html[i + 6:j], "html.parser")
    _unformat(soup)
    _extract_strays(soup)
    S = BeautifulSoup("", "html.parser")
    def new(tag, **kw):
        t = S.new_tag(tag, **kw); return t
    b = {k: [] for k in ("top", "facts", "summary", "life", "service", "service2", "family", "art",
                         "further", "sources", "see", "foot")}
    flags, last, prev = [], "top", None
    for el in list(soup.contents):
        if isinstance(el, NavigableString):
            continue
        if el.name == "nav" and "toc" in (el.get("class") or []):
            fc = el.find("p", class_="sec-fold-controls")
            continue
        key, title, sec = _key_title(el)
        if sec is None:
            if el.name == "svg" or (el.name == "p" and el.find("a", href=re.compile(r"people\.html"))):
                b["foot"].append(el); continue
            if prev is not None and last != "see" and prev.get("id") != "unverified": prev.append(el)
            else: b["life"].append(el)
            continue
        k0 = key.split()[0] if key else ""
        prev = sec
        bk = sec.get("data-bucket")
        if bk == "art" and k0 not in ART: k0 = "artifacts-sub"; ART_SUB = True
        if bk == "further": k0 = k0 if k0 in FURTHER else "__further__"
        if bk == "see": k0 = k0 if k0 in SEE else "related"
        if bk == "life": k0 = "__life__"
        if key in SUMMARY or k0 in SUMMARY:
            b["summary"].append(sec); last = "summary"
        elif k0 == "biography":
            b["life"].insert(0, ("__bio__", sec)); last = "life"
        elif k0 in FAMILY:
            b["family"].append((title, sec)); last = "family"
        elif k0 in SERVICE:
            b["service"].append(sec); last = "service"
        elif k0 in SERVICE_WAR:
            b["service2"].append((title, sec)); last = "service2"
        elif k0 in IDS:
            b["facts"].append((title, sec)); last = "facts"
        elif k0 in UNV:
            b["sources"]  # flags gathered below
            b["further"].append(("__unv__", sec)); last = "further"
        elif k0 in ART or k0 == "artifacts-sub":
            b["art"].append((title, sec, k0)); last = "art"
        elif k0 in FURTHER or k0 == "__further__":
            b["further"].append((title, sec)); last = "further"
        elif k0 in SEE or k0 == "related":
            b["see"].append((title, sec)); last = "see"
        else:
            b["life"].append((title, sec)); last = "life"
    out = BeautifulSoup("", "html.parser")
    def section(id_, h, cls=None):
        s = new("section", id=id_)
        if cls: s["class"] = cls
        hh = new("h2"); hh.string = h; s.append(hh); return s
    def sub(title, sec, id_=None, bucket="life"):
        d = new("div", **{"class": "subtopic", "data-bucket": bucket})
        if id_: d["id"] = id_
        for h in sec.find_all(["h3"]): h.name = "h4"
        if title:
            h3 = new("h3"); h3.string = title; d.append(h3)
        for c in list(sec.contents): d.append(c)
        return d
    sections = []
    # Vital facts: Town/Dates line from service + IDs (confirmed rows); flagged rows -> Open questions
    facts = section("facts", "Vital facts")
    for sec in b["service"]:
        p = sec.find("p")
        if p and p.find("strong") and "Town:" in p.get_text():
            facts.append(p.extract())
    idq = []
    for title, sec in b["facts"]:
        for tr in sec.find_all("tr"):
            tds = tr.find_all("td")
            if len(tds) >= 2 and re.search(r"pending further work|not yet checked|not checked|unverified|not confirmed|possibly|uncertain|\?", tds[-1].get_text(), re.I):
                idq.append(tr.extract())
        for c in list(sec.contents): facts.append(c)
    if idq:
        p = new("p"); st = new("strong"); st.string = "Identifiers not yet confirmed: "; p.append(st)
        for n_, tr in enumerate(idq):
            tds = tr.find_all("td")
            for k_, td in enumerate(tds):
                for c in list(td.contents): p.append(c)
                if k_ < len(tds) - 1: p.append(" \u2014 ")
            if n_ < len(idq) - 1: p.append("; ")
        flags.append((None, p))
    if len(facts.contents) > 1: sections.append(facts)
    if b["summary"]:
        s = new("section", id="summary", **{"class": "summary narrative-summary"})
        for sec in b["summary"]:
            for c in list(sec.contents): s.append(c)
        sections.append(s)
    life = section("life", "Life story")
    for item in b["life"]:
        if isinstance(item, tuple):
            title, sec = item
            if title == "__bio__":
                bio = new("div", id="biography")
                for c in list(sec.contents): bio.append(c)
                life.append(bio)
            else:
                life.append(sub(title, sec, sec.get("id")))
        else:
            life.append(item)
    sections.append(life)
    for sec in b["service"]:
        txt = sec.get_text(" ", strip=True)
        if len(txt) < 400 and re.search(r"\bno\b.{0,60}(record|service|entry)", txt, re.I) and not sec.find("blockquote"):
            for c in list(sec.contents): facts.append(c)   # "no service found" note stays, under Vital facts
            if facts not in sections: sections.insert(0, facts)
        elif txt:
            s = section("service", "Revolutionary service")
            for c in list(sec.contents): s.append(c)
            sections.append(s)
    for title, sec in b["service2"]:
        s = section("service-war", title if re.sub(r"^[^A-Za-z]+", "", title).strip() in WAR_H2 else "Military service")
        for c in list(sec.contents): s.append(c)
        sections.append(s)
    seelinks = []
    if b["family"]:
        s = section("family", "Family")
        for title, sec in b["family"]:
            for p in sec.find_all("p"):
                if "Relatives with profiles on this site" in p.get_text():
                    seelinks.append(p.extract())
            if sec.get("id") == "spouses":
                _fold_spouses(s, sec, new)
                s.append(sub("Spouse(s)", sec, "spouses", "family"))
            else:
                for c in list(sec.contents): s.append(c)
        sections.append(s)
    if b["art"]:
        s = section("artifacts", "Artifacts and portraits")
        for title, sec, k in b["art"]:
            if k == "artifacts":
                for c in list(sec.contents): s.append(c)
            else:
                s.append(sub(title, sec, sec.get("id"), "art"))
        sections.append(s)
    fur = [x for x in b["further"] if x[0] != "__unv__"]
    if fur:
        s = section("topics", "Further topics")
        for title, sec in fur: s.append(sub(title, sec, sec.get("id"), "further"))
        sections.append(s)
    for t, sec in b["further"]:
        if t == "__unv__": sections.append(sec)  # placeholder, flags harvested below
    # Sources (external) vs See also (internal)
    src_ul, see_ul, seen = new("div"), new("div"), set()
    groups = {}
    pagetext = " | ".join(_norm(x.get_text(" ")) for x in sections)
    for title, sec in b["see"]:
        internal_block = sec.get("id") == "related"
        cur, notes = title, []
        for el in sec.find_all(["h3", "h4", "li", "p"]):
            if el.name in ("h3", "h4"):
                cur = el.get_text(" ", strip=True); continue
            if el.name == "p" and not el.find("a"):
                if el.find_parent("li") or BOILER_P.match(_norm(el.get_text(" "))): continue
                ext = not internal_block and not INTERNAL_H3.search(cur or "")
                groups.setdefault((ext, cur), [[], []])[1].append(el); continue
            if el.name == "p" and el.find_parent("li"): continue
            a_ = el.find("a"); href = a_.get("href", "") if a_ else ""
            if not href or href.endswith(f"/{slug}.html"): continue
            if href in seen and _norm(el.get_text(" ")) in pagetext: continue
            seen.add(href); pagetext += " | " + _norm(el.get_text(" "))
            ext = href.startswith("http") and not internal_block and not INTERNAL_H3.search(cur or "")
            groups.setdefault((ext, cur), [[], []])[0].append(el)
    for (ext, cur), (lis, notes) in groups.items():
        if not lis and not notes: continue
        tgt = src_ul if ext else see_ul
        if cur and not re.match(r"(links and resources|related places)", cur, re.I):
            h = new("h3"); h.string = cur; tgt.append(h)
        for n_ in notes: tgt.append(n_)
        ul = new("ul")
        for el in lis:
            li = new("li")
            for c in list(el.contents): li.append(c)
            ul.append(li)
        if lis: tgt.append(ul)
    for p in seelinks:
        see_ul.insert(0, p)
    # Open questions: harvest every flag box on the page (in order), de-duplicate
    tmp = BeautifulSoup("", "html.parser")
    for s_ in sections: tmp.append(s_)
    items, seenq = [], set()
    for f, node in flags:
        if node is None:
            node = new("p"); node.string = f
        items.append(node)
    for div in tmp.find_all("div", class_="flag"):
        h = div.find(["h3", "h4"], recursive=False)
        label = h.get_text(" ", strip=True) if h else ""
        if h: h.extract()
        label = re.sub(r"^\u2691\s*Unverified:?\s*", "", label).strip()
        kids = [c for c in div.contents if getattr(c, "name", None) or str(c).strip()]
        for n_, c in enumerate(kids):
            if not getattr(c, "name", None):
                w = new("p"); w.append(c.extract()); c = w
            k = _norm(c.get_text()) or str(c)
            if k in seenq or k == "note: pending further work.": continue
            seenq.add(k)
            if label and n_ == 0:
                st = new("strong"); st.string = label + ": "
                (c.insert(0, st) if c.name == "p" else items.append(st))
            items.append(c.extract())
        div.decompose()
    unv_placeholder = tmp.find("section", id="unverified")
    if unv_placeholder: unv_placeholder.decompose()
    new_main = BeautifulSoup("", "html.parser")
    toc_items = []
    def add(sec, label):
        new_main.append(sec); toc_items.append((sec.get("id"), label))
    labels = {"facts": "Vital facts", "summary": "Summary", "life": "Life story", "service": "Revolutionary service",
              "family": "Family", "artifacts": "Artifacts and portraits", "topics": "Further topics", "service-war": None}
    for s_ in list(tmp.contents):
        if getattr(s_, "name", None) == "section" and s_.get("id") in labels and s_.get("id") != "facts":
            add(s_, labels[s_["id"]] or s_.find("h2").get_text(" ", strip=True))
    if len(src_ul.contents):
        s = section("sources", "Sources"); s.append(src_ul); add(s, "Sources")
    if items:
        s = section("open-questions", "\u2691 Open questions", ["flag"])
        s.find("h2").string = "\u2691 Open questions"
        for it in items:
            t = it.get_text()
            if "Note: Pending further work." in t and it is not items[-1]:
                pass
            s.append(it)
        last_t = items[-1].get_text().strip()
        if not last_t.endswith("Note: Pending further work."):
            p = new("p"); p.string = "Note: Pending further work."; s.append(p)
        add(s, "Open questions")
    if len(see_ul.contents):
        s = section("see-also", "See also", ["see-also"]); s.append(see_ul); add(s, "See also")
    _f = tmp.find("section", id="facts", recursive=False)
    if _f is not None: add(_f, "Vital facts")   # owner's choice: identifier block last
    # remove repeated paragraphs: a plain <p> whose sentences all appeared earlier and adds no new link/image
    seen_s, seen_h, seen_img = [""], set(), set()
    for el in new_main.find_all(["p", "figure"]):
        if el.name == "figure":
            img = el.find("img"); src = img.get("src") if img else None
            cap = _norm(el.get_text())
            if src and (src, cap) in seen_img:
                el.decompose(); continue
            if src: seen_img.add((src, cap))
            continue
        if el.find_parent("section", id="open-questions") or el.find_parent("figure") or el.find("img") \
           or "cite" in (el.get("class") or []) or el.find_parent("blockquote"):
            continue
        t = _norm(el.get_text(" "))
        hrefs = {a.get("href") for a in el.find_all("a")}
        if len(t) > 40 and t in seen_s[0] and hrefs <= seen_h:
            el.decompose(); continue
        seen_s[0] += " | " + t; seen_h.update(hrefs)
    for a in new_main.find_all("a"): seen_h.add(a.get("href"))
    toc = (f'<nav class="toc" aria-label="On this page"><details open><summary>On this page</summary><ol>'
           f'<li><a href="#top">Top</a></li>' + "".join(f'<li><a href="#{i_}">{l}</a></li>' for i_, l in toc_items)
           + "</ol></details></nav>\n")
    foot = "".join(str(x) for x in b["foot"])
    return html[:i + 6] + "\n" + toc + str(new_main) + "\n" + foot + "\n" + html[j:]

def format_profile(html, slug):
    return _enforce_h2(_format_once(_format_once(html, slug), slug))   # second pass reaches the fixed point

def format_all(dirpath="profiles", slugs=None, outdir=None):
    n = 0
    for fn in sorted(os.listdir(dirpath)):
        if not fn.endswith(".html") or fn.startswith("_"): continue
        slug = fn[:-5]
        if slugs and slug not in slugs: continue
        h = open(os.path.join(dirpath, fn)).read()
        open(os.path.join(outdir or dirpath, fn), "w").write(format_profile(h, slug)); n += 1
    return n

if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    print(format_all(src, set(sys.argv[3:]) or None, out), "pages written to", out)
