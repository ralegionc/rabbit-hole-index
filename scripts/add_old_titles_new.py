"""For the second batch: fetch the 2020 election lawsuits article, then add former-title views (real renames only)."""
import json, sys, urllib.parse
sys.path.insert(0, ".")
from fetch_views import views, get
from collections import defaultdict

v = json.load(open("views_new.json", encoding="utf-8"))
v["articles"].pop("Election denial movement in the United States", None)

ELECTION = "Post-election lawsuits related to the 2020 U.S. presidential election"
daily = views(ELECTION, "daily")
m = defaultdict(int)
for ts, n in daily: m[ts[:6]] += n
v["articles"][ELECTION] = {"redirects": 0, "monthly": dict(sorted(m.items())),
                          "peak_day": max(daily, key=lambda x: x[1]), "total": sum(m.values())}
q = {"action": "query", "titles": ELECTION, "prop": "revisions", "rvprop": "timestamp|comment",
     "rvlimit": "max", "format": "json", "formatversion": "2"}
d = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q))
print("election moves:", [r["comment"] for r in d["query"]["pages"][0].get("revisions", []) if "moved page" in r.get("comment", "")])

OLD = {
    "COVID-19 lab leak theory": ["COVID-19 lab leak hypothesis"],
    "Death of Jeffrey Epstein": ["Death of Jeffery Epstein", "Jeffery Epstein death"],
    "Havana syndrome": ["Embassy attack accusations in Cuba", "Health-related incidents at the United States Embassy in Havana",
                        "Reported sonic attack on the United States Embassy in Havana",
                        "Suspected sonic attack on the United States Embassy in Havana", "Suspected Cuban sonic attack", "Cuba sonic attack"],
    "David Grusch UFO whistleblower claims": ["David Grusch UFO claims and whistleblower complaints", "David Grusch UAP disclosure",
                                              "David Grusch UAP Disclosure", "2023 UFO claims by David Grusch"],
    "Roswell incident": ["Roswell UFO incident"],
    "Conspiracy theories about the death of Diana, Princess of Wales": [
        "Death of Diana, Princess of Wales, conspiracy theories", "Conspiracy theories surrounding the death of Diana, Princess of Wales",
        "Death of Diana, Princess of Wales conspiracy theories"],
    "Phantom time conspiracy theory": ["Phantom time hypothesis"],
    "Clinton body count conspiracy theory": ["Clinton Body Count", "Clinton Body Count (Conspiracy Theory)",
                                             "Clinton Body Count Conspiracy Theory", "Clinton Body Count (conspiracy theory)"],
    "Springfield pet-eating hoax": ["Springfield, Ohio, cat-eating hoax", "Springfield, Ohio cat-eating hoax", "Springfield, Ohio, pet-eating hoax"],
    "PRISM": ["PRISM (surveillance program)"],
    "Nayirah testimony": ["Nayirah (testimony)"],
    "Operation Denver": ["Operation INFEKTION", "Operation Infektion"],
    "Volkswagen emissions scandal": ["Volkswagen emissions violations", "Volkswagen emissions testing scandal", "Volkswagen emissions violation",
                                     "Volkswagen common-rail TDI engine emissions scandal",
                                     "Volkswagen common-rail TDI diesel engine emissions scandal",
                                     "Volkswagen common-rail TDI diesel engine emissions controversy"],
    "Facebook–Cambridge Analytica data scandal": ["Facebook and Cambridge Analytica data breach"],
}
for art, olds in OLD.items():
    rec = v["articles"][art]; before = rec["total"]
    for t in olds:
        for ts, n in views(t, "monthly"):
            rec["monthly"][ts[:6]] = rec["monthly"].get(ts[:6], 0) + n
    rec["monthly"] = dict(sorted(rec["monthly"].items())); rec["total"] = sum(rec["monthly"].values()); rec["old_titles"] = olds
    print(f"{art}: {before:,} -> {rec['total']:,}", flush=True)
v["with_old_titles"] = True
json.dump(v, open("views_new.json", "w", encoding="utf-8"))
print(ELECTION, v["articles"][ELECTION]["total"], v["articles"][ELECTION]["peak_day"])
print("done", flush=True)
