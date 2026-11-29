"""No-loss check across the whole site: python3 tools/site_check.py OLD_SITE_DIR [--json out]"""
import os, sys, json, json
sys.path.insert(0, "tools")
from preservation_check import check
old = sys.argv[1]; res = {}
for root, _, files in os.walk(old):
    for f in files:
        if not f.endswith(".html"): continue
        rel = os.path.relpath(os.path.join(root, f), old)
        if not os.path.exists(rel): res[rel] = {"missing": ["file"]}; continue
        slug = os.path.basename(rel)[:-5]
        res[rel] = check(open(os.path.join(old, rel)).read(), open(rel).read(),
                         rel.startswith("profiles/") and slug in json.load(open("data/life-rewritten.json")))
bad = {k: v for k, v in res.items() if v}
print(len(res), "pages checked,", len(bad), "with losses")
for k, v in sorted(bad.items()): print(" ", k, {t: len(x) for t, x in v.items()})
if "--json" in sys.argv: json.dump(bad, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
