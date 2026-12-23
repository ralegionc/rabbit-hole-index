import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import added_true, added_other, page_extra
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda f: os.path.join(ROOT, "data", "processed", f)
cases = json.load(open(P("cases_v3.json"), encoding="utf-8"))
v1 = json.load(open(P("views.json"), encoding="utf-8"))
v2 = json.load(open(P("views_new.json"), encoding="utf-8"))
v3 = json.load(open(P("views_new2.json"), encoding="utf-8"))
v4 = json.load(open(P("views_new3.json"), encoding="utf-8"))
views = {**v1["articles"], **v2["articles"], **v3["articles"], **v4["articles"]}
# Added cases: views under former titles are added in, as for the original cases
if os.path.exists(P("moves_new3.json")):
    for t, olds in json.load(open(P("moves_new3.json"), encoding="utf-8")).items():
        used = [o for o, m in olds.items() if sum(m.values()) > 0]
        for o in used:
            for k, n in olds[o].items(): views[t]["monthly"][k] = views[t]["monthly"].get(k, 0) + n
        if used: views[t]["old_titles"] = used
        views[t]["total"] = sum(views[t]["monthly"].values())
assert v1["range"] == v2["range"]

VIA = {"MKUltra": "Investigation", "COINTELPRO": "Leak or whistleblower", "Tuskegee Syphilis Study": "Leak or whistleblower",
       "Operation Northwoods": "Declassified", "Gulf of Tonkin incident": "Declassified", "Operation Paperclip": "Journalists or researchers",
       "Roswell incident": "Investigation", "Business Plot": "Leak or whistleblower", "Operation Mockingbird": "Investigation",
       "PRISM": "Leak or whistleblower", "Watergate scandal": "Journalists or researchers", "Iran–Contra affair": "Journalists or researchers",
       "Nayirah testimony": "Journalists or researchers", "Operation Denver": "Admitted", "Operation Sea-Spray": "Journalists or researchers",
       "Volkswagen emissions scandal": "Journalists or researchers", "Operation Snow White": "Investigation",
       "Pentagon Papers": "Leak or whistleblower", "Facebook–Cambridge Analytica data scandal": "Leak or whistleblower",
       "Area 51": "Journalists or researchers", "1953 Iranian coup d'état": "Leak or whistleblower", "Katyn massacre": "Admitted",
       "Project SHAD": "Journalists or researchers", "Operation Gladio": "Investigation"}
for c in cases:
    c["topic"], c["region"] = page_extra.TAGS[c["name"]]
KEYS = ["title", "name", "verdict", "since", "topic", "region", "claim", "origin", "for", "against"]
SPIKES = {
 "British Post Office scandal": ("202401", "ITV’s drama <i>Mr Bates vs The Post Office</i> aired, and the government promised a law to clear the victims."),
 "Theranos": ("202203", "The TV drama <i>The Dropout</i> began, two months after Elizabeth Holmes was convicted of fraud."),
 "Murder of Seth Rich": ("201705", "Fox News ran, then retracted, a story linking him to WikiLeaks."),
 "High-frequency Active Auroral Research Program": ("202302", "Posts falsely blamed HAARP for the earthquakes in Turkey and Syria."),
 "Crypto AG": ("202002", "The Washington Post and ZDF revealed the CIA’s ownership."),
 "Assassination of Olof Palme": ("202111", "Netflix released <i>The Unlikely Murderer</i>, a drama about the case."),
 "Jade Helm 15 conspiracy theories": ("201507", "The exercise began."),
 "Manhattan Project": ("202307", "The film <i>Oppenheimer</i> came out."),
}
for x in added_true.CASES + added_other.CASES:
    c = dict(zip(KEYS, x))
    if x[10]: c["check"] = x[10]
    if x[11]: c["exposed"] = dict(zip(("start", "year", "via", "how"), x[11]))
    c["sources"] = [{"label": l, "url": u} for l, u in x[12]]
    if c["title"] in SPIKES: c["spike"] = {"month": SPIKES[c["title"]][0], "text": SPIKES[c["title"]][1], "url": None}
    cases.append(c)
assert len({c["title"] for c in cases}) == len(cases) == len({c["name"] for c in cases})
for c in cases:
    if "exposed" in c and "via" not in c["exposed"]:
        c["exposed"]["via"] = VIA[c["title"]]
    rec = views[c["title"]]
    assert rec["total"] > 0, c["title"]

g = json.load(open(P("gcbs_results.json"), encoding="utf-8"))
ITEMS = [
 "The government is involved in the murder of innocent citizens and/or well-known public figures, and keeps this a secret",
 "The power held by heads of state is second to that of small unknown groups who really control world politics",
 "Secret organizations communicate with extraterrestrials, but keep this fact from the public",
 "The spread of certain viruses and/or diseases is the result of the deliberate, concealed efforts of some organization",
 "Groups of scientists manipulate, fabricate, or suppress evidence in order to deceive the public",
 "The government permits or perpetrates acts of terrorism on its own soil, disguising its involvement",
 "A small, secret group of people is responsible for making all major world decisions, such as going to war",
 "Evidence of alien contact is being concealed from the public",
 "Technology with mind-control capacities is used on people without their knowledge",
 "New and advanced technology which would harm current industry is being suppressed",
 "The government uses people as patsies to hide its involvement in criminal activity",
 "Certain significant events have been the result of the activity of a small group who secretly manipulate world events",
 "Some UFO sightings and rumors are planned or staged in order to distract the public from real alien contact",
 "Experiments involving new drugs or technologies are routinely carried out on the public without their knowledge or consent",
 "A lot of important information is deliberately concealed from the public out of self-interest"]
for it in g["items"]:
    it["text"] = ITEMS[it["q"] - 1]
g.pop("corr", None)

R = lambda f: json.load(open(os.path.join(ROOT, "research", "results", f + ".json"), encoding="utf-8"))
s2, s3, s4, s5, s6 = R("study2c")["combined120_all"], R("study3b"), R("study4b"), R("study5"), R("study6")["strict_factcheck_sites"]
co = {t["term"]: t["b"] for t in R("study1")["terms"]}
research = {"curve": {k: {"median": v} for k, v in s2["curve"].items()},
            "survival": [x["years"] for x in s3["rows"] if x["start"] < 1990], "lags": s4["distribution"],
            "offset": {k: s5["spike_news_peak_offset"][k] for k in ("n", "news_first", "same_day", "news_after")},
            "fact": {"n": s6["n_spikes"], "d30": s6["with_factcheck_within_30d"], "d3": s6["within_3_days"]},
            "coef": [["Other religion", co["Religion: Other"]], ["Older", co["age"]], ["Christian", co["Religion: Christian"]], ["Larger vocabulary", co["vocab"]], ["Atheist", co["Religion: Atheist"]], ["Graduate degree", co["Education: 4 Graduate"]]]}
titles = {c["title"] for c in cases}
assert all(q["t"] in titles for q in page_extra.GAME) and all(t in titles for f in page_extra.TREE for t in f["n"])
langs = json.load(open(P("langs.json"), encoding="utf-8"))["articles"]
if os.path.exists(P("langs_new3.json")): langs.update(json.load(open(P("langs_new3.json"), encoding="utf-8"))["articles"])
# English totals include former titles (as on each file), so a rename in English doesn't look like low interest
for t in langs:
    if t in views and "en" in langs[t]: langs[t]["en"]["total"] = sum(views[t]["monthly"].values())
data = {"game": page_extra.GAME, "tree": page_extra.TREE, "research": research, "source": v1["source"], "range": v1["range"], "fetched": "November and December 2026",
        "cases": cases, "views": {c["title"]: views[c["title"]] for c in cases}, "gcbs": g,
        "langs": langs}
html = open(os.path.join(ROOT, "site", "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
open(os.path.join(ROOT, "site", "rabbit-hole-index.html"), "w", encoding="utf-8").write(html)
print("built", len(html.encode("utf-8")), "bytes;", len(cases), "cases")
for t, (m, _) in SPIKES.items():
    mo = views[t]["monthly"]; pk = max(mo, key=mo.get)
    if pk != m: print("spike note is not the peak month:", t, m, pk)
