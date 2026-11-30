"""Compare old vs new profile <main>: images, links, citations/page refs, Unverified items,
sentence coverage (exact, then fuzzy >=0.9). Usage: preservation_check.py OLD_DIR NEW_DIR [slugs] [--json out]
   preservation_check.py --unlinked   # report unlinked unique profile names in data/"""
import re, sys, os, json, difflib
from bs4 import BeautifulSoup
def norm(t): return re.sub(r"\s+"," ",t.replace("\u2019","'").replace("\u201c",'"').replace("\u201d",'"').replace("\u2018","'")).strip().lower()
def main_of(h):
    i,j=h.find("<main>"),h.find("</main>"); return BeautifulSoup(h[i+6:j] if i>=0 else h,"html.parser")
def sents(t): return [s for s in (x.strip() for x in re.split(r"(?<=[.!?]) +(?=[a-z\"(])",t)) if len(s)>25]
PAGE=re.compile(r"\b(?:pp?\.|vol\.|no\.)\s?[\divxlc]+(?:[\u2013\-–][\divxlc]+)?",re.I)
BOILER=re.compile(r"^(summary drawn from the sources cited|every source, record, map|page numbers are given where|other pages on this site that mention|maps, surveys and artifacts$|markers, plaques and places$|digitized books and journals$|archives, letters and records$|related pages on this site$|other resources$|genealogy$|battles & events)")
def facts(m):
    for n in m.select("nav.toc"): n.decompose()
    txt=m.get_text(" ")
    BL=["p","li","td","th","blockquote","figcaption","dd","dt","h3","h4"]
    blocks0=[re.sub(r"^\u2691 unverified:? ?","",norm(e.get_text(" "))) for e in m.find_all(BL) if not e.find(BL)]
    blocks=[b for b in blocks0 if not BOILER.match(b)]
    return dict(
      imgs={i.get("src") for i in m.find_all("img")},
      links={a.get("href") for a in m.find_all("a") if a.get("href") and not a["href"].startswith("#")},
      cites={norm(p.get_text(" ")) for p in m.select("p.cite")},
      pages={norm(x) for x in PAGE.findall(txt)},
      unv={norm(p.get_text(" ")) for d in m.select("div.flag, section.flag") for p in d.find_all(["p","li"])},
      sents=[x for b in blocks for x in sents(b)],
      raw=[re.sub(r"\s+"," ",e.get_text(" ")).strip() for e in m.find_all(BL) if not e.find(BL)], text=" | ".join(blocks), blocks=blocks)
def fact_tokens(s):
    """numbers and proper names in a sentence (case kept from the original text)"""
    return set(re.findall(r"\d+(?:/\d+)?",s)) | {w for w in re.findall(r"(?<![.!?] )(?<!^)\b[A-Z][a-z]{2,}",s)}
def check(old,new,rewritten=False):
    o,n=facts(main_of(old)),facts(main_of(new)); L={}
    for k in ("imgs","links","cites","pages"):
        miss=sorted(x for x in o[k]-n[k] if x)
        if miss: L[k]=miss
    um=[u for u in o["unv"] if u and u not in n["text"] and u.replace("note: pending further work.","").strip() not in n["text"]]
    if um: L["unverified"]=um
    ns=n["sents"]; miss=[]
    nm=main_of(new); anchors={norm(x.get_text(" ")) for x in main_of(old).find_all("a") if x.get("href") in n["links"]}
    for s in dict.fromkeys(o["sents"]):
        if s in n["text"] or BOILER.match(s) or s in anchors: continue
        if difflib.get_close_matches(s,ns,1,0.9): continue
        toks=set(re.findall(r"\d+|[a-z]{4,}",s))-{"wife","husband","spouse","first","second","third","fourth","married"}
        if toks and any(toks<=set(re.findall(r"\d+|[a-z]{4,}",b)) for b in n["blocks"]): continue
        if rewritten:
            raw=[r for r in o["raw"] if norm(r).find(s[:40])>=0]
            nt=n["text"]
            if raw and all(tok.lower() in nt for tok in fact_tokens(raw[0])):
                ws=[w for w in re.findall(r"[a-z]{5,}",s)]
                if not ws or sum(w in nt for w in ws)/len(ws)>=0.8: continue
        miss.append(s)
    if miss: L["sentences"]=miss
    if "kinsmen association" in n["text"]: L["forbidden"]=["Kinsmen Association"]
    m=new[new.find("<main"):new.find("</main>")] if "<main" in new else ""
    hs=[re.sub(r"<[^>]+>","",x).strip() for x in re.findall(r"<h2[^>]*>(.*?)</h2>",m,re.S)]
    stray=[x for x in hs if not h2_ok(x)]
    if sum(1 for x in hs if "rtifact" in x)>1: stray.append("(more than one artifacts section)")
    if stray and '<section id="life"' in m: L["stray_h2"]=stray   # profile layout only
    return L
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from profile_format import h2_ok   # allowed top-level sections live in the renderer
if __name__=="__main__":
    unlinked="--unlinked" in sys.argv
    a=[x for x in sys.argv[1:] if not x.startswith("--")]
    out=sys.argv[sys.argv.index("--json")+1] if "--json" in sys.argv else None
    if out and out in a: a=[x for x in a if x!=out]
    exit_code=0
    if len(a)>=2:
        od,nd,slugs=a[0],a[1],set(a[2:])
        if out: slugs-={out}
        res={}
        for fn in sorted(os.listdir(nd)):
            s=fn[:-5]
            if not fn.endswith(".html") or fn.startswith("_") or (slugs and s not in slugs): continue
            res[s]=check(open(os.path.join(od,fn)).read(),open(os.path.join(nd,fn)).read(),s in json.load(open("data/life-rewritten.json")))
        bad={k:v for k,v in res.items() if v}
        print(f"{len(res)} pages checked, {len(bad)} with losses")
        for k,v in bad.items(): print(" ",k,{t:len(x) for t,x in v.items()})
        if out: json.dump(res,open(out,"w"),indent=1)
        exit_code=1 if bad else 0
    elif not unlinked:
        print("Usage: preservation_check.py OLD_DIR NEW_DIR [slugs] [--json out]")
        print("       preservation_check.py --unlinked")
        sys.exit(2)
    if unlinked:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from unlinked_profile_names import main as unlinked_main
        unlinked_main([])
    sys.exit(exit_code)
