# Daily research run 2026-11-28: Benjamin Tufts (c.1704-1774) and the road "from Benjamin Tufts' to Stoneham line,
# Mountain street" (MHR XXXI no. 2, June 1928, pp. 23-24; IA medfordhistorica05medf n40-n41). Wyman p. 971 [69].
_BS = "benjamin-tufts-1704"
_U23 = "https://archive.org/details/medfordhistorica05medf/page/n40/mode/1up"
_S23 = '&ldquo;North Medford,&rdquo; <em>Medford Historical Register</em> XXXI no. 2 (June 1928), pp. 23&ndash;24. <a href="' + _U23 + '">View the page scan</a>'
IMAGES["mhr-xxxi-benjamin-tufts-mountain-st.jpg"] = ("Clipping: the road to &ldquo;Benjamin Tufts&rsquo;&rdquo;", "Detail of pp. 23&ndash;24, <em>Medford Historical Register</em> XXXI (June 1928), &ldquo;North Medford.&rdquo;", "Medford Historical Society, <em>Medford Historical Register</em>, via Internet Archive", "Shown for non-commercial historical use", _U23, "Internet Archive (full page)")
_QB = ("As to the name Fulton street, this dates from the time the selectmen gave it, probably because of the residence of John and Sarah Bradlee Fulton being on its border, but we find our earliest authentic description of this road (in the county records of 1735, p. 4) beginning at Spot pond and ending at the country road at Benjamin Tufts&rsquo;. Its bounds are &ldquo;elm tree markt, oak tree, stone wall of . . . button tree, uprooted tree, heap of stones,&rdquo; and the like. But on May 4, 1829, in their first naming, the selectmen appropriately called it &ldquo;from Benjamin Tufts&rsquo; to Stoneham line, Mountain street.&rdquo;")
_SECB = ('<section id="mountain-street-road"><h2>The Road to &ldquo;Benjamin Tufts&rsquo;&rdquo;: Spot Pond to the Country Road</h2>'
  + '<p>The oldest road from Medford toward Stoneham, the later Fulton Street, ran north from the country road through a gap in the rocky bluff to Spot Pond. When the county laid it out in 1735, its southern end was fixed at a Tufts farm: the road began at Spot Pond and ended &ldquo;at the country road at Benjamin Tufts&rsquo;.&rdquo; Nearly a century later, when the Medford selectmen first named the town&rsquo;s ways on 4 May 1829, they still described it from the same landmark:</p>'
  + FIG("mhr-xxxi-benjamin-tufts-mountain-st.jpg", "hfig-flow mi-inline")
  + Q(_QB, _S23)
  + '<p>Benjamin Tufts was taxed in Medford in 1736&ndash;1737 and 1741&ndash;1748, and bought 26 acres of Samuel Blanchard in 1729 and 6 acres of Benjamin Brasier in 1734 (' + WY(971) + '), so he was the only Benjamin Tufts of age in Medford when the road was laid out.</p>'
  + '<p><strong>Tufts association:</strong> the farm of Benjamin Tufts at the junction of the country road and the road to Spot Pond, North Medford, named as the end point of the road in the county records of 1735 and in the selectmen&rsquo;s naming of 1829 (' + _S23 + '). See also <a href="{P}places.html#maps">Places: Maps and road records</a>.</p>'
  + UNV("The <em>Register</em> names only &ldquo;Benjamin Tufts&rsquo;.&rdquo; For 1735 he is identified here as this Benjamin, the only adult of the name then taxed in Medford. The 1829 description probably kept the old landmark name; it may refer to the house of his son " + PL("benjamin-tufts", "Benjamin Tufts (1731&ndash;1804)") + " or a later Benjamin, which has not been established. The exact site of the farm on the modern street plan is not known. Note: Pending further work.")
  + '</section>')
_nf_new(_BS, "Benjamin Tufts (c. 1704&ndash;1774)", "about 1704 &ndash; 17 Nov. 1774",
  "Medford, Mass. (North Medford, on the road to Spot Pond)", "1704", "1774", "Colonial",
  "Son of John Tufts; farmer of North Medford; father of Benjamin Tufts (1731&ndash;1804) and John Tufts of Malden",
  '<p>Benjamin Tufts was a son of ' + PL("john-tufts-father-of-benjamin", "John Tufts of Medford") + '. He died on 17 November 1774, aged 70, and his gravestone stands at Medford (' + WY(971) + '). His will, dated 15 November 1774 and proved on the 28th, divided his estate among his children and grandchildren (' + WY(971) + ').</p>'
  + _SECB,
  "<p>He died in November 1774, before the war began. No military service is recorded for him in the sources cited here.</p>",
  '<p>Father: ' + PL("john-tufts-father-of-benjamin", "John Tufts of Medford") + ' (' + WY(971) + '). Children with profiles on this site: ' + PL("benjamin-tufts", "Benjamin Tufts (1731&ndash;1804)") + ', born 15 November 1731, and ' + PL("john-tufts-19-5", "John Tufts of Malden (1739&ndash;1799)") + '. Wyman lists ten children in all (p. 971).</p>',
  "<strong>Birth year:</strong> about 1704, worked out from his age at death (70 in November 1774); no birth record has been cited. Which John Tufts was his father is given here only as Wyman prints it. Note: Pending further work.",
  "<p>He married first Mary Hutchinson, who died on 26 January 1743, aged 34; and second Hannah Johnson of Woburn, on 12 November 1743 (" + WY(971) + ").</p>",
  [("benjamin-tufts", "father Benjamin Tufts (c. 1704&ndash;1774)", "son Benjamin Tufts (1731&ndash;1804)"),
   ("john-tufts-19-5", "father Benjamin Tufts (c. 1704&ndash;1774)", "son John Tufts of Malden (1739&ndash;1799)")])
if "MAPS_HTML" in globals() and "mountain-street-road" not in MAPS_HTML:
    MAPS_HTML = MAPS_HTML.replace("</ul>", '<li>Road from Spot Pond to &ldquo;the country road at Benjamin Tufts&rsquo;,&rdquo; North Medford (Middlesex county records, 1735, p. 4); named by the selectmen on 4 May 1829 &ldquo;from Benjamin Tufts&rsquo; to Stoneham line, Mountain street&rdquo; (' + _S23 + '). <a href="{P}profiles/' + _BS + '.html#mountain-street-road">Details on his page</a>.</li></ul>', 1)
# William Tufts (1758-1782): explain the "3d" style (Shannon, CHANGE-QUEUE Nov 27)
_p = _up_get("william-tufts-3d")
if _p and 'id="style-3d"' not in _p.get("bio", ""):
    _p["bio"] = ('<p id="style-3d"><strong>About &ldquo;3d&rdquo;:</strong> in eighteenth-century town records, &ldquo;3d&rdquo; marked the third man of the same name then living in the town. It was not part of his surname. The Medford record of his death reads &ldquo;William 3d, Jan. 4, 1782, a. 24&rdquo; (<em>Vital Records of Medford, Massachusetts, to the Year 1850</em>, p. 446).</p>') + _p.get("bio", "")
print("benjamin_mountain_1128 done")

_JF = "john-tufts-father-of-benjamin"
_nf_new(_JF, "John Tufts of Medford, father of Benjamin", "[birth date not found] &ndash; [death date not found]",
  "Medford, Mass.", "", "", "Colonial",
  "Father of Benjamin Tufts (c. 1704&ndash;1774) of North Medford",
  '<p>John Tufts of Medford is known on this site as the father of ' + PL("benjamin-tufts-1704", "Benjamin Tufts (c. 1704&ndash;1774)") + ', whose farm marked the end of the road from Spot Pond in 1735 (' + WY(971) + '). Wyman numbers him John [28] and records several sons who settled in Medford.</p>',
  "<p>No military service is recorded for him in the sources cited here.</p>",
  '<p>Son: ' + PL("benjamin-tufts-1704", "Benjamin Tufts (c. 1704&ndash;1774)") + ' (' + WY(971) + '). His own parentage is not given on this page.</p>',
  "<strong>Identity and dates:</strong> this short page rests on Wyman&rsquo;s cross-reference &ldquo;Son of John 28.&rdquo; His dates, wife and parents, and whether he is one of the other John Tufts profiles on this site, have not been checked. Note: Pending further work.",
  "<p>His marriage is not given on this page. Note: Pending further work.</p>",
  [("benjamin-tufts-1704", "father John Tufts of Medford", "son Benjamin Tufts (c. 1704&ndash;1774)")])
print("john father added")


exec(open("tools/benjamin_children_1129.py").read())
