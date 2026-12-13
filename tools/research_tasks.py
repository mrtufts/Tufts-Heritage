"""Unlinked Research Tasks page (Dec 13, 2026).
The body lives in data/pages/research-tasks.html. This writes the page shell with the site
template, adds noindex/nofollow, and keeps the page out of the site navigation.
Source list for the tasks: /workspace/project-1776-incoming/OWNER-TODO.md (not in the repo).
Runs after site_nav so the page is never added to the subjects index."""
RT_PATH = "research-tasks.html"
page(RT_PATH, "Research Tasks | Tufts Lineage &amp; Legacy", "Research", "Research Tasks",
     "Open lookups, record requests and letters", "",
     desc="Research tasks: open lookups, record requests and letters.")
_rt = open(RT_PATH).read()
if 'name="robots"' not in _rt:
    _rt = _rt.replace('<meta name="description"', '<meta name="robots" content="noindex,nofollow">\n<meta name="description"', 1)
    open(RT_PATH, "w").write(_rt)
