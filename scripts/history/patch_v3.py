"""Round 3: corrections, per-case sources, verified spike notes, five long-hidden secrets."""
import json, sys
sys.path.insert(0, ".")

c = json.load(open("cases_v2.json", encoding="utf-8"))
by = {x["title"]: x for x in c}

def sub(title, field, old, new):
    s = by[title][field] if not isinstance(field, tuple) else by[title][field[0]][field[1]]
    assert old in s, (title, old)
    s = s.replace(old, new)
    if isinstance(field, tuple): by[title][field[0]][field[1]] = s
    else: by[title][field] = s

# ---- Corrections ----
sub("MKUltra", "for", "About 20,000 surviving documents, mostly financial records, turned up in 1977 through a records request.",
    "Seven boxes of mostly financial records survived because they were misfiled, and they were found in 1977.")
sub("MKUltra", ("exposed", "how"), "The surviving files were found in 1977 through a Freedom of Information request.",
    "The surviving files turned up in 1977 and were laid out at a Senate hearing that August.")
sub("Pizzagate conspiracy theory", "check", " The man who stormed it with a gun was a believer, and he said afterwards that the intel ‘wasn’t 100 percent’.",
    " The man who stormed it with a gun was a believer, and he found no children and no hidden rooms.")
sub("Sandy Hook Elementary School shooting conspiracy theories", "against", "Alex Jones himself testified in 2022 that the shooting was ‘100% real’.",
    "Alex Jones himself acknowledged in court in 2022 that the shooting was real.")
sub("Moon landing conspiracy theories", "check", "Observatories in several countries still bounce lasers off the reflectors the astronauts left behind.",
    "Observatories in the US and France have bounced lasers off the reflectors the astronauts left behind for decades.")
sub("Springfield pet-eating hoax", "against", "The viral cat-killing video was from Canton, Ohio, and involved a US-born woman. ",
    "A viral photo shared with the claims was taken in Columbus, not Springfield. ")
sub("Operation Sea-Spray", "for", "Eleven patients at a local hospital soon caught a rare infection from one of the bacteria, and one man died. His family’s lawsuit failed.",
    "Eleven patients at a Stanford hospital soon caught a rare infection from the same kind of bacteria, and one man, Edward Nevin, died. A court ruled the link to the test unproven.")
sub("Operation Sea-Spray", "against", "Nothing serious. The Army confirmed the tests in 1977 Senate hearings.",
    "Whether the spraying caused the infections was never proven.")
by["Operation Sea-Spray"]["exposed"] = {"start": 1950, "year": 1977,
    "how": "Confirmed at 1977 Senate hearings, where the Army disclosed 239 open-air germ tests between 1949 and 1969. This is a documented secret spraying program, but it was bacteria from ships, not plane trails."}
sub("Volkswagen emissions scandal", "for", "VW pleaded guilty in the US in 2017. Fines, buybacks and settlements cost it more than $30 billion.",
    "VW pleaded guilty in the US in 2017 and paid $4.3 billion in US criminal and civil penalties. The scandal cost it tens of billions worldwide.")
sub("Operation Snow White", ("exposed", "how"), "Two members were caught using fake IDs in a federal courthouse, which led to FBI raids in 1977.",
    "An FBI investigation led to raids on Scientology offices in Los Angeles and Washington on 8 July 1977.")
sub("Dead Internet theory", "origin", "A 2021 forum post, picked up by <i>The Atlantic</i> that August.", "A 2021 post on a small online forum, which then spread widely.")
sub("Post-election lawsuits related to the 2020 U.S. presidential election", "against",
    "Trump’s own Attorney General, Bill Barr, said there was no fraud on a scale that could change the result.",
    "Trump’s own Attorney General, Bill Barr, told the AP on 1 December 2020 that there was no fraud on a scale that could change the result.")
sub("Post-election lawsuits related to the 2020 U.S. presidential election", "check",
    "found Biden had won by slightly more than the official count.", "found Biden had won Maricopa County by 360 more votes than the official count.")
sub("Facebook–Cambridge Analytica data scandal", ("exposed", "how"),
    "Former employee Christopher Wylie told journalists at <i>The Guardian</i>, <i>The Observer</i> and <i>The New York Times</i> in March 2018.",
    "A former employee, Christopher Wylie, went to journalists, and <i>The Guardian</i>, <i>The Observer</i> and <i>The New York Times</i> published in March 2018.")

# ---- Five long-hidden secrets (survivorship-bias fix) ----
c += [
 {"title":"Area 51","name":"Area 51","verdict":"partly","since":"1955",
  "claim":"The US government hides a secret base in Nevada, and what it tests there includes alien technology.",
  "origin":"The CIA chose the site in 1955 to test the U-2 spy plane. Alien stories took off after Bob Lazar’s 1989 TV interviews.",
  "for":"The base was real and officially unacknowledged for decades. The CIA’s own history says U-2 test flights caused a big rise in UFO reports.",
  "against":"The released history describes spy planes like the U-2, A-12 and F-117. It contains no evidence of alien craft. Most of the page views here are about the base, not the alien theory.",
  "exposed":{"start":1955,"year":2013,"how":"A researcher at the National Security Archive kept filing Freedom of Information requests until the CIA released its U-2 history with Area 51 named, in August 2013."},
  "sources":[{"label":"CBS News, 2013","url":"https://www.cbsnews.com/news/area-51s-existence-acknowledged-by-cia-in-declassified-documents"}]},
 {"title":"1953 Iranian coup d'état","name":"1953 Iran coup","verdict":"documented","since":"1953",
  "claim":"The CIA and British intelligence overthrew Iran’s elected prime minister, Mohammad Mosaddegh.",
  "origin":"Mosaddegh nationalised Iran’s British-run oil industry in 1951. He was overthrown in August 1953.",
  "for":"A leaked internal CIA history described the operation in 2000. The CIA’s own documents, released in 2013, say the coup was carried out under CIA direction.",
  "against":"Nothing serious. Iranian actors also played large parts, and Britain still won’t confirm its own role.",
  "exposed":{"start":1953,"year":2000,"how":"<i>The New York Times</i> published a leaked CIA history in 2000. The CIA’s first formal acknowledgment came with declassified documents in 2013, 60 years later."},
  "sources":[{"label":"National Security Archive","url":"https://nsarchive.gwu.edu/media/documents-detail-dias-role-1953-coup-iran"},{"label":"NPR, 2013","url":"https://www.npr.org/2013/09/01/217976304/declassified-documents-reveal-cia-role-in-1953-iranian-coup"}]},
 {"title":"Katyn massacre","name":"Katyn massacre","verdict":"documented","since":"1940",
  "claim":"The Soviet Union, not Nazi Germany, murdered more than 20,000 Polish officers and prisoners in 1940.",
  "origin":"Germany found mass graves in the Katyn forest in 1943. Moscow blamed the Nazis.",
  "for":"Soviet secret police (NKVD) records showed the killings were ordered and carried out by the USSR.",
  "against":"Nothing serious, though official Russian sources have since tried to revive the old denial.",
  "exposed":{"start":1940,"year":1990,"how":"After nearly 50 years of official denial, the Soviet government admitted responsibility through the TASS news agency on 13 April 1990."},
  "sources":[{"label":"UPI, 1990","url":"https://www.upi.com/Archives/1990/04/13/Soviets-admit-apologize-for-Katyn-massacre/9889639979200/"}]},
 {"title":"Project SHAD","name":"Project SHAD","verdict":"documented","since":"1962",
  "claim":"The US military exposed its own sailors to chemical and biological warfare agents in secret tests.",
  "origin":"Shipboard tests between 1962 and 1973 involved about 5,800 service members, many of whom were never told.",
  "for":"The Pentagon officially admitted in May 2002 that some tests used real agents, including nerve agents.",
  "against":"A later study found no difference in death rates among those exposed. Veterans still dispute other health effects.",
  "exposed":{"start":1962,"year":2002,"how":"Reporters and veterans pressed for years. The Pentagon officially acknowledged the tests in May 2002."},
  "sources":[{"label":"CBS News","url":"https://www.cbsnews.com/news/nerve-gas-used-on-sailors-in-60s-tests"}]},
 {"title":"Operation Gladio","name":"Operation Gladio","verdict":"partly","since":"1956",
  "claim":"NATO countries ran secret armed networks in Western Europe, some linked to terrorism.",
  "origin":"‘Stay-behind’ networks were set up in the Cold War to resist a Soviet invasion. Italy’s was called Gladio.",
  "for":"Italian Prime Minister Giulio Andreotti confirmed Gladio existed in October 1990, and other countries then admitted similar networks. The European Parliament condemned them that November.",
  "against":"The networks were real. Claims that they ran a ‘strategy of tension’ with terror attacks are still disputed and only partly supported by Italian court cases.",
  "exposed":{"start":1956,"year":1990,"how":"An Italian judge investigating a 1972 bombing found documents, and Andreotti disclosed the network to parliament in 1990."},
  "sources":[{"label":"History News Network","url":"https://www.hnn.us/article/12253"}]},
]
by = {x["title"]: x for x in c}

# ---- Sources ----
S = {
 "John F. Kennedy assassination conspiracy theories": [("Politico on the CIA ‘benign cover-up’ (via Fox)", "https://www.foxnews.com/politics/declassified-cia-report-concluded-director-led-cover-up-of-kennedy-assassination-investigation.amp"), ("National Academy of Sciences acoustics report", "https://www.nap.edu/catalog/10264.html")],
 "9/11 conspiracy theories": [("NIST on WTC 7", "https://nist.gov/world-trade-center-investigation/study-faqs/wtc-7-investigation"), ("The 28 pages released", "https://www.cbsnews.com/baltimore/news/secret-chapter-of-911-inquiry-released-after-13-year-wait/"), ("Bin Laden 2004 tape", "https://www.upi.com/Archives/2004/10/29/New-bin-Laden-tape-aired/2711099022400/")],
 "Chemtrail conspiracy theory": [("Carnegie Science survey, 2016", "https://carnegiescience.edu/quantifying-expert-consensus-against-existence-secret-large-scale-atmospheric-spraying-program")],
 "Moon landing conspiracy theories": [("LRO photos of landing sites, 2011", "https://www.sciencedaily.com/releases/2011/09/110906135841.htm"), ("Lunar laser ranging", "https://eos.org/features/seeing-the-light")],
 "QAnon": [("Bellingcat QAnon timeline", "https://bellingcat.com/news/americas/2021/01/29/the-qanon-timeline")],
 "Pizzagate conspiracy theory": [("Gunman sentenced, 2017", "https://wtop.com/dc/2017/06/pizzagate-gunman-edgar-welch-comet-ping-pong-sentenced")],
 "Sandy Hook Elementary School shooting conspiracy theories": [("Al Jazeera, 2022 verdict", "https://www.aljazeera.com/news/2022/10/12/jury-orders-alex-jones-to-pay-families-965m-for-sandy-hook-lies")],
 "Paul is dead": [("Life magazine interview, 1969", "https://www.the-paulmccartney-project.com/interview/the-case-of-the-mising-beatles-paul-is-still-with-us/")],
 "Great Replacement conspiracy theory": [("ADL on the Buffalo manifesto", "https://www.adl.org/resources/blog/buffalo-shooters-manifesto-promotes-great-replacement-theory-antisemitism-and-previous-mass-shooters")],
 "Dead Internet theory": [("Imperva/Thales bot report, 2024", "https://www.thalesgroup.com/en/worldwide/security/press_release/bots-now-make-nearly-half-all-internet-traffic-globally")],
 "Birds Aren't Real": [("CBS 60 Minutes", "https://www.cbsnews.com/amp/news/birds-arent-real-origin-60-minutes-2022-05-01/")],
 "MKUltra": [("1977 Senate hearing record", "https://www.intelligence.senate.gov/sites/default/files/hearings/95mkultra.pdf"), ("Smithsonian", "https://www.smithsonianmag.com/smart-news/what-we-know-about-cias-midcentury-mind-control-project-180962836/")],
 "COINTELPRO": [("The burglary that exposed it", "https://billmoyers.com/story/the-burglary-that-exposed-cointelpro/")],
 "Tuskegee Syphilis Study": [("CDC museum", "https://www.cdc.gov/museum/online/story-of-cdc/tuskegee")],
 "Operation Northwoods": [("Mary Ferrell Foundation", "https://maryferrell.org/pages/Operation_Northwoods.html")],
 "Gulf of Tonkin incident": [("National Security Archive, 2005", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB132/press20051201.htm")],
 "Operation Paperclip": [("Linda Hunt’s reporting", "https://en.wikipedia.org/wiki/Linda_Hunt_(reporter)")],
 "COVID-19 lab leak theory": [("WHO expert group final report (AP)", "https://www.fox5dc.com/news/who-covid-origin-final-report")],
 "Death of Jeffrey Epstein": [("DOJ Inspector General, 2023", "https://oig.justice.gov/sites/default/files/2023-06/6-27-2023_0.pdf"), ("NPR summary", "https://npr.org/2023/06/27/1184380805/jeffrey-epstein-suicide-department")],
 "Martin Luther King Jr. assassination conspiracy theories": [("DOJ investigation, 2000", "https://www.justice.gov/crt/about/crm/mlk/part1.php")],
 "Havana syndrome": [("NIH studies, 2024", "https://irp.nih.gov/news-and-events/in-the-news/irp-studies-find-severe-symptoms-of-havana-syndrome-but-no-evidence-of-mri"), ("Intelligence update, 2025", "https://www.washingtontimes.com/news/2025/jan/10/two-u-intelligence-agencies-alter-views-energy-wea/")],
 "David Grusch UFO whistleblower claims": [("Pentagon UFO office report, 2024", "https://rollcall.com/2024/03/08/no-evidence-of-extraterrestrial-technology-report-finds/")],
 "Roswell incident": [("US Air Force Roswell report", "https://www.af.mil/The-Roswell-Report/")],
 "Business Plot": [("Saturday Evening Post", "https://www.saturdayeveningpost.com/2023/01/considering-history-the-1933-business-plot-to-overthrow-america/")],
 "Operation Mockingbird": [("Carl Bernstein, 1977", "https://ia600409.us.archive.org/23/items/carl-bernstein-cia-and-the-media/Carl%20Bernstein%20CIA%20and%20the%20Media.pdf")],
 "Operation Cyclone": [("FactCheck.org", "https://www.factcheck.org/2013/02/rand-pauls-bin-laden-claim-is-urban-myth/"), ("Peter Bergen", "https://www.peterbergen.com/bin-laden-cia-links-hogwash/")],
 "Vaccines and autism": [("Danish study, 2019", "https://www.healio.com/news/primary-care/20190304/more-evidence-mmr-vaccine-does-not-cause-autism-even-in-atrisk-children"), ("CDC page change, 2025", "https://www.pbs.org/newshour/health/cdc-vaccine-safety-webpage-changed-to-contradict-scientific-conclusion-that-vaccines-dont-cause-autism")],
 "Conspiracy theories about the death of Diana, Princess of Wales": [("NPR on the 2008 inquest", "https://www.npr.org/transcripts/89457912")],
 "Barack Obama citizenship conspiracy theories": [("PolitiFact timeline", "https://www.politifact.com/article/2011/apr/27/obama-birth-certificate-timeline/")],
 "Post-election lawsuits related to the 2020 U.S. presidential election": [("Barr, CBS News", "https://www.cbsnews.com/news/barr-no-election-fraud-evidence-doj"), ("Arizona review, NBC", "https://www.nbcnews.com/politics/politics-news/maricopa-county-draft-cyber-ninjas-election-review-says-biden-won-n1279997")],
 "Springfield pet-eating hoax": [("NBC News", "https://www.nbcnews.com/tech/misinformation/jd-vance-ohio-police-no-reports-haitian-immigrants-harming-pets-rcna170271")],
 "Clinton body count conspiracy theory": [("Starr on Foster, 1997", "https://www.spokesman.com/stories/1997/jul/16/starr-says-foster-death-was-a-suicide/")],
 "PRISM": [("ACLU v. Clapper ruling", "https://www.aclu.org/press-releases/appeals-court-strikes-down-nsa-phone-spying-program-aclu-lawsuit"), ("PolitiFact on Clapper", "https://politifact.com/article/2014/mar/11/james-clappers-testimony-one-year-later/")],
 "Iran–Contra affair": [("Miller Center", "https://millercenter.org/node/43291")],
 "Nayirah testimony": [("Wikipedia overview", "https://en.wikipedia.org/wiki/Nayirah_testimony")],
 "Operation Denver": [("CIA Studies in Intelligence", "https://www.cia.gov/resources/csi/static/1-Operation_INFEKTION_Soviet_Bloc_AIDS_Disinformation_Campaign.pdf")],
 "Operation Sea-Spray": [("Wikipedia overview", "https://en.wikipedia.org/wiki/Operation_Sea-Spray")],
 "Volkswagen emissions scandal": [("VW guilty plea, 2017", "https://www.mprnews.org/story/2017/03/10/volkswagen-pleads-guilty-diesel-emissions-scandal")],
 "Operation Snow White": [("Wikipedia overview", "https://en.wikipedia.org/wiki/Operation_Snow_White")],
 "Pentagon Papers": [("NPR, full release 2011", "https://www.npr.org/2011/06/13/137150344/after-40-years-pentagon-papers-declassified-in-full")],
 "Facebook–Cambridge Analytica data scandal": [("PBS on the FTC fine", "https://pbs.org/newshour/nation/ftc-fines-facebook-5-billion-for-privacy-violations-adds-oversight")],
}
for t, lst in S.items():
    by[t]["sources"] = [{"label": l, "url": u} for l, u in lst]

# ---- Verified spike notes ----
SP = {
 "QAnon": ("202101", "The 6 January Capitol attack, where QAnon followers were among the crowd.", None),
 "Death of Jeffrey Epstein": ("202602", "The Justice Department began releasing about 3 million pages of Epstein files on 5 February 2026.", "https://www.justice.gov/opa/pr/department-justice-publishes-35-million-responsive-pages-compliance-epstein-files"),
 "David Grusch UFO whistleblower claims": ("202307", "Grusch testified to Congress on 26 July 2023.", None),
 "Area 51": ("201907", "A joke Facebook event, ‘Storm Area 51’, went viral.", None),
 "Havana syndrome": ("202108", "A suspected case in Hanoi delayed Vice President Harris’s trip to Vietnam on 24 August.", "https://www.cbsnews.com/news/harris-vietnam-trip-anomalous-health-incident"),
 "Pentagon Papers": ("201801", "Steven Spielberg’s film <i>The Post</i> went into wide release.", None),
 "Pizzagate conspiracy theory": ("202007", "The theory resurfaced on TikTok in June–July 2020, helped by rumours about Justin Bieber.", "https://www.thedailybeast.com/tiktok-teens-are-obsessed-with-pizzagate"),
 "Conspiracy theories about the death of Diana, Princess of Wales": ("202209", "Queen Elizabeth II died on 8 September 2022.", None),
 "Springfield pet-eating hoax": ("202409", "Donald Trump repeated the claim in the 10 September presidential debate.", "https://www.nbcnews.com/tech/misinformation/jd-vance-ohio-police-no-reports-haitian-immigrants-harming-pets-rcna170271"),
 "Great Replacement conspiracy theory": ("202205", "The Buffalo supermarket shooting on 14 May 2022, whose gunman cited the theory.", "https://politifact.com/article/2022/may/16/what-great-replacement-theory-linked-buffalo-shoot/"),
 "Volkswagen emissions scandal": ("201509", "US regulators made the cheating public in September 2015.", None),
 "Operation Cyclone": ("202108", "The Taliban took Kabul in August 2021.", None),
 "Tuskegee Syphilis Study": ("202012", "US COVID-19 vaccinations began, and the study came up in coverage of vaccine distrust.", None),
 "Barack Obama citizenship conspiracy theories": ("201609", "Donald Trump acknowledged on 16 September 2016 that Obama was born in the US.", None),
 "Gulf of Tonkin incident": ("201906", "Tankers were attacked in the Gulf of Oman, and ‘Gulf of Tonkin’ trended as people drew comparisons.", "https://en.wikipedia.org/wiki/June_2019_Gulf_of_Oman_incident"),
 "Moon landing conspiracy theories": ("201907", "The 50th anniversary of Apollo 11.", None),
 "Operation Paperclip": ("202003", "The TV series <i>Hunters</i>, about Nazis hiding in 1970s America, premiered.", None),
 "9/11 conspiracy theories": ("202109", "The 20th anniversary of the attacks.", None),
 "Facebook–Cambridge Analytica data scandal": ("201804", "Mark Zuckerberg testified to Congress.", None),
 "Watergate scandal": ("201705", "President Trump fired FBI Director James Comey, prompting Watergate comparisons.", None),
}
for t, (m, txt, url) in SP.items():
    by[t]["spike"] = {"month": m, "text": txt, "url": url}

json.dump(c, open("cases_v3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(c), "cases;", sum(1 for x in c if x.get("sources")), "with sources;", sum(1 for x in c if x.get("spike")), "with spike notes")
