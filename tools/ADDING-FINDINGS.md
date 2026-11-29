# Adding a finding

Profile pages are built from data. Do not write a new per-day script.

## Where things live
- `data/profiles/<slug>.html` holds one person's page.
  - The first line is `<!--meta {...}-->`, which sets the page title, kicker, heading (`h1`) and the dates/places line (`sub`).
  - The rest is the page body, in this order:
    1. Life story (`<section id="life">`)
    2. Revolutionary service (`id="service"`)
    3. Family (`id="family"`, with a Spouse(s) subtopic)
    4. Artifacts and portraits (`id="artifacts"`)
    5. Further topics (`id="topics"`)
    6. Sources (`id="sources"`)
    7. Open questions (`id="open-questions"`)
    8. See also (`id="see-also"`)
    9. Vital facts (`id="facts"`): the dates line and the ID table, shown last on the page
- `data/people.json` is the index of people: name, slug, dates, era, line, `rw` service icon. It is source data and the build does not regenerate it.
- `data/pages/<path>.html` holds the body of a non-profile page that is kept as data (Businesses, Collections, Places, Sources, Subjects and others).
- `data/redirects/<slug>.html` holds old profile addresses that forward to a merged page.
- In data files, media paths are relative (`{P}assets/images/...`). The build turns them into `ASSET_BASE_URL` links.

## Adding a new fact about an existing person
1. Open `data/profiles/<slug>.html`.
2. Revise the Life story text so the new fact reads as part of the story. Do not add a new section for it.
   - Relatives and marriages go in Family. Each person is named once there.
   - Objects, letters and pictures go in Artifacts and portraits, each object once. A picture is a `<figure class="hfig">` with an `<img>` and a `<figcaption>` that carries the credit and a link to the source.
3. Cite the printed page number in the text, e.g. "(Wyman, vol. 2, p. 971)". Add the source's link to Sources if it is not already there.
4. Put anything unconfirmed in the single Open questions box as its own `<p>`, using the Unverified wording. The box must end "Note: Pending further work."
5. Keep reciprocal links. If you name another profiled person, link their page, and make sure their page links back (Family or See also).
6. Do not mention the Tufts Kinsmen Association, and do not put any workflow wording on the page. Quotes from the Kinsmen books stay under about 25 words, and those books are never uploaded.

## Adding a new person
1. Add a record to `data/people.json` with `profile: "profiles/<slug>.html"`.
2. Copy a short profile from `data/profiles/` as a template, set its meta line, and write the sections.
3. Run the build. The People page lists the person from `people.json`.
   - If a Generations or other page lists this kind of person and that page's body is in `data/pages/`, add the link there.
4. Optional: a note in `/workspace/new-findings/<slug>.md` gives the person a gold star on the People page.

## Build and check
    python3 tools/build_pages.py
    python3 tools/site_check.py <copy-of-site-before-your-change>
The check must report 0 losses of images, links, citations, page numbers, Unverified items and sentences. Then test in headless Chrome, `git pull --rebase`, and push once.

## History
The dated scripts that used to add sections (`*_1104` to `*_1129`, the narratives, clippings and source-notes passes, and the Life-story rewrites) are in `tools/retired/`. Their output was moved into `data/` on 29 November 2026. They are kept only as a record and the build no longer runs them.


## Allowed profile sections (enforced)
A profile has only these h2 sections, in this order: Summary (optional), Life story,
Revolutionary service, Family, Artifacts and portraits, Further topics, Sources,
Open questions, See also, Vital facts. Exactly one Artifacts and portraits section.

- New material goes into the Life story (revise the prose) or becomes an `<h3>` subtopic under
  Further topics or Artifacts and portraits. Never add a new top-level `<h2>`.
- tools/profile_format.py enforces this: any other h2, even one nested in the Life story, is lifted
  out as an h3 subtopic (artifact, portrait, letters/papers or auction titles go under Artifacts and
  portraits; everything else under Further topics), and a stray "Artifacts" heading is merged into the
  one artifacts section.
- tools/preservation_check.py fails (exit 1) on any stray h2 or a second artifacts section.
- profiles/_template.html shows the layout.
