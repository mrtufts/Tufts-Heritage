"""Formatting + media audit of every built page.  python3 tools/site_audit.py [out.md] [--json out.json]
Checks: stray markdown, raw entities, unclosed tags, empty/duplicate headings, broken internal links and
missing images, profile h2 order, Open-questions boxes, overflow-prone tables, workflow wording, the
Association name, absolute asset URLs that are not ASSET_BASE_URL; counts images per page."""
import os, re, sys, json, collections
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
from bs4 import BeautifulSoup

BASE = re.search(r'ASSET_BASE_URL\s*=\s*"([^"]*)"', open("config.js").read()).group(1).rstrip("/")
ORDER = ["Summary", "Life story", "Revolutionary service", "War of 1812 service", "Mexican War service", "Civil War service",
         "Spanish-American War service", "World War I service", "World War II service", "Military service", "Family", "Artifacts and portraits",
         "Further topics", "Sources", "Open questions", "See also", "Vital facts"]
WORKFLOW = re.compile(r"\b(?:bot|handoff|queued?|to-?do|research queue|ledger|routine|daily run|batch|pending approval|"
                      r"awaiting (?:approval|decision)|owner approv|draft|placeholder|lorem|TBD|FIXME|new-findings|"
                      r"incoming|cost-cutting|session|this run|Project 1776 Website)\b", re.I)
KIN = re.compile(r"Tufts\s+Kinsmen\s+Association|\bTKA\b", re.I)
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr","path","circle","rect","stop"}

class Tags(HTMLParser):
    def __init__(s): super().__init__(); s.stack=[]; s.err=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.stack.append(t)
    def handle_startendtag(s,t,a): pass
    def handle_endtag(s,t):
        if t in VOID: return
        if t in s.stack:
            while s.stack and s.stack[-1]!=t:
                s.err.append(f"unclosed <{s.stack.pop()}>")
            s.stack.pop()
        else: s.err.append(f"stray </{t}>")
OPT = {"p","li","dt","dd","tr","td","th","option","html","body","head"}

CSS=open('css/style.css').read()
CSS_TABLE_OK='main table{display:block' in CSS
CSS_IMG_OK='main img,main video,main iframe{max-width:100%' in CSS
def audit(path, html):
    P = []   # problems
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main") or soup
    t = Tags(); t.feed(html)
    errs = [e for e in t.err if not any(f"<{o}>" in e or f"</{o}>" in e for o in OPT)]
    if errs: P.append(("tags", "; ".join(sorted(set(errs))[:4])))
    text = main.get_text(" ")
    vis = re.sub(r"\s+", " ", text)
    for rx, lab in ((r"\*\*[^*\s][^*]*\*\*", "markdown bold"), (r"(?m)(?:^|\s)#{2,}\s+\w", "markdown heading"),
                    (r"\[[^\]]{2,}\]\((?:https?:|/|\.\.?/|#)[^)]*\)", "markdown link"), (r"\\[nt\"']", "backslash escape"),
                    (r"&(?:amp|lt|gt|quot|ldquo|rdquo|rsquo|lsquo|mdash|ndash|nbsp|#\d+);", "raw entity as text"),
                    (r"\{P\}|\{DIV\}|\{[A-Z_]{3,}\}", "template placeholder"), (r"\bundefined\b|\bnan\b|\bNone\b(?= \||$)", "undefined")):
        m = re.search(rx, vis)
        if m: P.append(("literal", f"{lab}: …{vis[max(0,m.start()-30):m.end()+30]}…"))
    # headings
    hs = [(h.name, h.get_text(" ", strip=True)) for h in main.find_all(re.compile(r"h[1-6]"))]
    for n, tx in hs:
        if not tx: P.append(("heading", f"empty <{n}>"))
    h2 = [tx.replace("\u2691", "").strip() for n, tx in hs if n == "h2"]
    for k, v in collections.Counter(h2).items():
        if v > 1: P.append(("heading", f"duplicate h2 '{k}' x{v}"))
    ids = [e.get("id") for e in soup.find_all(id=True)]
    for k, v in collections.Counter(ids).items():
        if v > 1: P.append(("id", f"duplicate id '{k}' x{v}"))
    for sec in main.find_all("section"):
        h = sec.find(re.compile(r"h[2-4]"))
        if h and len(sec.get_text(" ", strip=True)) <= len(h.get_text(" ", strip=True)) + 2 and not sec.find(["img","ul","table","figure"]):
            P.append(("empty-section", h.get_text(" ", strip=True)))
    if path.startswith("profiles/"):
        known = [x for x in h2 if x in ORDER]
        extra = [x for x in h2 if x not in ORDER]
        if known != sorted(known, key=ORDER.index): P.append(("h2-order", " > ".join(h2)))
        if extra: P.append(("h2-order", "unexpected h2: " + ", ".join(extra)))
    # open questions
    boxes = [d for d in main.select("div.flag, section.flag, section#open-questions, #open-questions") if "open question" in d.get_text(" ").lower()[:200]]
    boxes = list(dict.fromkeys(id(b) and b for b in boxes if not b.find_parent(["div","section"], class_="flag")))
    if len(boxes) > 1: P.append(("open-questions", f"{len(boxes)} boxes"))
    for b in boxes:
        if not re.search(r"Note: Pending further work\.\s*$", b.get_text(" ", strip=True)):
            P.append(("open-questions", "box does not end with 'Note: Pending further work.'"))
    # links / images
    d = os.path.dirname(path)
    for a in soup.find_all("a", href=True):
        h = a["href"]
        if re.match(r"(?:https?:|mailto:|tel:|javascript:|data:)", h) or h.startswith("#"):
            if h.startswith("http") and BASE in h and "/assets/" in h: pass
            continue
        tgt = unquote(urlparse(h).path)
        if not tgt: continue
        f = os.path.normpath(os.path.join(d, tgt))
        if tgt.endswith("/"): f = os.path.join(f, "index.html")
        if not os.path.exists(f): P.append(("broken-link", h))
        elif urlparse(h).fragment and f.endswith(".html"):
            frag = urlparse(h).fragment
            if f'id="{frag}"' not in open(f, errors="ignore").read(): P.append(("broken-anchor", h))
    imgs = []
    for i in soup.find_all("img"):
        s = i.get("src", "")
        if not s: P.append(("image", "img without src")); continue
        if i.get("alt") is None: P.append(("image", f"missing alt: {s[-50:]}"))
        local = None
        if s.startswith(BASE + "/"): local = unquote(s[len(BASE) + 1:].split("?")[0])
        elif not re.match(r"(?:https?:|data:)", s): local = os.path.normpath(os.path.join(d, unquote(s.split("?")[0])))
        else: P.append(("abs-url", f"image from other host: {s[:90]}"))
        if local and not os.path.exists(local): P.append(("missing-image", local))
        imgs.append(s)
    for a in soup.find_all(["a", "link", "script", "source"]):
        for k in ("href", "src"):
            v = a.get(k, "")
            if v.startswith("http") and BASE in v and not v.startswith(BASE): P.append(("abs-url", v[:90]))
    # css/layout
    for tb in main.find_all("table"):
        if not CSS_TABLE_OK:
            P.append(("layout", "table without small-screen overflow rule in css/style.css"))
    for i in soup.find_all(["img", "iframe", "video"]):
        st = i.get("style", "")
        w = i.get("width", "")
        if not CSS_IMG_OK and (re.search(r"width:\s*\d{3,}px", st) or (w.isdigit() and int(w) > 700)): P.append(("layout", f"fixed wide {i.name}: {st or w}"))
    # wording
    body = re.sub(r"\s+", " ", " ".join(x.get_text(" ") for x in main.find_all(["p","li","h1","h2","h3","figcaption"]) if not x.find(["p","li"])))
    wm = [m.group(0) for m in WORKFLOW.finditer(body)]
    wm = [w for w in wm if w.lower() not in ("draft", "session", "batch", "queue", "queued", "routine")]
    if wm: P.append(("workflow-wording", ", ".join(sorted(set(wm)))))
    if KIN.search(html.replace("Tufts Kinsmen Association", "Tufts Kinsmen Association")) : P.append(("kinsmen-assoc", KIN.search(html).group(0)))
    figs = len(main.find_all("figure"))
    content_imgs = [i for i in main.find_all("img") if "rw-icon" not in (i.get("class") or [])]
    return P, len(content_imgs), figs, h2

def pages():
    for root, ds, fs in os.walk("."):
        ds[:] = [x for x in ds if x not in (".git", "tools", "data", "assets", "sources", "docs", "js", "css", "node_modules")]
        for f in fs:
            if f.endswith(".html"): yield os.path.normpath(os.path.join(root, f))

if __name__ == "__main__":
    out = next((a for a in sys.argv[1:] if a.endswith(".md")), "site-audit.md")
    res = {}
    for p in sorted(pages()):
        if p == "404.html": continue
        P, ni, nf, h2 = audit(p, open(p, errors="ignore").read())
        res[p] = {"problems": P, "images": ni, "figures": nf}
    if "--json" in sys.argv: json.dump(res, open(sys.argv[sys.argv.index("--json")+1], "w"), indent=1)
    cnt = collections.Counter(k for r in res.values() for k, _ in r["problems"])
    L = [f"# Site audit ({len(res)} pages)", "", "## Problem totals by type", ""]
    L += [f"- {k}: {v}" for k, v in cnt.most_common()] or ["- none"]
    L += ["", "## Media totals", "", f"- Content images (excluding Revolutionary War icons): {sum(r['images'] for r in res.values())}",
          f"- Pages with 0 content images: {sum(1 for r in res.values() if r['images']==0)}"]
    L += ["", "## Problems by page", ""]
    for p, r in res.items():
        if r["problems"]:
            L.append(f"### {p}")
            seen = collections.Counter(); 
            for k, v in r["problems"]:
                seen[(k, v)] += 1
            L += [f"- {k}: {v}" + (f" (x{n})" if n > 1 else "") for (k, v), n in seen.items()]
    L += ["", "## Images per page", "", "| Page | Images | Figures |", "|---|---|---|"]
    L += [f"| {p} | {r['images']} | {r['figures']} |" for p, r in sorted(res.items(), key=lambda x: (x[1]['images'], x[0]))]
    open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L[:30]))
