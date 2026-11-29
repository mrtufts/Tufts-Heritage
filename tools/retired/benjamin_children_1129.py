# Daily research run 2026-11-29: the other children of Benjamin Tufts (c.1704-1774), Wyman p. 971 [69].
_BF = "benjamin-tufts-1704"
_F = lambda: PL(_BF, "Benjamin Tufts (c. 1704&ndash;1774)")
_W971 = "Benjamin 69. Son of John 28; m. (1) Mary Hutchinson, who d. Jan. 26, 1743, &aelig;. 34; (2) Hannah Johnson of Woburn, Nov. 12, 1743; d. Nov. 17, 1774, &aelig;. 70, g. s. at Medford. Issue.&mdash;i. Benjamin, b. Nov. 15, 1731; m. (1) Esther Lynde; d. 1804. ii. Mary. iii. Phebe. iv. Sarah. v. John. vi. Hutchinson, 174[0?]. vii. Francis, 1744. viii. Hannah, Dec. 14, 1745; m. Watts Turner [12]. ix. Martha, Aug. 10, 1753; m. Thomas Bradshaw. x. Abigail, March 9, 1757; m. Daniel Tufts [50]. &hellip; Will, Nov. 15 (pro. 28) 1774, devised to 8 chn.; to 3 chn. of dau. Sarah, viz., Stephen, Francis and Anna; to dau. Hannah&rsquo;s child Hannah."
_MOM1 = "Mary (Hutchinson) Tufts, his first wife, who died on 26 January 1743"
_MOM2 = "Hannah (Johnson) Tufts of Woburn, his second wife, married on 12 November 1743"
_SIBS = "Wyman lists ten children of Benjamin Tufts: Benjamin (1731&ndash;1804), Mary, Phebe, Sarah, John, Hutchinson, Francis, Hannah, Martha and Abigail (" + WY(971) + "). The will of 15 November 1774 provided for eight living children (" + WY(971) + "). See the family list on " + PL(_BF, "their father&rsquo;s page") + "."
def _bc(slug, name, dates, born, died, era, line, bio, unv, sp, mother, rels=()):
    _nf_new(slug, name, dates, "Medford, Mass.", born, died, era, line,
      bio + Q(_W971, WY(971)),
      "<p>No military service is recorded in the sources cited here.</p>",
      "<p>Father: " + _F() + ". Mother: " + mother + ". " + _SIBS + "</p>",
      unv + " Note: Pending further work.", sp,
      [(_BF, line.split(";")[0].replace("Daughter of Benjamin", "daughter").replace("Son of Benjamin", "son") if False else ("daughter " if "Daughter" in line else "son ") + name, "father Benjamin Tufts (c. 1704&ndash;1774)")] + list(rels))
_UM = "probably " + _MOM1 + ", judging from the order in which Wyman lists the children; not confirmed"
_bc("mary-tufts-dau-benjamin-1704", "Mary Tufts, daughter of Benjamin", "[birth date not found] &ndash; [death date not found]", "", "", "Colonial",
  "Daughter of Benjamin Tufts (c. 1704&ndash;1774) of North Medford",
  "<p>Mary Tufts was a daughter of " + _F() + ", farmer of North Medford, and is listed second among his ten children (" + WY(971) + ").</p>",
  "<strong>Dates, marriage and mother</strong> are not given by Wyman. She is listed after her brother Benjamin (b. 1731), so she was probably born in the 1730s.",
  "<p>Her marriage is not given on this page.</p>", _UM)
_bc("phebe-tufts-dau-benjamin-1704", "Phebe Tufts, daughter of Benjamin", "[birth date not found] &ndash; [death date not found]", "", "", "Colonial",
  "Daughter of Benjamin Tufts (c. 1704&ndash;1774) of North Medford",
  "<p>Phebe Tufts was a daughter of " + _F() + " of North Medford, listed third among his ten children (" + WY(971) + ").</p>",
  "<strong>Dates, marriage and mother</strong> are not given by Wyman; she was probably born in the 1730s.",
  "<p>Her marriage is not given on this page.</p>", _UM)
_bc("sarah-tufts-dau-benjamin-1704", "Sarah Tufts, daughter of Benjamin", "[birth date not found] &ndash; before Nov. 1774?", "", "", "Colonial",
  "Daughter of Benjamin Tufts (c. 1704&ndash;1774); mother of Stephen, Francis and Anna",
  "<p>Sarah Tufts was a daughter of " + _F() + " of North Medford. Her father&rsquo;s will of 15 November 1774 left bequests to her three children, Stephen, Francis and Anna, rather than to Sarah herself, which suggests that she had died by then (" + WY(971) + ").</p>",
  "<strong>Her husband&rsquo;s name</strong>, and so her children&rsquo;s surname, is not given by Wyman. Her death before November 1774 is inferred from the will, not recorded. Dates and mother not found.",
  "<p>She married, but her husband is not named in the source cited here. Children named in her father&rsquo;s will: Stephen, Francis and Anna (" + WY(971) + ").</p>", _UM)
_bc("francis-tufts-1744", "Francis Tufts (b. 1744)", "1744 &ndash; [death date not found]", "1744", "", "Colonial",
  "Son of Benjamin Tufts (c. 1704&ndash;1774) and Hannah (Johnson) Tufts",
  "<p>Francis Tufts was born in 1744, a son of " + _F() + " of North Medford and, by the date, of his second wife Hannah Johnson of Woburn (" + WY(971) + ").</p>",
  "<strong>Day and month of birth, marriage and death</strong> are not given by Wyman. Not to be confused with " + PL("francis-tufts-41-4", "Lieut. Francis Tufts (1756&ndash;1823)") + ".",
  "<p>His marriage is not given on this page.</p>", "probably " + _MOM2 + " (he was born in 1744)")
_bc("hannah-tufts-turner-1745", "Hannah Tufts Turner (b. 1745)", "14 Dec. 1745 &ndash; [death date not found]", "1745", "", "Colonial",
  "Daughter of Benjamin Tufts (c. 1704&ndash;1774); wife of Watts Turner",
  "<p>Hannah Tufts was born on 14 December 1745, a daughter of " + _F() + " and his second wife, Hannah Johnson. She married Watts Turner. Her father&rsquo;s will of 1774 left a bequest to her child Hannah (" + WY(971) + ").</p>",
  "<strong>Date of marriage and death</strong> are not given here. The daughter Hannah named in the will is presumed to be a Turner.",
  "<ul><li><strong>Watts Turner</strong> (Wyman&rsquo;s Turner [12]); date of marriage not given here (" + WY(971) + ").</li></ul>", _MOM2)
_bc("martha-tufts-bradshaw-1753", "Martha Tufts Bradshaw (b. 1753)", "10 Aug. 1753 &ndash; [death date not found]", "1753", "", "Colonial",
  "Daughter of Benjamin Tufts (c. 1704&ndash;1774); wife of Thomas Bradshaw",
  "<p>Martha Tufts was born on 10 August 1753, a daughter of " + _F() + " and Hannah (Johnson) Tufts, and married Thomas Bradshaw (" + WY(971) + "). When her mother&rsquo;s widow&rsquo;s dower was divided in 1796, the 20-acre west lot on the Stoneham road went to Martha (" + WY(971) + ").</p>"
  + "<p>A Thomas Bradshaw was one of the Medford brickmakers of the <a href=\"{P}businesses.html#fountain-yards\">Fountain Yards</a>, together with her brothers Hutchinson and Benjamin Tufts (Brooks, p. 356).</p>",
  "<strong>Thomas Bradshaw the brickmaker</strong> of the Fountain Yards is probably her husband, but this has not been proved. Date of marriage and death not found.",
  "<ul><li><strong>Thomas Bradshaw</strong>; date of marriage not given here (" + WY(971) + ").</li></ul>", _MOM2)
_bc("abigail-tufts-1757", "Abigail Tufts (b. 1757), wife of Daniel Tufts", "9 Mar. 1757 &ndash; [death date not found]", "1757", "", "Colonial",
  "Daughter of Benjamin Tufts (c. 1704&ndash;1774); wife of Daniel Tufts the brickmaker; mother of Charles Tufts",
  "<p>Abigail Tufts was born on 9 March 1757, the youngest child of " + _F() + " and Hannah (Johnson) Tufts. She married her kinsman " + PL("daniel-tufts", "Daniel Tufts (1753&ndash;1839), brickmaker") + " (" + WY(971) + "). Their sons were " + PL("daniel-tufts-jr-1776", "Daniel (b. 1776)") + ", Gilbert (b. 1778), " + PL("charles-tufts-1781", "Charles (b. 1781)") + ", the donor of the Walnut Hill land for Tufts College, and Nathan (b. 1786) (Wyman, p. 968).</p>",
  "<strong>Date of marriage and death</strong> are not given here.",
  "<ul><li>" + PL("daniel-tufts", "Daniel Tufts (1753&ndash;1839)") + ", brickmaker, son of Nathan and Mary (Adams) Tufts (Wyman, pp. 967&ndash;968).</li></ul>", _MOM2,
  [("daniel-tufts", "wife Abigail Tufts (b. 1757)", "husband Daniel Tufts (1753&ndash;1839)"),
   ("charles-tufts-1781", "mother Abigail Tufts (b. 1757)", "son Charles Tufts (1781&ndash;1876)"),
   ("daniel-tufts-jr-1776", "mother Abigail Tufts (b. 1757)", "son Daniel Tufts Jr. (b. 1776)")])
# Hutchinson Tufts: parentage from Wyman
if _up_get("hutchinson-tufts"):
    _nf_rel("hutchinson-tufts", _BF, "son Hutchinson Tufts", "father Benjamin Tufts (c. 1704&ndash;1774)")
    _up_add("hutchinson-tufts", '<p id="wyman-parentage">Wyman lists Hutchinson Tufts, born in the 1740s (the year is unclear in the scan, probably 1740), as the sixth child of ' + _F() + ' and his first wife, Mary Hutchinson, whose surname he carried (' + WY(971) + '). His sister ' + PL("martha-tufts-bradshaw-1753", "Martha") + ' married Thomas Bradshaw, who worked the Fountain Yards with him.</p>', 'id="wyman-parentage"')
    _up_unv("hutchinson-tufts", "<strong>Birth year:</strong> printed as &ldquo;174o&rdquo; in the scanned text of Wyman, p. 971; probably 1740. Identification of the brickmaker with Benjamin&rsquo;s son is likely but not proved.")
else:
    print("WARN hutchinson-tufts not found")
_up_add(_BF, '<p id="all-children">All ten children (' + WY(971) + '): ' + PL("benjamin-tufts", "Benjamin") + ' (b. 15 Nov. 1731); ' + PL("mary-tufts-dau-benjamin-1704", "Mary") + '; ' + PL("phebe-tufts-dau-benjamin-1704", "Phebe") + '; ' + PL("sarah-tufts-dau-benjamin-1704", "Sarah") + ' (her children Stephen, Francis and Anna are named in the will); John (see ' + PL("john-tufts-19-5", "John Tufts of Malden") + '); ' + PL("hutchinson-tufts", "Hutchinson") + ' (174[0?]); ' + PL("francis-tufts-1744", "Francis") + ' (1744); ' + PL("hannah-tufts-turner-1745", "Hannah") + ' (b. 14 Dec. 1745, m. Watts Turner); ' + PL("martha-tufts-bradshaw-1753", "Martha") + ' (b. 10 Aug. 1753, m. Thomas Bradshaw); ' + PL("abigail-tufts-1757", "Abigail") + ' (b. 9 Mar. 1757, m. Daniel Tufts). The inventory lists a 30-acre east lot (Jenner) bounded west by Peter Tufts and a 20-acre west lot on the Stoneham road; the whole estate was valued at &pound;1008.</p>', 'id="all-children"', field="family")
_up_unv("john-tufts-father-of-benjamin", "<strong>Possible error in Wyman:</strong> Wyman&rsquo;s own entry for John [28] (pp. 962&ndash;963) has him marrying Elizabeth Sargent on 28 March 1723 and dying on 16 August 1725 in his 36th year, with a son John born in 1723. A man born about 1690 could not be the father of Benjamin (born about 1704), so the cross-reference &ldquo;Son of John 28&rdquo; on p. 971 is probably a misprint for another John.")
print("benjamin_children_1129 done")

