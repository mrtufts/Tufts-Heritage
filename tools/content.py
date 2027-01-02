# Site content. Every book citation has an exact quote, its printed page, and a page scan.
import json
IMG = "{P}sources/images/"
def Q(text, cite, scans=(), note=""):
    links = " &middot; ".join(f'<a href="{IMG}{s}">page scan</a>' for s in scans)
    return f'<blockquote>&ldquo;{text}&rdquo;</blockquote>\n<p class="cite">{cite}{(" &middot; " + links) if links else ""}{(" " + note) if note else ""}</p>'
def TA(text, cite=""):
    return f'<p class="tufts-assoc"><strong>Tufts association:</strong> {text}{(" <span class=\"cite\">(" + cite + ")</span>") if cite else ""}</p>'
def UNV(text):
    return f'<div class="flag"><h3>&#9873; Unverified</h3><p>{text}</p></div>'
MSS = "<em>Massachusetts Soldiers and Sailors of the Revolutionary War</em>, vol. XVI (1907)"
WILD = "Helen Tilden Wild, <em>Medford in the Revolution</em> (1903)"
WYMAN = "Thomas Bellows Wyman, <em>The Genealogies and Estates of Charlestown</em>, vol. II (1879)"
JONES = "Alvin Lincoln Jones, <em>Under Colonial Roofs</em> (1894)"
TFH = "Jay Franklin Tufts, <em>Tufts Family History 1633&ndash;1963</em> (secondary source)"
CHASE = "Ellen Chase, <em>The Beginnings of the American Revolution</em>, vol. III (1910)"
exec(open("tools/maps.py").read())

# ---------------- Profiles ----------------
PROFILES = [
 dict(slug="peter-tufts-jr", name="Peter Tufts Jr.", dates="1753 &ndash; [death year unverified]", town="Medford", born="1753", died="", era="The Revolution", line="Peter Tufts of Winter Hill",
  bio="""<p>Peter Tufts Jr. was born in 1753, the son of Peter and Anne (Adams) Tufts of Winter Hill. On April 19, 1775, the day his parents marked their twenty-fifth wedding anniversary, he marched from Medford with Capt. Isaac Hall's company on the Lexington alarm. Medford later listed his name on its monument to the town's First Company of Minute Men.</p>""",
  service=Q("TUFTS, PETER, Jr., Medford. Private, Capt. Isaac Hall's co., Col. Thomas Gardner's regt., which assembled April 19, 1775; service, 5 days; also, account of money paid by persons to hire men to go to Canada [year not given], examined [p. 137] and allowed by a committee at Medford Oct. 8, 1776; also, account of money paid by persons to hire men who went to New York in Sept., 1776, examined and allowed by a committee at Medford Jan. 13, 1777. [p. 138]", MSS+", pp. 137&ndash;138", ["mss-v16-p137.jpg","mss-v16-p138.jpg"]) +
   Q("TUFTS, PETER, JR. Private, Lexington alarm; loaned money for bounty paid to men enlisting July and Sept., 1776; served guarding troops of convention, 1778.", WILD+", p. 52", ["wild-medford-in-revolution-p52.jpg"]) +
   Q("TUFTS PETER JR.", "Roster of the First Company of Minute Men, monument erected by the City of Medford (1925)", ["medford-1925-monument.jpg"], ""),
  family=Q("Son of Peter and Anne (Adams) of Winter Hill; born 1753; married Hannah Adams; died 1836.", WILD+", p. 52", ["wild-medford-in-revolution-p52.jpg"]) +
   Q("PETER 38. Son of Peter 37; m. HANNAH ADAMS [19] July 22, 1773, at Camb., who d. 1816, &aelig;. 60 (tablet with Bernard).", WYMAN+", p. 965", ["wyman-v2-p965.jpg"]) +
   Q("ii. Peter, Jan. 9, 1753.", WYMAN+", p. 965 (issue of Peter 37)", ["wyman-v2-p965.jpg"]),
  unverified="Death year. Wild (p. 52) prints &ldquo;died 1836.&rdquo; Secondhand web sources for DAR ancestor A116812 give 1832. Wyman gives no death date. A separate MSS entry, &ldquo;TUFTS, PETER. Private, Capt. Benjamin Blaney's co., Col. Eleazer Brooks's regt. of guards; joined Jan. 23, 1778&rdquo; (p. 137), gives no town, so it is not attached to him here."),
 dict(slug="cotton-tufts", name="Dr. Cotton Tufts", dates="[birth year not in sources seen] &ndash; 1815", town="Medford; Weymouth", born="", died="1815", era="The Revolution", line="Dr. Simon Tufts",
  bio="""<p>Dr. Cotton Tufts was born in Medford, the son of Dr. Simon Tufts. He practiced medicine in Weymouth until his death in 1815. A family history records his ties to the Adams family: John Adams noted dining with him in 1796. The same history credits him with service as a state senator and as a delegate to the convention that adopted the Constitution. These points come from a 20th-century secondary source and are quoted as written.</p>""",
  service=Q("Dr. Cotton Tufts besides practicing medicine in Weymouth was a State Senator for many years; also a delegate to the convention which adopted the constitution of the United States; Always an ardent Federalist.", TFH+", p. 35", ["tufts-family-history-p35.jpg"]) +
   '<p class="note">No entry for Cotton Tufts appears among the Tufts entries in '+MSS+', pp. 131&ndash;140.</p>',
  family=Q("Dr. Tufts was Dr. Cotton Tufts, born in Medford, the son of Dr. Simon Tufts, first Physician of Medford, and probably also of Massachusetts. Dr. Cotton Tufts started his medical practice in Weymouth and remained there until his death in 1815. His first wife was Lucy Quincy; he later married Susanna Warner.", TFH+", p. 37 (printed page number per archive.org page map; not legible on the scan)", ["tufts-family-history-p37.jpg"]) +
   Q("July 17, 1796, yesterday Dr. Tufts and family, also Mr. Otis, (presumably a friend of both families) dined with me.", TFH+", p. 37, quoting John Adams's diary", ["tufts-family-history-p37.jpg"]),
  unverified="Birth year, Harvard class, and the claims of state senate and ratifying-convention service come only from the secondary source above. Not yet checked against primary records. The same page lists &ldquo;Cotton, Jr. (Esq), (1791-1872)&rdquo; with dates identical to &ldquo;Quincy (1791-1872)&rdquo;, an apparent error in the source (p. 35)."),
 dict(slug="zachariah-tufts", name="Zachariah Tufts", dates="[dates not in sources seen]", town="Woburn", born="", died="", era="The Revolution", line="Undetermined",
  bio="""<p>Two entries under the name Zachariah Tufts of Woburn appear in <em>Massachusetts Soldiers and Sailors</em>. The first follows a private in Capt. John Wood's company through 1775, in camp at Medford and Cambridge. The second is a 1780 descriptive list of a man aged 21, engaged for Woburn for three years.</p>""",
  service=RW_mark("pistol")+Q("TUFTS, ZACHARIAH, Woburn. List of men belonging to Capt. John Wood's co. who took the oath in Middlesex Co. May 27, 1775, required by Congress to be taken by the Mass. army; also, Capt. Wood's (5th) co., Col. Samuel Gerrish's regt.; order for advance pay, signed by said Tufts and others, dated Cambridge, June 1, 1775; also, Private, Capt. Wood's co., Lieut. Col. Loammi Baldwin's (late Col. Gerrish's) 38th (also given 37th) regt.; muster roll dated Aug. 1, 1775; enlisted May 5, 1775; service, 88 days; &hellip;", MSS+", p. 140", ["mss-v16-p140.jpg"]) +
   RW_mark("musket")+Q("TUFTS, ZACHARIAH. Descriptive list of men raised in Middlesex Co., agreeable to resolve of Dec. 2, 1780, as returned by Joseph Hosmer, Superintendent for said county; age, 21 yrs.; stature, 5 ft. 9 in.; complexion, light; hair, light; eyes, blue; occupation, laborer (also given farmer); engaged for town of Woburn; engaged April 1, 1781; term, 3 years.", MSS+", p. 140", ["mss-v16-p140.jpg"]),
  family="<p>No family connection has been found in the sources seen.</p>",
  unverified="Whether the two Woburn entries are the same man. A man aged 21 in 1780&ndash;81 would have been about 15 in 1775. They are shown together only because the name and town match."),
 dict(slug="william-tufts", name="William Tufts (several men)", dates="See entries", town="Bedford; Medford; others not given", born="", died="", era="The Revolution", line="Undetermined",
  bio="""<p>Several different men named William Tufts served in the Revolution. This page lists each record separately. It does not merge them, because the records do not show which entries belong to the same man.</p>""",
  service=RW_mark("pistol")+Q("TUFTES, WILLIAM. Private, Capt. Samuel Ward's co., Col. Solomon Lovell's regt.; service, 5 days, subsequent to March 10, 1776. Roll sworn to in Suffolk Co.", MSS+", p. 131 (spelled Tuftes)", ["mss-v16-p131.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, WILLIAM, Bedford. List of men mustered by Nathaniel Barber, Muster Master for Suffolk Co., dated Boston, April 13, 1777; Capt. Pettengill's co., Col. Wesson's regt.; reported received State bounty.", MSS+", p. 139", ["mss-v16-p139.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, WILLIAM, Medford. Private, Capt. Stephen Dana's co., Col. McIntosh's (McIntosh's) regt.; arrived at camp March 19 [1778]; discharged April 5 [1778]; service, 18 days, at the Lines at Boston.", MSS+", p. 139", ["mss-v16-p139.jpg"]) +
   RW_mark("musket")+Q("TUFTS, WILLIAM. 2d Lieutenant, Capt. Ezekiel Knowlton's co.; list of officers chosen to command three companies drafted from [Brig.] Jonathan Warner's brigade to serve at and about Boston, as returned by said Warner to Maj. Gen. Warren, July 27, 1776.", MSS+", p. 139", ["mss-v16-p139.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, WILLIAM. Private, Capt. Nathan Sergant's co. of guards; entered service Feb. 3, 1779; discharged May 3, 1779; service, 3 mos.; company raised for service under Maj. Gen. Gates at and about Boston.", MSS+", p. 139", ["mss-v16-p139.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, WILLIAM. Private, Capt. Stephen Frost's co., Col. Cyprian How's regt.; entered service July 31, 1780, 3 days preceding march; discharged Nov. 1, 1780; service 3 mos. 2 days (also given 96 days), at Rhode Island, including travel (60 miles) home; regiment raised for 3 months.", MSS+", p. 140", ["mss-v16-p140.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, WILLIAM, Jr. Account of money paid by persons to hire men to go to Canada [year not given], examined and allowed by a committee at Medford Oct. 8, 1776.", MSS+", p. 140", ["mss-v16-p140.jpg"]),
  family=RW_mark("musket")+Q("TUFTS, WILLIAM. Served at lines at Boston, 1776; in Col. Wesson's Regt., 1777. Son of William and Catherine (Tufts); born 1762; killed 1777.", WILD+", p. 53", ["wild-medford-in-revolution-p53.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, WILLIAM, 4TH. Joined army at Clavarack, 1779, for 3 mos.; signature on original receipt for bounty in archives.", WILD+", p. 53", ["wild-medford-in-revolution-p53.jpg"]),
  unverified="Which MSS entries match Wild's William (b. 1762, killed 1777) or William 4th. Wild's &ldquo;Col. Wesson's Regt., 1777&rdquo; resembles the MSS Bedford entry, but MSS gives the town as Bedford, so they are not linked here."),
 dict(slug="samuel-tufts", name="Samuel Tufts (several men)", dates="See entries", town="Medford; Brookline; others not given", born="", died="", era="The Revolution", line="Undetermined",
  bio="""<p>Many records name a Samuel Tufts, most of them from Medford. Medford itself told its Samuels apart as Samuel, Samuel Jr., and Samuel 3d. Each record appears separately below. Matches with Wild's biographical notes are given only where the details agree closely.</p>""",
  service=RW_mark("pistol")+Q("TUFTS, SAMUEL, Brookline. Petition dated Camp at Hull, Sept. 17, 1776, signed by said Tufts and others belonging to battalion stationed at Hull, asking for increase and payment of wages; also, Private, Capt. William Warner's co., Col. Josiah Whitney's regt.; service from May 19, 1776, 4 days preceding march, to Nov. 1, 1776, 5 mos. 13 days; &hellip;", MSS+", p. 138", ["mss-v16-p138.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL, Medford. Private, Capt. Isaac Hall's co., Col. Thomas Gardner's regt., which assembled April 19, 1775; service, 5 days.", MSS+", p. 138", ["mss-v16-p138.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL (also given SAMUEL, Jr.), Medford. &hellip; Private, Capt. Walton's co.; enlisted Dec. 9, 1776; discharged Dec. 21, 1776; company detached for service at Noddle's Island; also, receipt dated Medford, signed by Joseph Tufts, for wages due his son, said Samuel Tufts, for service at Noddle's Island in Dec., 1776.", MSS+", p. 138", ["mss-v16-p138.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL, Medford. List of men raised for the 6 months service &hellip; pay roll for 6 months men raised by the town of Medford for service in the Continental Army during 1780; marched to camp July 4, 1780; discharged Dec. 20, 1780; service, 5 mos. 28 days, including travel (220 miles) home.", MSS+", p. 138", ["mss-v16-p138.jpg"]) +
   RW_mark("musket")+Q("TUFTS, SAMUEL, Medford (also given Boston). List of men raised to serve in the Continental Army from 1st Middlesex Co. regt., as returned by Lieut. Stephen Hall; residence, Medford; engaged for town of Medford; joined Capt. King's co., Col. Marshall's regt.; term, 3 years; &hellip;", MSS+", p. 138", ["mss-v16-p138.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL, Jr. Private, Capt. Isaac Hall's co.; service, 4 days; company marched from Medford by order of Gen. Washington at the time of taking Dorchester Heights in March, 1776; &hellip;", MSS+", p. 139", ["mss-v16-p139.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL, 3d, Medford. Private, Capt. Isaac Hall's co., Col. Thomas Gardner's regt., which assembled April 19, 1775; service, 5 days.", MSS+", p. 139", ["mss-v16-p139.jpg"]) +
   '<p class="note">'+RW_mark('pistol')+'MSS p. 139 also lists a Samuel Tufts in Capt. Benjamin Blaney&rsquo;s co. of guards (1778), in Capt. Nathan Sargeant&rsquo;s co. &ldquo;stationed at Winter Hill&rdquo; (1778&ndash;79), and in Capt. John Metcalf&rsquo;s co. (1783, &ldquo;[See Samuel Twist.]&rdquo;). <a href="'+IMG+'mss-v16-p139.jpg">Page scan</a></p>',
  family=RW_mark("pistol")+Q("TUFTS, SAMUEL. Private, Walton's Co. at Noddle's Island, 1776; wages paid to his father, Joseph Tufts. Born 1759 or 1760; his mother's name was Hannah; married Martha Upham; died in Westford, 1818 or 1819; occupation, dyer.", WILD+", p. 52 (matches the MSS Noddle's Island entry: father Joseph Tufts)", ["wild-medford-in-revolution-p52.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL. Enlisted, 1780, for 6 mos.; age 19. Son of Samuel and Hannah (Tufts); born April, 1761; taxed 1781.", WILD+", p. 52", ["wild-medford-in-revolution-p52.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL, 3D. Private, Lexington alarm; paid money for bounty to men going to N. Y. (Called Jr., 1776.) Born 1752; son of William and Mary (Francis); married Margaret Hodgkins of Ipswich before 1779; died Nov. 20, 1815; gravestone in Salem Street Cemetery.", WILD+", p. 53", ["wild-medford-in-revolution-p53.jpg"]) +
   RW_mark("pistol")+Q("TUFTS, SAMUEL. Private, Lexington alarm, loaned money to pay bounty July, 1776 (archives). Committee of safety, 1779 (town records). Son of Joseph and Lydia (Francis); born Aug. 16, 1732; married Hannah Tufts; died 1818; aged 86; gravestone, Salem Street Cemetery.", WILD+", p. 52", ["wild-medford-in-revolution-p52.jpg"]),
  unverified="Which Medford Samuel is which across sources. Wild p. 53 says Samuel 3d was &ldquo;Called Jr., 1776,&rdquo; so the MSS &ldquo;Samuel, Jr.&rdquo; and &ldquo;Samuel (also given Samuel, Jr.)&rdquo; entries could belong to different men. They are not merged."),
 dict(slug="barnabas-tufts", name="Barnabas Tufts", dates="[dates not in sources seen]", town="Gloucester", born="", died="", era="The Revolution", line="Undetermined",
  bio="<p>Barnabas Tufts of Gloucester served as a drummer in Col. Wigglesworth's regiment. He was paid travel allowance for the 360-mile journey home from Albany.</p>",
  service=Q("TUFTS, BARNABAS, Gloucester. Drummer, Capt. Nicholas Blasdel's co., Col. Wigglesworth's regt.; pay abstract for travel allowance, etc., from Albany home; 360 miles travel allowed said Tufts; warrant allowed in Council Jan. 21, 1777.", MSS+", p. 131", ["mss-v16-p131.jpg"]),
  family="<p>No family connection has been found in the sources seen.</p>",
  unverified="Birth, death, and parentage are not in the sources seen."),
 dict(slug="caleb-tufts", name="Caleb Tufts", dates="1762 &ndash; 1852 (per Wild; identity with MSS entry unconfirmed)", town="Medford; later Mystic, Conn.", born="1762", died="1852", era="The Revolution", line="Undetermined",
  bio="<p>A Caleb Tufts credited to Medford enlisted in December 1776 to guard stores at and about Boston, and served again in a company of guards in 1779. Wild's Medford list includes a Caleb Tufts born in 1762 who later settled in Mystic, Connecticut.</p>",
  service=Q("TUFTS, CALEB. Private, Capt. Caleb Brooks's co., Col. Dike's regt.; muster roll for Dec., 1776&ndash;Feb., 1777; credited to town of Medford; enlisted Dec. 14, 1776; service guarding stores at and about Boston; regiment raised to serve until March 1, 1777; also, Capt. Nathan Sergant's co. of guards; entered service Feb. 3, 1779; discharged May 7, 1779; service, 3 mos. 3 days; company raised for service under Maj. Gen. Gates at and about Boston.", MSS+", p. 132", ["mss-v16-p132.jpg"]),
  family=Q("TUFTS, CALEB. Served 3 mos., 1776. Taxed in Medford, 1785; son of Samuel and Hannah (Tufts); born Sept. 5, 1762; married, 1787, Rebecca Burrows; settled in Mystic, Conn.; died in Mystic, 1852; occupation, brick-layer and farmer.", WILD+", p. 50", ["wild-medford-in-revolution-p50.jpg"]),
  unverified="That Wild's Caleb (b. 1762) is the man in the MSS entry. Both are tied to Medford, but Wild's &ldquo;3 mos., 1776&rdquo; does not exactly match the MSS dates."),
]


TK = "<em>Tufts Kinsmen</em>, Vol. II"
KIN = {
 "peter-tufts-jr": f"""<p>Vol. II, which covers generations 7 and 8, places Peter Tufts Jr. as <strong>Peter5</strong> in the line &ldquo;from Peter5, Peter4, Peter3, John2, Peter1.&rdquo; It also records the families of four of his sons: Peter6 and Martha (Locke) Tufts, Joel6 and Sarah (Butterfield) Tufts, Thomas6 and Sarah (Barrows) Tufts, and Aaron6 and Mehitable (Pearson) Tufts. All are cross-referenced to Vol. I family 129 (children 129-2, 129-4, 129-6, 129-10). <span class="cite">({TK}, pp. 145, 149, 150, 151)</span></p>
<p>His grandson Peter7 is listed as &ldquo;PETER7 TUFTS, 3rd, leather manufacturer,&rdquo; born 3 Sep. 1798 in Charlestown. <span class="cite">({TK}, p. 145)</span></p>
<p class="note">Identity match: strong. The line and his son Peter6&rsquo;s marriage to Martha Locke agree with Wyman, p. 965.</p>""",
 "caleb-tufts": f"""<p>Vol. II records the family of Ezekiel6 and Ann C. (Williams) Tufts (Vol. I ref. 111-1), &ldquo;from Caleb5, Samuel4, Joseph3, Jonathan2, Peter1.&rdquo; Their children were born in Groton, New London County, Connecticut, near Mystic. <span class="cite">({TK}, p. 115)</span></p>
<p class="note">Identity match: strong for Wild&rsquo;s Caleb (son of Samuel; settled in Mystic, Conn.). It is still only a <strong>possible match</strong> for the MSS Caleb credited to Medford.</p>""",
 "barnabas-tufts": f"""<p>Vol. II records the family of Richard6 and Rhoda (Goss) Tufts (Vol. I ref. 90-6), &ldquo;from Barnabas5, John4, James3, Jonathan2, Peter1.&rdquo; Their children were born in &ldquo;Gloucester [Rockport]&rdquo; from 1812. <span class="cite">({TK}, p. 77)</span></p>
<p class="note"><strong>Possible match</strong> to the MSS Barnabas Tufts of Gloucester. The town agrees, but Vol. II gives no service record or dates for Barnabas5.</p>""",
 "william-tufts": f"""<p>Vol. II records the family of Nathan6 and Sarah (Trefrey) Tufts (Vol. I ref. 93-1), &ldquo;from William5, William4, James3, Jonathan2, Peter1.&rdquo; Their children were born in Medford, starting with Sarah7, born 9 Apr. 1780. <span class="cite">({TK}, p. 83)</span> Wild (p. 52) names Nathan Jr. of Medford as the son of William and Susanna, married to Sarah Trefrey.</p>
<p class="note"><strong>Possible match</strong> only: William5 lived in Medford, but Vol. II does not say which, if any, of the MSS William entries is his.</p>""",
 "samuel-tufts": f"""<p>Vol. II traces several separate Samuel5 lines. These include &ldquo;Samuel5, William4, James3, Jonathan2, Peter1&rdquo; (p. 96), &ldquo;Samuel5, Joseph4, Joseph3, Jonathan2, Peter1&rdquo; (pp. 107&ndash;111), and &ldquo;Samuel5, Samuel4, Joseph3, Jonathan2, Peter1&rdquo; (p. 114). <span class="cite">({TK})</span></p>
<p class="note"><strong>Possible matches</strong> only. Wild&rsquo;s Samuel 3d was the son of William, his Samuel b. 1732 the son of Joseph, and his Samuel b. 1761 the son of Samuel. These fit the three lines above in parentage, but Vol. II gives no service or dates for any Samuel5. None is attached to a specific MSS entry.</p>""",
}

exec(open("tools/kinsmen_v1.py").read())

def profile(p):
    body = f'''<section id="biography"><h2>Biography</h2>{p["bio"]}</section>
{{DIV}}
<section id="service"><h2>Service Record</h2><p><strong>Town:</strong> {p["town"]} &middot; <strong>Dates:</strong> {p["dates"]}</p>{p["service"]}</section>
{{DIV}}
<section id="family"><h2>Family Connection</h2>{p["family"]}</section>
{('<section id="kinsmen"><h2>From <em>Tufts Kinsmen</em></h2>' + KIN[p["slug"]] + '</section>') if p["slug"] in KIN else ''}
<section id="unverified">{UNV(p["unverified"]) if p["unverified"].strip() else ""}</section>
<p><a href="{{P}}people.html">&larr; All people</a> &middot; <a href="{{P}}generations/revolution.html#profiles">The Revolution</a></p>'''
    page(f'profiles/{p["slug"]}.html', f'{p["name"]} | Tufts Lineage &amp; Legacy', "The Revolution &middot; " + (p.get("kicker") + " " if p.get("kicker") else "") + "Profile", p["name"], f'{p["dates"]} &middot; {p["town"]}', body)
exec(open("tools/artifacts.py").read())
dp_fill_profiles()
for p in PROFILES: profile(p)
def _person_rec(name, slug, born, died, era, line, town, profile):
    rec = dict(name=name, slug=slug, born=born, died=died, era=era, line=line, town=town, profile=profile)
    if slug in RW_SERVICE:
        rec["rw"] = RW_SERVICE[slug]
    return rec
json.dump([_person_rec(p["name"], p["slug"], p["born"], p["died"], p["era"], p["line"], p["town"], f'profiles/{p["slug"]}.html') for p in PROFILES]
          + [r for r in [
             _person_rec("Peter Tufts of Winter Hill", "peter-tufts-winter-hill", "1728", "1791", "Colonial", "Peter Tufts of Winter Hill", "Charlestown (Winter Hill)", "generations/colonial.html#peter-1728")] if r["slug"] not in {p["slug"] for p in PROFILES}],
          open("data/people.json", "w"), indent=2)
dp_restore_people()

PROF_LIST = "<ul>" + "".join(f'<li><a href="{{P}}profiles/{p["slug"]}.html">{p["name"]}</a> ({p["town"]})</li>' for p in PROFILES) + "</ul>"

page("index.html", "Tufts Lineage &amp; Legacy", "From Colonial New England Onward", "Tufts Lineage &amp; Legacy", "The Tufts Family Across the Generations", '''
<section id="about">
  <h2>The Tufts Family Across the Generations</h2>
  <p>This site follows the Tufts family through the generations, from colonial New England onward. It covers the people, the family lines that connect them to descendants today, the places they lived and worked, and the letters and artifacts they left behind. Every statement is tied to a quoted source and a page scan, and anything not yet proven is marked Unverified.</p>
</section>
<nav class="timeline" aria-label="Timeline">
  <a href="generations/colonial.html"><strong>Colonial</strong>1638&ndash;1765</a>
  <a href="generations/revolution.html"><strong>The Revolution</strong>1765&ndash;1783</a>
  <a href="generations/19th-century.html"><strong>19th Century</strong></a>
  <a href="generations/modern.html"><strong>Modern</strong></a>
</nav>
{DIV}
<section id="featured">
  <h2>Featured Stories</h2>
  <div class="cards">
    <a class="card" href="stories/breymans-redoubt-1777.html"><img src="assets/images/saratoga-wilkinson-plan-1777.jpg" alt="Manuscript plan of Burgoyne&rsquo;s position at Bemis Heights, showing the action of 7 October 1777"><h3>The Charge at Breymann&rsquo;s Redoubt, 7 October 1777</h3><p>Eight Medford men in Capt. James Bancroft&rsquo;s company, among them three Tufts, in the assault that helped end Burgoyne&rsquo;s campaign. Wild, <em>Medford in the Revolution</em>, p. 19.</p></a>
    <a class="card" href="stories/malden-revolutionary-tablet.html"><img src="assets/images/malden-revolution-tablet-shannon-tufts.jpg" alt="Bronze Revolutionary tablet at Bell Rock Memorial Park, Malden, with the names of the town&rsquo;s soldiers and sailors"><h3>Malden&rsquo;s Revolutionary Tablet at Bell Rock</h3><p>Four Tufts names on the town&rsquo;s bronze, and the Malden company that marched on 19 April 1775. Photograph: private collection.</p></a>
    <a class="card" href="stories/medford-minuteman-memorial.html"><img src="sources/images/medford-1925-monument.jpg" alt="Bronze roster of the first company of minute men who assembled in Medford, April 19, 1775"><h3>The Medford Minute Men Memorial, 1925</h3><p>The bronze roster on the library lawn at 111 High Street, with nine men named Tufts. Wild, <em>Medford in the Revolution</em>, p. 7.</p></a>
    <a class="card" href="places.html#winter-hill"><img src="assets/images/featured-winter-hill.jpg" alt="Illustration: a rider at a Winter Hill farmhouse door by night, April 1775"><span class="ai-note">Artist&rsquo;s interpretation (AI-generated, 2026); not a historical image.</span><h3>Winter Hill, April 19, 1775</h3><p>&ldquo;Here he was soundly sleeping when Paul Revere came thundering up to the door.&rdquo; Jones, <em>Under Colonial Roofs</em>, p. 129.</p></a>
    <a class="card" href="profiles/peter-tufts-jr.html"><img src="assets/images/featured-minutemen-medford.jpg" alt="Illustration: minute men mustering on a Medford road, April 19, 1775"><span class="ai-note">Artist&rsquo;s interpretation (AI-generated, 2026); not a historical image.</span><h3>Peter Tufts Jr. of Medford</h3><p>Minute man on the Lexington alarm, Capt. Isaac Hall's company. <em>Mass. Soldiers and Sailors</em>, vol. XVI, p. 137.</p></a>
    <a class="card" href="profiles/cotton-tufts.html"><img src="assets/images/cotton-tufts-greenleaf-1804.jpg" alt="Dr. Cotton Tufts, portrait by Benjamin Greenleaf, 1804"><h3>Dr. Cotton Tufts of Weymouth</h3><p>The doctor who fought the &ldquo;putrid sore throat&rdquo; in 1751 also chaired Weymouth&rsquo;s Committee of Correspondence in 1775, voted to ratify the Constitution in 1788, and left 188 letters with John and Abigail Adams.</p></a>
    <a class="card" href="generations/19th-century.html#charles-tufts"><h3>Charles Tufts and Walnut Hill</h3><p>&ldquo;I will put a light on it.&rdquo; The land that became Tufts College. <em>Tufts Family History</em>, p. 139.</p></a>
    <a class="card" href="generations/colonial.html#anne-adams"><h3>Anne Adams Tufts</h3><p>Nursing the wounded after Bunker Hill, as told in a 1909 newspaper account.</p></a>
  </div>
  <p class="featured-more"><a href="stories.html#featured-stories">See all Featured Stories &rarr;</a></p>
</section>
{DIV}
<section>
  <h2>Our Standard</h2>
  <p>Every account here is drawn from primary and documented sources. Each book citation shows a page scan or an exact quote with its printed page number. Where a detail cannot yet be verified, we say so. See <a href="sources.html">Sources</a>.</p>
</section>''')

page("stories.html", "Featured Stories | Tufts Lineage &amp; Legacy", "Stories", "Featured Stories", "Stories from the Tufts family record", "")

page("generations/colonial.html", "Colonial 1638–1765 | Tufts Lineage &amp; Legacy", "Generations", "Colonial Era", "1638&ndash;1765", f'''
<section id="immigrant"><h2>Peter Tufts the Immigrant</h2>
<p>The Tufts families of Malden, Medford, and Charlestown descend from a Peter Tufts who came from England about 1638.</p>
{Q("Peter Tufts was a descendant in the fourth generation of another Peter who came over from England about 1638. He was the ancestor of the numerous families of the name in Malden, Medford, and Somerville. &hellip; He was born in 1617, probably at or near Malden, England; &hellip; He was made a freeman in 1665. His wife's name was Mary. She died in 1703, aged seventy-five. Peter died in 1700. They had nine children, of whom the third son was John, born in 1665.", JONES+", p. 128", ["jones-under-colonial-roofs-p128.jpg"])}
{UNV("Jones's statement that the immigrant was born &ldquo;probably at or near Malden, England&rdquo; is his own hedge. The English origin is not confirmed by a primary record here.")}
</section>
{{DIV}}
<section id="peter-1728"><h2>Peter Tufts of Winter Hill (1728&ndash;1791)</h2>
{Q("This Peter the third is called &ldquo;of Charlestown,&rdquo; and was born April 24, 1728. He married Anne Adams of Quincy, a relative of President John Adams.", JONES+", p. 129", ["jones-under-colonial-roofs-p129.jpg"])}
{Q("PETER 37. Son of Peter 36; m. ANN ADAMS [18] April 19, 1750, who d. Feb. 7, 1813, &aelig;. 84, g. s. &hellip; d. March 4, 1791, &aelig;. 63, g. s.", WYMAN+", p. 965", ["wyman-v2-p965.jpg"])}
{Q("PETER 36. Son of John 28; housewright; m. LYDIA BUCKNAM, who d. Oct. 31, 1776, in 72d yr., g. s.; d. Dec. 5, 1776, in 80th yr., g. s. Issue.&mdash;i. Nathan, b. May 14, 1724. ii. Peter, April 24, 1728.", WYMAN+", p. 964 (his parents)", ["wyman-v2-p964.jpg"])}
<h3>Parents</h3>
<p>His father was Peter Tufts (1697&ndash;1776) of Charlestown, a housewright, and his mother Lydia Bucknam of Malden. The Tufts genealogy in the <em>Register</em> records the father&rsquo;s birth (&ldquo;Peter, b. in Charlestown, 10 May, 1697&rdquo;, p. 301) and his marriage to &ldquo;Lydia, daughter of Joses and Judith (Worth) Bucknam of Maiden [Malden]&rdquo;, who &ldquo;died 31 October, 1776. He died 5 December, 1776&rdquo; (p. 304). Among their children it lists &ldquo;Peter, b. 24 April, 1728; m. Anne Adams&rdquo; and &ldquo;Timothy, b. 20 Jan., 1734&rdquo;. Booth calls this Peter &ldquo;the second son of Peter of Milk Row, born in 1728&rdquo;, who &ldquo;was established on a farm on Winter hill&rdquo; (<em>Historic Leaves</em>, vol. 1, no. 1, pp. 21&ndash;22). His brother was <a href="../profiles/timothy-tufts.html">Timothy Tufts</a>.</p>
<p class="cite">Larkin T. Tufts and Edward C. Booth, &ldquo;Tufts Genealogy&mdash;Earlier Generations,&rdquo; <em>NEHGR</em> 51 (July 1897), pp. 301, 304&ndash;305, <a href="https://books.google.com/books?id=hcgMAAAAYAAJ&amp;pg=PA301">Google Books</a>; Wyman, p. 964 (quoted above). WikiTree: father <a href="https://www.wikitree.com/wiki/Tufts-199">Tufts-199</a>; this Peter Tufts-62, as linked from Tufts-199.</p>
<p class="note">Note: Pending further work. The marriage date (August 1723, Malden) appears on WikiTree but not in the <em>Register</em> or Wyman; Malden vital records not yet checked.</p>
{UNV("WikiTree&rsquo;s biography of the father (Tufts-199) says he lived on Winter Hill, that Revere knocked at his door on April 18, 1775, and that he fought at Lexington aged 78. No printed source checked supports this. Booth and the <em>Register</em> place the Winter Hill farm with the son Peter (b. 1728), and the father was 77, not 78, in April 1775. The story appears to conflate father and son.")}
</section>
<section id="anne-adams"><h2>Anne Adams Tufts</h2>
{Q("She was born July 8, 1729, and died February 17, 1813.", JONES+", p. 129", ["jones-under-colonial-roofs-p129.jpg"])}
{Q("Anne Adams Tufts rendered notable service to her country during the Revolutionary War. After the battle of Bunker Hill, she assisted in binding up the wounds of many soldiers who were brought to her house, and later, when part of Burgoyne's army was encamped on Winter Hill, she went to camp and nursed all night the dying wife of one of the prisoners.", TFH+", p. 28, quoting the <em>Boston Journal</em>, June 22, 1909", ["tufts-family-history-p28.jpg"])}
{FIG("anne-adams-tufts-pioneer-mothers-1912.jpg")}
{FIG("anne-adams-tufts-portrait-family.jpg")}
{FIG("anne-adams-tufts-tablet-hmdb.jpg")}
<h3>The 1909 tablet (transcription)</h3>
<blockquote>To the Memory of Anne Adams-Tufts / Born 1729 Died 1813 / A heroine of the Revolution who did active patriotic service after the Battle of Bunker Hill. / This was the door-stone of her home which stood about 120 feet south-west of this spot. [The middle digit is worn on the bronze and appears to be 2; some transcriptions read 100.] / This tablet is placed by the Somerville Chapter of the Daughters of the American Revolution which is honored in bearing her name. / 1909</blockquote>
<p class="cite">Transcribed from the photograph by Marc Posner, April 8, 2024, <a href="https://www.hmdb.org/m.asp?m=248718">HMdb.org</a> (original in capitals). Paul Revere Park, Winter Hill, Somerville.</p>
<p class="note">Discrepancy: the HMdb.org page transcribes the tablet as &ldquo;Died 1812&rdquo;; the photograph reads &ldquo;Died 1813&rdquo;. The tablet&rsquo;s 1813 agrees with Wyman and Jones on the year; it does not settle the day (Feb. 7 or Feb. 17).</p>
<h3>The Anne Adams Tufts Chapter, DAR</h3>
<p>More than eighty years after her death, the women of Somerville chose Anne's name for their new chapter of the Daughters of the American Revolution. A Somerville Board of Trade history records its founding:</p>
{Q("ANNE ADAMS TUFTS CHAPTER, D. A. R., was organized March 10, 1897, approved by the national society January 6, 1898, and charter given February 17, 1899. Its philanthropic work is varied.", '<em>Somerville, Mass.: The Beautiful City of Seven Hills, Its History and Opportunities</em> (Somerville Board of Trade), p. 185, <a href="https://ldsgenealogy.com/MA/books/Somerville-Mass-the-beautiful-city-of-seven-hills-its-history-and-opportunities-part-11.htm">transcription</a>')}
<p>The chapter's leadership had family ties to Anne herself. Writing in the Somerville Historical Society's journal, the society noted that Sarah Tufts's descendants included</p>
{Q("Mrs. Heald, the regent of the Anne Adams Tufts chapter of the Daughters of the Revolution", '<em>Historic Leaves</em>, vol. 1 (April 1902&ndash;January 1903), &ldquo;The Tufts Family in Somerville,&rdquo; p. 25, <a href="http://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A2001.05.0309%3Achapter%3D7%3Apage%3D25">Perseus Digital Library</a>')}
<p>In 1909 the chapter set a bronze tablet on the door-stone of her old homestead in Paul Revere Park, Winter Hill. The tablet calls the chapter &ldquo;honored in bearing her name&rdquo;; its full text is transcribed below.</p>
<p>The chapter was still active in the 1920s. In 1928 a member, Helen Tufts Bailie, made public the national society's lists of &ldquo;doubtful speakers,&rdquo; and two other members of the &ldquo;Anne Adams-Tufts Chapter&rdquo; signed the protest with her (<a href="https://www.jta.org/archive/d-a-r-policy-is-assailed-charged-with-espionage-by-protest-committee">Jewish Telegraphic Agency report, 1928</a>; <a href="https://findingaids.smith.edu/repositories/2/resources/468">Helen Tufts Bailie papers, Smith College</a>, which say she joined the chapter in 1915 and was expelled after the protest). Papers about the chapter survive in the <a href="https://archives.newberry.org/repositories/2/resources/1112">Adams Tufts Magoun family papers</a> at the Newberry Library, Chicago.</p>
{UNV("The publication year of the Board of Trade history (internal evidence suggests about 1912). Mrs. Heald's full name and term as regent. The chapter's founders, DAR chapter number, and whether it is active today or has merged or disbanded: no source found yet. Note: Pending further work.")}
{UNV("Anne's death date: Wyman (p. 965) gives Feb. 7, 1813, and Jones (p. 129) gives February 17, 1813. Her father: Jones says &ldquo;Anne Adams of Quincy&rdquo;, and the family history (p. 28) says &ldquo;the daughter of Joseph Adams of Cambridge&rdquo;. Her nursing service is known only from a 1909 newspaper account quoted in a secondary source.")}
</section>
{{DIV}}
<section><h2>The Winter Hill Farm</h2>{TA("Home farm of Peter Tufts of Winter Hill, roused by Paul Revere on April 19, 1775.", JONES+", p. 129")}<p>See <a href="{{P}}places.html#winter-hill">Places: Winter Hill</a>.</p></section>''')

page("generations/revolution.html", "The Revolution 1765–1783 | Tufts Lineage &amp; Legacy", "Generations", "The Revolution", "1765&ndash;1783", f'''
<div class="banner">1776 &ndash; 2026 &middot; The 250th Anniversary of American Independence</div>
<section><h2>The Revolution</h2>
<p>On April 19, 1775, Medford's minute men marched on the alarm. Isaac, John, Daniel, Ebenezer, Jonathan, James, Peter Jr., and several Samuels of the Tufts family served in Capt. Isaac Hall's company (MSS vol. XVI, pp. 132–139). Over the following eight years, men named Tufts from Medford, Woburn, Gloucester, Chelsea, Malden, Cambridge, Brookline, and other towns appear on the rolls.</p>
{Q("The 19th of April, as it chanced, was the silver wedding anniversary of Peter and Anne Tufts, who lived at Winter Hill. Paul Revere's alarm took Peter to the front, his son John, a lad of eighteen, being charged to stay behind and take care of things.", CHASE+", p. 99", ["chase-v3-p99-fullpage.jpg"])}
</section>
{{DIV}}
<section id="profiles"><h2>Revolutionary Profiles</h2>{PROF_LIST}
<p class="note">The Tufts entries in <em>Massachusetts Soldiers and Sailors</em>, vol. XVI, fill pp. 131&ndash;140. Every page is linked here so that men not yet profiled can be read in the original: <a href="{IMG}mss-v16-p131.jpg">131</a> &middot; <a href="{IMG}mss-v16-p132.jpg">132</a> &middot; <a href="{IMG}mss-v16-p133.jpg">133</a> &middot; <a href="{IMG}mss-v16-p134.jpg">134</a> &middot; <a href="{IMG}mss-v16-p135.jpg">135</a> &middot; <a href="{IMG}mss-v16-p136.jpg">136</a> &middot; <a href="{IMG}mss-v16-p137.jpg">137</a> &middot; <a href="{IMG}mss-v16-p138.jpg">138</a> &middot; <a href="{IMG}mss-v16-p139.jpg">139</a> &middot; <a href="{IMG}mss-v16-p140.jpg">140</a>.</p>
</section>
{KIN_HTML}
{{DIV}}
<section id="medford-roster"><h2>The Medford Minute Men Roster</h2>
<blockquote>&ldquo;ROSTER OF THE FIRST COMPANY OF MINUTE MEN WHO ASSEMBLED IN MEDFORD AT THE CALL OF PAUL REVERE AND ENGAGED IN THE BATTLE OF APRIL 19, 1775&rdquo;</blockquote>
<p>The monument, erected by the City of Medford in 1925, lists Tufts Daniel, Tufts Ebenezer, Tufts James Jr., Tufts John Corporal, Tufts Jonathan, Tufts Isaac Sergeant, Tufts Peter Jr., Tufts Samuel, and Tufts Samuel 3d. <a href="{IMG}medford-1925-monument.jpg">View photograph</a></p>
<p>The bronze stands on the lawn of the Medford Public Library at 111 High Street, just west of Hillside Avenue. Below the roster, set apart from the alphabetical list, is one more line: &ldquo;HENRY PUTNAM AGED 62 KILLED IN ACTION.&rdquo; The closing inscription reads: &ldquo;ERECTED BY THE CITY OF MEDFORD ON THE ONE HUNDRED AND FIFTIETH ANNIVERSARY TO COMMEMORATE THEIR VALIANT SERVICE IN THE CAUSE OF LIBERTY.&rdquo; <span class="cite">(<a href="https://www.hmdb.org/m.asp?m=309611">HMDB marker 309611</a>)</span></p>
<p>The Sarah Bradlee Fulton Chapter&rsquo;s history explains that separate line. Putnam, a veteran of Louisburg, was past the age of service but marched anyway:</p>
<blockquote>&ldquo;On account of his age he was exempt, but, as his great-grandson says, &lsquo;he showed his Putnam spunk&rsquo; and went with the rest.&rdquo;</blockquote>
<p class="cite">(<em>Medford in the War of the Revolution</em>, Sarah Bradlee Fulton Chapter, D.A.R., p. 32. <a href="https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A2005.05.0002%3Achapter%3D2%3Asection%3Dc.2.4%3Apage%3D32">Text (Perseus)</a>)</p>
<p>The same page records that &ldquo;Henry Putnam gave his life at Menotomy,&rdquo; and that the company brought home William Polly, eighteen, mortally wounded. Polly is on the roster, but nothing on the bronze marks his death.</p>
</section>
<section id="brooks-meriam"><h2>John Brooks at Meriam&rsquo;s Corner</h2>
<p>Dr. Tufts&rsquo;s former apprentice was not with the Medford company that day. Brooks had set up his practice in Reading and commanded that town&rsquo;s minute men. Pressing ahead of Col. Bridge&rsquo;s regiment, his company reached Meriam&rsquo;s Corner in Concord as the British column fell back from Concord, and Brooks ordered his men to fire. He later served as governor of Massachusetts from 1816 to 1823. <span class="cite">(<a href="https://www.nps.gov/mima/learn/historyculture/governor-john-brooks-at-the-fight-at-meriam-s-corner.htm">Minute Man National Historical Park: Governor John Brooks at the Fight at Meriam&rsquo;s Corner</a>; <a href="https://www.nps.gov/mima/learn/historyculture/meriam-s-corner.htm">Meriam&rsquo;s Corner</a>)</span></p>
<p>See <a href="#brooks-tufts">Dr. Tufts and John Brooks</a>.</p>
</section>
<p>Related: <a href="{{P}}places.html#maps">Maps by Peter Tufts, the surveyor</a> &middot; <a href="{{P}}places.html#winter-hill">Winter Hill</a> &middot; <a href="{{P}}places.html#medford-charlestown">Medford &amp; Charlestown</a></p>''')

page("generations/19th-century.html", "19th Century | Tufts Lineage &amp; Legacy", "Generations", "19th Century", "", f'''
<section id="charles-tufts"><h2>Charles Tufts and Walnut Hill</h2><p>Profile: <a href="{{P}}profiles/charles-tufts-1781.html">Charles Tufts (1781&ndash;1876)</a>, son of <a href="{{P}}profiles/daniel-tufts.html">Daniel Tufts, brick-maker</a>.</p>
{TA("Land owned by Charles Tufts and given by him as the site of Tufts College.", TFH+", pp. 139, 143")}
<p>Charles Tufts of Somerville gave the hilltop land on which Tufts College was built.</p>
{Q("As early as 1841, Charles Tufts conceived the idea that an Universalist College was needed, and that his Walnut Hill was the appropiate site for it. &hellip; when previously asked by a friend what he intended to do with the wind-swept height, Mr. Tufts replied; &ldquo;I will put a light on it&rdquo;, &mdash;a remark which has become one of the traditions of Tufts University. &hellip; A charter for the new College was issued April 15, 1852, and on July 23, 1853 the corner stone for Ballou Hall, the first building, was laid; and in 1854 was opened to students.", TFH+", p. 139", ["tufts-family-history-p139.jpg"])}
{Q("Mr. Charles Tufts, whose name is better known to the people than almost any other, whose generous acts endeared him to many he had benefacted, is no more. &hellip; He believed in doing good to the greatest number, and hence his noble gift to Tufts College, of the beautiful tract of land upon which the buildings are now located.", TFH+", p. 143, quoting the <em>Somerville Journal</em>, December 30, 1876", ["tufts-family-history-p143.jpg"])}
{UNV("Charles Tufts's birth and death dates and his parentage are not quoted here. The obituary says only &ldquo;nearly ninety-six&rdquo;. These need a primary record such as a gravestone, vital record, or probate file.")}
</section>
{{DIV}}
<section id="weymouth"><h2>The Weymouth Line and Tufts Library</h2>
{TA("Home town of Dr. Cotton Tufts and his son Cotton; the Tufts Library was founded by the bequest of Quincy and Susanna Tufts.", TFH+", p. 35; <a href=\"https://www.weymouth.ma.us/DocumentCenter/View/545/Tufts-Smith-Adams-Family-Collection\">Weymouth finding aid</a>")}
{Q("The year 1879 was a memorable one for the town of Weymouth. Early that year, through the generosity of Quincy and his sister Miss Susanna Tufts, they gave to the town, by will, a fund for the establishment of a library for the benefit of its citizens.", TFH+", p. 35", ["tufts-family-history-p35.jpg"])}
<p>See also <a href="{{P}}profiles/cotton-tufts.html">Dr. Cotton Tufts</a>.</p>
</section>
{{DIV}}
<section id="albert-c-tufts"><h2>Albert C. Tufts of Sacramento</h2>
<p><span class="tag">Research in progress</span></p>
<p><strong>Read his story:</strong> <a href="{{P}}stories/albert-c-tufts.html">Albert C. Tufts of Sacramento</a>. Profile: <a href="{{P}}profiles/albert-c-tufts.html">Albert C. Tufts</a>.</p>
<h3>Sacramento city directories (primary)</h3>
<ul>
<li>1869: no entry found.</li>
<li>1870: &ldquo;Tufts A. C., clerk, with Justin Gates &amp; Bro.&rdquo;</li>
<li>1874: &ldquo;Tufts A. C., apothecary, with J. L. Polhemus, res 282 J&rdquo;</li>
<li>1875: &ldquo;Tufts A. C., apothecary, with Justin Gates &amp; Bro.&rdquo;</li>
<li>1879&ndash;80 and 1880&ndash;81: druggist, SE corner of 10th &amp; J (&ldquo;Tufts A C, druggist, se cor 10th&rdquo;)</li>
<li>1884&ndash;85: &ldquo;TUFTS A C, druggist, SE cor J and Tenth, res 1605&rdquo; [H]</li>
<li>1888&ndash;89: &ldquo;Tufts A C, druggist 1000 J&rdquo;</li>
<li>1894: &ldquo;TUFTS ALBERT C, druggist, 1000 J, r 1605 H&rdquo;</li>
<li>1896: &ldquo;TUFTS ALBERT C., Druggist 1000 J. Telephone 379&rdquo;</li>
<li>1897: &ldquo;Tufts Edith Miss, r 1605 H.&rdquo; (Jessie M. also at 1605 H)</li>
<li>1898: &ldquo;Tufts Albert C, r 1104 I&rdquo;; &ldquo;Tufts Edith Miss, r 1104 I&rdquo;</li>
<li>1899: &ldquo;Tufts A C Mrs, r 1104 I&rdquo;; &ldquo;Tufts Jessie Miss, emp State Print[ing Office]&rdquo;. Albert is not listed.</li>
<li>1902: &ldquo;Tufts Edith Miss, teacher Union Prim School, r 817 18th&rdquo;</li>
</ul>
<p class="note">Quoted from the OCR text of each directory. Printed page numbers have not yet been captured.</p>
<h3>Secondary sources (labeled as such)</h3>
<ul>
<li>Marriage to Eva N. Carriger, c. December 1877, per the title of a Newspapers.com clipping citing <em>The Pacific Bee</em>, Sacramento, Dec. 22, 1877, p. 8. The clipping text has not been seen.</li>
<li>Albert, Edith, Mrs. Eva Nelson Tufts, and Jessie May Tufts listed at St. Paul's Episcopal Church (Sacramento Historic Churches Index, 1852&ndash;1910).</li>
<li>Edith Tufts Shaw, b. 7 Oct. 1878, Sacramento (SSA-derived index).</li>
<li>1884&ndash;85 business directory: proprietor of Meadows' Magic Liniment and Tufts' Yerbine Cough Balsam.</li>
<li>Tufts &amp; Spieker, California Trade Mark No. 404, Yerba Santa Cough Balsam, 1877 (collector blog).</li>
</ul>
{UNV("Albert's absence from the 1899 directory suggests, by inference only, that he died about 1898&ndash;99. No death record has been found. Also unverified: his birthplace, death, burial, any link to the Massachusetts Tufts family, Masonic office, and any bottle-collection accession. The trademark's location (10th &amp; K) conflicts with the directories (10th &amp; J).")}
</section>''')

page("generations/modern.html", "Modern | Tufts Lineage &amp; Legacy", "Generations", "Modern", "", f'''
<section id="newsletter-1979" class="soon"><h2>The 1979 Newsletter</h2><p>Note: Pending further work.</p></section>''')

page("people.html", "People | Tufts Lineage &amp; Legacy", "A&ndash;Z Index", "People", "Searchable index of family members", '''
<section>
  <h2>People A&ndash;Z</h2>
  <div class="filters">
    <label>Search <input id="q" type="search" placeholder="Name"></label>
    <label>Era <select id="era"><option value="">All eras</option></select></label>
    <label>Line <select id="line"><option value="">All lines</option></select></label>
  </div>
  <p class="rw-legend" role="note"><strong>Revolutionary War key:</strong>
    <img class="rw-icon" src="{P}assets/icons/musket.svg" width="22" height="10" alt=""> musket &mdash; extensive military service;
    <img class="rw-icon" src="{P}assets/icons/pistol.svg" width="22" height="10" alt=""> pistol &mdash; limited service or support of the war effort (including civil office, financing, supply, or care of the wounded).</p>
  <p class="rw-legend" role="note"><strong>Later wars key:</strong>
    <img class="rw-icon" src="{P}assets/icons/sabre.svg" width="22" height="10" alt=""> sabre &mdash; military service in a war after the Revolution (the War of 1812 or the Civil War); hold the pointer over the icon to see which war.</p>
  <div id="people-list"><p class="note">Loading&hellip;</p></div>
  <p class="note">Where several men shared a name, their records are listed together on one page but kept separate, so different people are never combined.</p>
</section>''')

page("places.html", "Places | Tufts Lineage &amp; Legacy", "Places", "Places", "Where the family lived and worked", f'''
<section id="winter-hill"><h2>Winter Hill</h2>
{TA("Farm and home of Peter Tufts of Winter Hill (1728&ndash;1791) and Anne Adams Tufts, where Paul Revere roused him on April 19, 1775.", JONES+", p. 129")}
{Q("At the outbreak of the Revolution, Peter Tufts lived at the top of Winter Hill in a little old house, which stood until a few years ago. Here he was soundly sleeping when Paul Revere came thundering up to the door, calling on the people to rouse and arm themselves, for the Regulars were coming.", JONES+", p. 129", ["jones-under-colonial-roofs-p129.jpg"])}
{Q("The tablet rests upon the historic door stone of the Anne Adams Tufts homestead and was recently presented to the chapter.", TFH+", p. 28, quoting the <em>Boston Journal</em>, June 22, 1909, on the tablet unveiled in Paul Revere Park, Winter Hill, Somerville", ["tufts-family-history-p28.jpg"])}
{FIG("anne-adams-tufts-marker-hmdb.jpg")}
{FIG("anne-adams-tufts-marker-behind-revere-hmdb.jpg")}
<p>The tablet reads in part: &ldquo;This was the door-stone of her home which stood about 120 feet south-west of this spot. [The middle digit is worn on the bronze and appears to be 2; some transcriptions read 100.]&rdquo; Full transcription on <a href="{{P}}generations/colonial.html#anne-adams">Anne Adams Tufts</a>.</p>
</section>
{{DIV}}
<section id="medford-charlestown"><h2>Medford &amp; Charlestown</h2>
{TA("Residences of Peter Tufts Jr. (1753&ndash;1832) and his cousin Daniel Tufts opposite the Powder House; Peter Jr. had his homestead lot set off to Charlestown in 1811.", WILD+", pp. 50, 52")}
{Q("Lived in house occupied at one time by his cousin Daniel, opposite Powder House; through his influence his homestead lot was set off to Charlestown in 1811.", WILD+", p. 52 (Peter Tufts Jr.)", ["wild-medford-in-revolution-p52.jpg"])}
{Q("lived near Powder House, Somerville; land where his house stood set off from Medford to Charlestown, 1811.", WILD+", p. 50 (Daniel Tufts)", ["wild-medford-in-revolution-p50.jpg"])}
<p>On the Mystic side of Charlestown Neck, <a href="{{P}}profiles/nathan-tufts-1764.html">Nathan Tufts (c. 1764&ndash;1835)</a> built Tufts Mill Pond and operated a tide mill, just below present Sullivan Square. See <a href="{{P}}businesses.html#nathan-tufts-tide-mill">Tide mill of Nathan Tufts</a>.</p>
</section>
{{DIV}}
<section id="later-homes"><h2>Later Homes</h2>
{TA("Each place below is tied to the family member named in the linked section, where its sources are quoted.")}
<ul><li>Weymouth, Mass.: Dr. Cotton Tufts and the Tufts Library (<a href="{{P}}generations/19th-century.html#weymouth">19th Century</a>)</li>
<li>Walnut Hill, Somerville and Medford: Charles Tufts's gift for Tufts College (<a href="{{P}}generations/19th-century.html#charles-tufts">19th Century</a>)</li>
<li>Mystic, Conn.: Caleb Tufts, per Wild p. 50 (<a href="{{P}}profiles/caleb-tufts.html">profile</a>)</li>
<li>Sacramento, Calif.: Albert C. Tufts, druggist (<a href="{{P}}generations/19th-century.html#albert-c-tufts">19th Century</a>)</li></ul>
{UNV("Mystic, Conn. (Caleb Tufts): the residence rests on Wild p. 50 and his Find a Grave memorial only; no land record seen.")}
</section>''')

page("collections.html", "Collections | Tufts Lineage &amp; Legacy", "Collections", "Collections", "Letters, artifacts, and photographs", f'''
<section id="photographs"><h2>Photographs</h2>
<div class="cards"><a class="card" href="{IMG}medford-1925-monument.jpg"><img src="{IMG}medford-1925-monument.jpg" alt="Medford 1925 Minute Men monument" loading="lazy"><h3>Medford Minute Men Monument (1925)</h3><p>Roster of the First Company of Minute Men, April 19, 1775, including nine men named Tufts.</p></a></div>
<p>All page scans: <a href="{{P}}sources.html#scans">Sources: Page Scans</a>.</p>
</section>
{{DIV}}
<section id="artifacts"><h2>Artifacts</h2>
<figure class="hfig hfig-flow"><a href="{{P}}assets/images/historic-deerfield-needlework-tufts.jpg"><img src="{{P}}assets/images/historic-deerfield-needlework-tufts.jpg" alt="Needlework coat of arms: Tufts, ca. 1800, Hartford, Conn., Historic Deerfield accession HD 1998" loading="lazy"></a><figcaption><strong>Needlework coat of arms: Tufts, ca. 1800, Hartford, Conn. Historic Deerfield, accession no. HD 1998.</strong><span class="credit">Image: Historic Deerfield, HD 1998. <a href="https://museums.fivecolleges.edu/collection/search/hd-1998-needlework-coat-of-arms-tufts-ca-1800">Museum record (Five College Museums)</a></span></figcaption></figure>
<p>Historic Deerfield holds a needlework coat of arms of the Tufts (spelled Tuffts) family, made in Hartford, Connecticut, about 1800: polychrome silk embroidery on white satin, accession no. HD 1998. The museum&rsquo;s online page showed no photograph as of November 4, 2026. The piece and its shield are discussed on <a href="{{P}}coat-of-arms.html#deerfield">The Tufts Coat of Arms</a>.</p>
{Q("One heirloom of the family, a tankard (now belonging to the First Congregational Society of Quincy, Mass.), made by John Edwards, was the gift of Elizabeth Quincy to her daughter, Lucy (Quincy) Tufts, who married Dr. Cotton Tufts in 1755.", TFH+", p. 35", ["tufts-family-history-p35.jpg"])}
{UNV("The tankard's present location is reported from 1963. No photograph is held.")}
<h3 id="uriah-tufts-pitcher">The Uriah Tufts Pitcher (1800)</h3>
<figure class="hfig hfig-flow"><a href="{{P}}assets/images/met-pitcher-bassett.jpg"><img src="{{P}}assets/images/met-pitcher-bassett.jpg" alt="Comparable example: American pewter pitcher by Frederick Bassett, New York, late 18th century" loading="lazy"></a><figcaption><strong>Comparable example only, not the Tufts pitcher: pewter pitcher by Frederick Bassett, New York, late 18th century.</strong><span class="credit">Image: The Metropolitan Museum of Art, CC0. <a href="https://commons.wikimedia.org/wiki/File:Pitcher_MET_179397.jpg">Wikimedia Commons</a></span></figcaption></figure>
<p><a href="{{P}}profiles/uriah-tufts-1768.html">Uriah Tufts (1768&ndash;1837)</a>, a Medford-born blacksmith, kept a smithy for many years on Constitution Wharf in Boston. In 1800, the year he was admitted to the Massachusetts Charitable Mechanic Association, he made a pitcher with his own hands. A century later it was still in the family, in the keeping of his granddaughter.</p>
{Q("A pitcher which he wrought in 1800 is owned by his granddaughter. It bears a significant coat-of-arms, and the motto: &ldquo;By hammer and hand, all arts do stand.&rdquo;", "Cutter, <em>Genealogical and Personal Memoirs</em>, vol. II, p. 1199. <a href=\"https://archive.org/details/genealogicalpers02cutt/page/n1014/mode/1up\">Page (Internet Archive)</a>", note='<span class="note">(Scanned text; obvious scanning errors corrected.)</span>')}
<figure class="hfig hfig-flow"><a href="{{P}}assets/images/arms-blacksmiths-company.png"><img src="{{P}}assets/images/arms-blacksmiths-company.png" alt="Arms of the Worshipful Company of Blacksmiths, London, with the motto By hammer and hand all arts do stand" loading="lazy"></a><figcaption><strong>Comparable example only: arms of the Worshipful Company of Blacksmiths, London, which carry the same motto.</strong><span class="credit">Image: MostEpic, Wikimedia Commons, CC BY 4.0. <a href="https://commons.wikimedia.org/wiki/File:Arms_of_the_Worshipful_Company_of_Blacksmiths.svg">Wikimedia Commons</a></span></figcaption></figure>
<p>The motto was the old watchword of the blacksmiths&rsquo; craft and appears on the arms of the Blacksmiths&rsquo; Company of London. Uriah&rsquo;s father was <a href="{{P}}profiles/william-tufts-40-2.html">William Tufts Jr. (1736&ndash;1782)</a> of Medford; his son was <a href="{{P}}profiles/uriah-tufts-1796.html">Uriah Tufts (1796&ndash;1860)</a>, a Boston cabinetmaker; and his grandson was <a href="{{P}}profiles/william-tufts-1820.html">William Tufts (1820&ndash;1893)</a>.</p>
{UNV("No photograph of the Tufts pitcher has been found, and its present owner is unknown. Cutter does not name the granddaughter, say what metal the pitcher is, or describe the coat of arms, so it is not known whether it shows the Blacksmiths&rsquo; Company arms. Both pictures here are comparable examples only.")}
<p class="soon">Family artifacts <span class="tag">Note: Pending further work.</span></p>
</section>
{{DIV}}
<section id="letters" class="soon"><h2>Letters</h2><p>Note: Pending further work.</p></section>''')

page("sources.html", "Sources | Tufts Lineage &amp; Legacy", "Sources", "Sources", "Bibliography, page scans, and research notes", f'''
<section id="bibliography"><h2>Bibliography</h2>
<ul>
<li>{MSS}, pp. 131&ndash;140 (all Tufts entries). <a href="https://archive.org/details/massachusettssol16mass">archive.org</a></li>
<li>{WYMAN}, pp. 964&ndash;965. <a href="https://archive.org/details/genealogiesestat02wyma">archive.org</a></li>
<li>{JONES}, pp. 128&ndash;129. <a href="https://archive.org/details/undercolonialroo00jone">archive.org</a></li>
<li>{WILD}, pp. 50, 52, 53. <a href="https://archive.org/details/medfordinrevolut00wild">archive.org</a></li>
<li>{CHASE}, p. 99. <a href="https://archive.org/details/beginningsofamer03chas">archive.org</a></li>
<li>{TFH}, pp. 28, 35, 37, 139, 143. <a href="https://archive.org/details/tuftsfamilyhisto00tuft_0">archive.org</a></li>
<li>William Richard Cutter, ed., <em>Genealogical and Personal Memoirs Relating to the Families of the State of Massachusetts</em>, 4 vols. (New York: Lewis Historical Publishing Co., 1910): Tufts family, vol. II, pp. 1198&ndash;1200; John Brooks and Dr. Tufts, vol. I, p. 566. <a href="https://archive.org/details/genealogicalpers01cutt">Vol. I</a> &middot; <a href="https://archive.org/details/genealogicalpers02cutt">Vol. II</a> &middot; <a href="https://archive.org/details/genealogicalpers03cutt">Vol. III</a> &middot; <a href="https://archive.org/details/genealogicalpers04cutt">Vol. IV</a> (archive.org)</li>
<li>Sacramento city directories, 1869&ndash;1902 (Albert C. Tufts).</li>
<li>City of Medford, Minute Men monument (1925), photograph.</li>
<li>Herbert Freeman Adams, comp., <em>Tufts Kinsmen</em>, Vol. II (2012; &copy; 2003), pp. 77, 83, 96, 107&ndash;115, 145&ndash;151. Private copy; cited with short quotes only, no scans.</li>
<li>Herbert Freeman Adams, comp., <em>Tufts Kinsmen</em>, Vol. I (2010), pp. 105, 110&ndash;112, 116, 119&ndash;120, 128&ndash;130, 133, 136&ndash;137, 141&ndash;142, 145, 150, 152&ndash;166, 175&ndash;181. The book is not hosted here. Note: Pending further work.</li>
<li>DAR records. <strong>Not seen; missing images.</strong></li>
</ul></section>
{{DIV}}
<section id="scans"><h2>Page Scans</h2><div id="scan-list" class="cards"></div></section>
{{DIV}}
<section id="notes"><h2>Research Notes</h2>
{UNV("Anne Adams Tufts's death date (Feb. 7 or Feb. 17, 1813) and her father (Quincy or Cambridge).")}
<p>Full quote table: <a href="sources/README.md">sources/README.md</a></p>
</section>''')
