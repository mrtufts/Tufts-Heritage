#!/usr/bin/env python3
"""Report (or, with --apply, wrap) unlinked profile names in data HTML.

A name is linked only when the phrase uniquely identifies one profile.
Shared given+surname forms (Peter Tufts, Samuel Tufts, Cotton Tufts, …)
are left unlinked unless a distinctive title, suffix, date, or qualifier
is present. First mention per <section> is linked; later mentions and
self-links are skipped. Quotations in <blockquote> and <q> are skipped,
except the Medford roll transcription (blockquote.clip-text), which is
linked from known roll identities.

Usage:
  python3 tools/unlinked_profile_names.py
  python3 tools/unlinked_profile_names.py --apply
  python3 tools/preservation_check.py --unlinked
"""
from __future__ import annotations

import html as html_lib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PEOPLE = json.loads((DATA / "people.json").read_text())

# Confident identities for the April 19, 1775 Medford roll of Capt. Isaac Hall.
# Longer phrases first. Bare "Samuel Tufts" follows the site's existing choice
# of the several-men page; Jonathan and Ebenezer follow the identifications
# already used on the roll summary.
ROLL_PHRASES = [
    ("Sergeant Isaac Tufts", "isaac-tufts-36-10"),
    ("Corporal John Tufts", "john-tufts-53-3"),
    ("James Tufts, Jr.", "james-tufts-jr-36-2"),
    ("Samuel Tufts, 3d", "samuel-tufts-3d"),
    ("Peter Tufts, Jr.", "peter-tufts-jr"),
    ("Samuel Tufts", "samuel-tufts"),
    ("Jonathan Tufts", "jonathan-tufts-36-8"),
    ("Daniel Tufts", "daniel-tufts"),
    ("Ebenezer Tufts", "ebenezer-tufts-36-7"),
]

TITLE_VARS = {
    "capt.": ["Capt.", "Captain"],
    "captain": ["Capt.", "Captain"],
    "lieut.": ["Lieut.", "Lt.", "Lieutenant"],
    "lt.": ["Lieut.", "Lt.", "Lieutenant"],
    "lieutenant": ["Lieut.", "Lt.", "Lieutenant"],
    "sgt.": ["Sgt.", "Sergt.", "Sergeant"],
    "sergt.": ["Sgt.", "Sergt.", "Sergeant"],
    "sergeant": ["Sgt.", "Sergt.", "Sergeant"],
    "cpl.": ["Cpl.", "Corporal"],
    "corporal": ["Cpl.", "Corporal"],
    "dr.": ["Dr.", "Doctor"],
    "doctor": ["Dr.", "Doctor"],
    "rev.": ["Rev.", "Reverend"],
    "reverend": ["Rev.", "Reverend"],
    "deacon": ["Deacon"],
    "hon.": ["Hon.", "Honorable"],
    "prof.": ["Prof.", "Professor"],
}

TITLE_START = re.compile(
    r"^(Capt\.|Captain|Lieut\.|Lt\.|Lieutenant|Sgt\.|Sergt\.|Sergeant|"
    r"Cpl\.|Corporal|Dr\.|Doctor|Rev\.|Reverend|Deacon|Hon\.|Honorable|"
    r"Prof\.|Professor)\s+",
    re.I,
)

# Tags whose text should not be wrapped (except clip-text, handled separately).
SKIP_EL = ("a", "blockquote", "q", "script", "style", "code", "pre", "textarea")

SKIP_FILES = re.compile(r"/data/redirects/")

PISTOL_ICON = (
    '<img class="rw-icon" src="{P}assets/icons/pistol.svg" width="22" '
    'height="10" alt="" title="Revolutionary War service: limited service '
    'or support of the war effort" aria-label="Revolutionary War service: '
    'limited service or support of the war effort">'
)


def clean_name(n: str) -> str:
    n = html_lib.unescape(n.replace("&ndash;", "–").replace("&mdash;", "—"))
    return re.sub(r"\s+", " ", n).strip()


def strip_dates(n: str) -> str:
    n = clean_name(n)
    n = re.sub(r"\s*\([^)]*\d[^)]*\)", "", n)
    return re.sub(r"\s+", " ", n).strip()



def short_given_surname(core: str) -> str:
    n = strip_dates(core)
    n = TITLE_START.sub("", n)
    n = re.sub(r"\s+\(.*\)$", "", n)
    n = re.sub(r",.*$", "", n)
    n = re.sub(
        r"\s+(?:Jr\.?|Junior|Sr\.?|Senior|2nd|2d|II|3rd|3d|III|"
        r"the Immigrant|the Surveyor)\s*$",
        "",
        n,
        flags=re.I,
    )
    return re.sub(r"\s+", " ", n).strip()


def base_given_surname(core: str) -> str:
    """Tokens through the surname, so 'Hannah Tufts Turner' and
    'George Tufts of …' share the short form 'Hannah Tufts' / 'George Tufts'.

    Maiden-name forms like 'Sally (Tufts) Locke' become 'Sally Tufts'.
    A bare leading 'The Tufts' is rejected so it cannot match
    'The Tufts Family' or 'The Tufts tomb'.
    """
    raw = TITLE_START.sub("", strip_dates(core))
    maiden = re.match(r"^(.+?)\s*\(Tufts\)\s+(.+)$", raw, re.I)
    if maiden:
        return (maiden.group(1).strip() + " Tufts").strip()
    n = re.sub(r"\s+\(.*\)", " ", raw)
    n = re.sub(r"\s+", " ", n).strip()
    words = n.replace(",", " ").split()
    for i, w in enumerate(words):
        if re.fullmatch(r"Tufts|Tuffs", w, re.I):
            prefix = words[:i]
            if not prefix or prefix == ["The"] or prefix == ["A"]:
                continue
            return " ".join(words[: i + 1])
    return short_given_surname(core)


def dash_forms(*parts: str) -> list[str]:
    """Yield the joined parts with several dash spellings between them."""
    out = []
    for d in ("–", "—", "-", "&ndash;", "&mdash;"):
        out.append(d.join(parts))
    return out


def typo_name_forms(name: str) -> set[str]:
    """Comma/Jr. spacing and dash-entity variants of a display form."""
    forms = {name}
    forms.add(name.replace("–", "&ndash;").replace("—", "&mdash;"))
    forms.add(name.replace("&ndash;", "–").replace("&mdash;", "—"))
    forms.add(html_lib.unescape(name))
    more = set()
    for f in forms:
        more.add(f)
        more.add(re.sub(r",\s+", " ", f))
        more.add(re.sub(r"\s+", " ", f))
        # Jr. with and without a comma
        more.add(re.sub(r"\s+Jr\.?\b", ", Jr.", f, flags=re.I))
        more.add(re.sub(r",\s*Jr\.?\b", " Jr.", f, flags=re.I))
        more.add(re.sub(r",\s*Jr\.?\b", " Jr.", f, flags=re.I).replace(" Jr.", " Jr."))
        more.add(re.sub(r"\bJr\b(?!\.)", "Jr.", f))
    return {re.sub(r"\s+", " ", x).strip() for x in more if x and x.strip()}


def title_variants(core: str) -> set[str]:
    out = typo_name_forms(core)
    m = TITLE_START.match(core)
    if not m:
        return out
    title, rest = m.group(1), core[m.end():]
    for var in TITLE_VARS.get(title.lower(), [title]):
        out.update(typo_name_forms(f"{var} {rest}"))
    return out


def date_forms(base: str, born: str, died: str) -> set[str]:
    """Full birth–death forms only. Birth-only aliases such as
    'John Tufts (b. 1755)' are too easy to misapply when several
    Johns have nearby years, so they are not generated."""
    if not (born and died):
        return set()
    out = set()
    for d in ("–", "—", "-", "&ndash;", "&mdash;"):
        out.add(f"{base} ({born}{d}{died})")
        if not str(born).lower().startswith("c"):
            out.add(f"{base} (c. {born}{d}{died})")
            out.add(f"{base} (c.{born}{d}{died})")
    return out


def build_alias_map() -> tuple[dict[str, str], dict[str, list[str]]]:
    """phrase -> slug for unique phrases; phrase -> slugs for ambiguous ones."""
    raw: dict[str, set[str]] = defaultdict(set)
    for p in PEOPLE:
        slug = p["slug"]
        core = strip_dates(p["name"])
        short = short_given_surname(core)
        base = base_given_surname(core)
        aliases = set()
        aliases.update(title_variants(core))
        aliases.update(typo_name_forms(short))
        aliases.update(typo_name_forms(base))
        aliases.update(date_forms(short, p.get("born", "") or "", p.get("died", "") or ""))
        aliases.update(date_forms(base, p.get("born", "") or "", p.get("died", "") or ""))
        aliases.update(date_forms(core, p.get("born", "") or "", p.get("died", "") or ""))
        # Drop empty or overly generic
        for a in aliases:
            a = a.strip()
            if len(a) < 8:  # shorter than "Asa Tufts"
                continue
            if not re.search(r"[Tt]ufts|[Tt]uffs", a):
                continue
            # Too generic to be a personal name.
            if re.fullmatch(r"The Tufts[.]?", a, re.I):
                continue
            raw[a].add(slug)
    unique = {ph: next(iter(sl)) for ph, sl in raw.items() if len(sl) == 1}
    ambiguous = {ph: sorted(sl) for ph, sl in raw.items() if len(sl) > 1}
    return unique, ambiguous


UNIQUE, AMBIGUOUS = build_alias_map()
# Longest unique phrases first so "Samuel Tufts, 3d" wins over shorter forms.
UNIQUE_PHRASES = sorted(UNIQUE, key=lambda s: (-len(s), s))


def href_for(path: Path, slug: str) -> str:
    rel = path.resolve().relative_to(ROOT)
    parts = rel.parts
    if parts[:2] == ("data", "profiles") or parts[:3] == ("data", "pages", "stories") or parts[:3] == ("data", "pages", "generations"):
        return "{P}profiles/" + slug + ".html"
    return "profiles/" + slug + ".html"


def self_slug(path: Path) -> str | None:
    rel = path.resolve().relative_to(ROOT)
    if rel.parts[:2] == ("data", "profiles"):
        return path.stem
    return None


def iter_data_html() -> list[Path]:
    files = []
    for p in DATA.rglob("*.html"):
        if SKIP_FILES.search(str(p)):
            continue
        files.append(p)
    return sorted(files)


def mask_skip_regions(text: str, also_skip_clip: bool = True) -> str:
    """Replace skipped markup and its text with spaces of the same length."""
    out = list(text)

    def blank(m: re.Match) -> None:
        for i in range(m.start(), m.end()):
            if not text[i].isspace():
                out[i] = " "

    # Comments first.
    for m in re.finditer(r"<!--.*?-->", text, re.S):
        blank(m)
    for tag in SKIP_EL:
        if tag == "blockquote" and not also_skip_clip:
            # Mask ordinary blockquotes; leave class="clip-text" alone, then
            # mask only the tags of those (done below with generic tag mask).
            for m in re.finditer(
                r"<blockquote\b(?![^>]*\bclip-text\b)[^>]*>.*?</blockquote>",
                text,
                re.I | re.S,
            ):
                blank(m)
            continue
        for m in re.finditer(rf"<{tag}\b[^>]*>.*?</{tag}>", text, re.I | re.S):
            blank(m)
    # Remaining tags / attributes so names in alt/title/href are not wrapped.
    for m in re.finditer(r"<[^>]+>", text):
        blank(m)
    return "".join(out)


def already_linked_slugs(section: str) -> set[str]:
    return set(re.findall(r'href="(?:\{P\})?profiles/([^"]+?)\.html"', section))


def compile_phrase_rx(phrases: list[str]) -> re.Pattern:
    # phrases must already be longest-first so the first alternative wins
    return re.compile(
        r"(?<![A-Za-z])(?:" + "|".join(re.escape(p) for p in phrases) + r")(?![A-Za-z])"
    )


UNIQUE_RX = compile_phrase_rx(UNIQUE_PHRASES)
ROLL_RX = compile_phrase_rx([ph for ph, _ in ROLL_PHRASES])


def phrase_iter(masked: str, phrases: list[str]):
    # Use the precompiled regex when the phrase list is one of the two
    # canonical lists; otherwise compile on the fly.
    if phrases is UNIQUE_PHRASES or phrases is UNIQUE_RX:
        rx = UNIQUE_RX
    elif phrases and phrases[0] == ROLL_PHRASES[0][0] and phrases == [ph for ph, _ in ROLL_PHRASES]:
        rx = ROLL_RX
    else:
        rx = compile_phrase_rx(phrases)
    for m in rx.finditer(masked):
        yield m.start(), m.end(), m.group(0)



def quote_ranges(section: str, masked: str) -> list[tuple[int, int]]:
    """Spans of typographic or straight quotes, so we do not wrap names
    inside a quotation or a quoted title (which would change the quote)."""
    ranges: list[tuple[int, int]] = []
    for pat in (
        r"“[^”]*”",
        r"‘[^’]*’",
        r"&ldquo;.*?&rdquo;",
        r"&lsquo;.*?&rsquo;",
        r"&quot;.*?&quot;",
    ):
        for m in re.finditer(pat, section, re.S | re.I):
            ranges.append((m.start(), m.end()))
    # Straight quotes only where they survive in the tag-masked text
    # (so attribute quotes, already blanked, are ignored).
    for m in re.finditer(r'"[^"]*"', masked):
        ranges.append((m.start(), m.end()))
    return ranges


def first_link_pos(section: str) -> dict[str, int]:
    """Earliest already-linked mention of each slug in this section."""
    pos: dict[str, int] = {}
    for m in re.finditer(
        r'<a\s[^>]*href="(?:\{P\})?profiles/([^"]+?)\.html"[^>]*>',
        section,
        re.I,
    ):
        pos.setdefault(m.group(1), m.start())
    return pos


def first_mentions(
    section: str,
    phrases_to_slug: dict[str, str],
    phrase_list: list[str],
    skip_slugs: set[str],
    also_skip_clip: bool,
) -> list[tuple[int, int, str, str]]:
    masked = mask_skip_regions(section, also_skip_clip=also_skip_clip)
    quoted = quote_ranges(section, masked)
    prior = first_link_pos(section)
    cands: list[tuple[int, int, str, str]] = []
    for start, end, ph in phrase_iter(masked, phrase_list):
        if any(a <= start and end <= b for a, b in quoted):
            continue
        slug = phrases_to_slug[ph]
        if slug in skip_slugs:
            continue
        # If this slug is already linked earlier in the section, the first
        # mention is already done; skip. A later existing link must not
        # block wrapping an earlier unlinked listing (e.g. the roll).
        if slug in prior and prior[slug] <= start:
            continue
        cands.append((start, end, slug, ph))
    cands.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    chosen: list[tuple[int, int, str, str]] = []
    used_slugs: set[str] = set()
    used_spans: list[tuple[int, int]] = []
    for start, end, slug, ph in cands:
        if slug in used_slugs or slug in skip_slugs:
            continue
        if any(not (end <= a or start >= b) for a, b in used_spans):
            continue
        chosen.append((start, end, slug, ph))
        used_slugs.add(slug)
        used_spans.append((start, end))
    return chosen


def split_sections(html: str) -> list[tuple[int, str]]:
    idxs = [m.start() for m in re.finditer(r"<section\b", html, re.I)]
    if not idxs:
        return [(0, html)]
    parts = []
    if idxs[0] > 0:
        parts.append((0, html[: idxs[0]]))
    for i, s in enumerate(idxs):
        e = idxs[i + 1] if i + 1 < len(idxs) else len(html)
        parts.append((s, html[s:e]))
    return parts


def wrap(text: str, href: str, extra_inner: str = "") -> str:
    return f'<a href="{href}">{text}{extra_inner}</a>'


def apply_wraps(section: str, wraps: list[tuple[int, int, str, str, str]]) -> str:
    """wraps: (start, end, slug, phrase, href) applied from the end."""
    out = section
    for start, end, slug, phrase, href in sorted(wraps, key=lambda x: -x[0]):
        out = out[:start] + wrap(out[start:end], href) + out[end:]
    return out


def is_roll_section(section: str) -> bool:
    return "Medford roll of honor is called" in section


def process_file(path: Path, apply: bool) -> list[dict]:
    """Return a list of planned (or applied) link actions."""
    text = path.read_text()
    selfs = {s for s in [self_slug(path)] if s}
    actions = []
    new_parts = []
    changed = False
    for off, section in split_sections(text):
        # Cheap skip: no Tufts/Tuffs name can appear here.
        if "tufts" not in section.lower() and "tuffs" not in section.lower():
            new_parts.append(section)
            continue
        wraps = []
        # Roll transcriptions: link known roll names even inside clip-text
        # and even when the bare name would be ambiguous site-wide.
        if is_roll_section(section):
            roll_map = {ph: sl for ph, sl in ROLL_PHRASES}
            roll_list = [ph for ph, _ in ROLL_PHRASES]
            for start, end, slug, ph in first_mentions(
                section, roll_map, roll_list, selfs, also_skip_clip=False
            ):
                # first_mentions with also_skip_clip=False still skips <a>,
                # ordinary blockquotes, etc., but not clip-text.
                href = href_for(path, slug)
                wraps.append((start, end, slug, ph, href, "roll"))
        # Site-wide unique phrases. Clip-text already considered above;
        # skip it here so we don't double-wrap.
        already = {w[2] for w in wraps} | selfs
        for start, end, slug, ph in first_mentions(
            section, UNIQUE, UNIQUE_PHRASES, already, also_skip_clip=True
        ):
            href = href_for(path, slug)
            wraps.append((start, end, slug, ph, href, "site"))
        # Special: the places.html summary list already links every Tufts
        # name except Corporal John Tufts; add that one (with icon) even
        # if the clip-text mention was the first in the section.
        if path.name == "places.html" and is_roll_section(section):
            wraps = ensure_places_summary_john(section, wraps, path)
            wraps = maybe_icon_john(section, wraps)

        for w in wraps:
            if len(w) == 6:
                start, end, slug, ph, href, kind = w
            else:
                start, end, slug, ph, href, kind, _extra = w
            actions.append(
                {
                    "file": str(path.relative_to(ROOT)),
                    "slug": slug,
                    "phrase": ph,
                    "kind": kind,
                    "href": href,
                    "context": preview(section, start, end),
                }
            )
        if wraps and apply:
            # maybe_icon_john may attach a 6th field; apply_wraps uses first 5
            # plus optional extra inner HTML stored as a 7th? Handle below.
            section = apply_wraps_ex(section, wraps)
            changed = True
        new_parts.append(section)
    if apply and changed:
        path.write_text("".join(new_parts))
    return actions



def ensure_places_summary_john(section: str, wraps: list, path: Path) -> list:
    m = re.search(r'<blockquote class="clip-text">.*?</blockquote>', section, re.S)
    if not m:
        return wraps
    after = section[m.end():]
    # Already wrapping a post-clip John? or already linked there?
    if re.search(
        r'<a\s[^>]*href="(?:\{P\})?profiles/john-tufts-53-3\.html"',
        after,
    ):
        return wraps
    if any(w[0] >= m.end() and w[2] == "john-tufts-53-3" for w in wraps):
        return wraps
    sm = re.search(r"(?<![A-Za-z])Corporal John Tufts(?![A-Za-z])", after)
    if not sm:
        return wraps
    start = m.end() + sm.start()
    end = m.end() + sm.end()
    wraps.append((start, end, "john-tufts-53-3", "Corporal John Tufts", href_for(path, "john-tufts-53-3"), "roll"))
    return wraps


def maybe_icon_john(section: str, wraps: list) -> list:
    """Add the pistol icon when wrapping the summary (not clip-text) John Tufts."""
    # Locate clip-text span so we can tell the two mentions apart.
    m = re.search(r'<blockquote class="clip-text">.*?</blockquote>', section, re.S)
    clip = (m.start(), m.end()) if m else None
    out = []
    for w in wraps:
        start, end, slug, ph, href, kind = w[:6]
        extra = ""
        if (
            slug == "john-tufts-53-3"
            and ph == "Corporal John Tufts"
            and (clip is None or not (clip[0] <= start < clip[1]))
        ):
            extra = PISTOL_ICON
        out.append((start, end, slug, ph, href, kind, extra))
    return out


def apply_wraps_ex(section: str, wraps: list) -> str:
    out = section
    # normalize to 7-tuples
    norm = []
    for w in wraps:
        if len(w) == 6:
            start, end, slug, ph, href, kind = w
            extra = ""
        else:
            start, end, slug, ph, href, kind, extra = w
        norm.append((start, end, slug, ph, href, kind, extra))
    for start, end, slug, ph, href, kind, extra in sorted(norm, key=lambda x: -x[0]):
        out = out[:start] + wrap(out[start:end], href, extra) + out[end:]
    return out


def preview(section: str, start: int, end: int) -> str:
    a = max(0, start - 40)
    b = min(len(section), end + 40)
    s = section[a:b].replace("\n", " ")
    s = re.sub(r"\s+", " ", s)
    return s


def report(actions: list[dict] | None = None, apply: bool = False) -> None:
    if actions is None:
        actions = []
        for path in iter_data_html():
            actions.extend(process_file(path, apply=False))
    roll = [a for a in actions if a["kind"] == "roll"]
    site = [a for a in actions if a["kind"] == "site"]
    verb = "Applied" if apply else "Would add"
    print(f"{verb} {len(actions)} links ({len(roll)} on roll transcriptions, {len(site)} site-wide unique names).")
    print("\n--- Roll ---")
    for a in roll:
        print(f"  {a['file']}: “{a['phrase']}” → {a['slug']}")
    print("\n--- Site-wide ---")
    by_file: dict[str, list] = defaultdict(list)
    for a in site:
        by_file[a["file"]].append(a)
    for fn in sorted(by_file):
        print(f"  {fn}")
        for a in by_file[fn]:
            print(f"    “{a['phrase']}” → {a['slug']}")
            print(f"      …{a['context']}…")


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    apply = "--apply" in argv
    actions = []
    for path in iter_data_html():
        actions.extend(process_file(path, apply=apply))
    report(actions, apply=apply)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
