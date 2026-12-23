"""Fetch GDELT data for Studies 5 and 6.
Study 5: daily share of global online news coverage mentioning each theory (timelinevol, 2017-01 to 2026-10).
Study 6: fact-check articles (Snopes, PolitiFact, FactCheck.org, AFP Fact Check, Reuters, AP) mentioning each theory.
Fact-checks use timelinevolraw (daily article counts): GDELT's artlist only searches the last 3 months whatever the dates."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gdelt import doc, ROOT

Q = {
 "Moon landing hoax": '"moon landing" (hoax OR faked)', "Flat Earth": '"flat earth"', "Chemtrails": "chemtrails",
 "QAnon": "qanon", "Pizzagate": "pizzagate", "JFK assassination": '"JFK assassination" conspiracy', "9/11 inside job": '"inside job" 9/11',
 "Reptilians": "reptilians", "Paul is dead": '"Paul is dead"', "New World Order": '"new world order"',
 "Great Replacement": '"great replacement"', "Sandy Hook hoax": '"Sandy Hook" hoax', "Dead Internet": '"dead internet"',
 "Birds Aren't Real": '"birds aren\'t real"', "MKUltra": "mkultra", "COINTELPRO": "cointelpro", "Tuskegee study": "tuskegee syphilis",
 "COVID lab leak": '"lab leak"', "Epstein’s death": 'Epstein (suicide OR murdered)', "Havana syndrome": '"havana syndrome"',
 "UFO crash retrieval": "grusch", "Roswell": "roswell", "Vaccines cause autism": 'vaccines autism',
 "Princess Diana": "Diana conspiracy", "Obama birthplace": "birther", "2020 election stolen": '"stolen election"',
 "Springfield pets": 'Springfield (pets OR cats) Haitian', "Area 51": '"Area 51"',
}
FC = "(domain:snopes.com OR domain:politifact.com OR domain:factcheck.org OR domain:factcheck.afp.com OR domain:reuters.com OR domain:apnews.com)"
out = {"queries": Q, "timeline": {}, "factchecks": {}}
for name, q in Q.items():
    d = doc(query=q, mode="timelinevol", startdatetime="20170101000000", enddatetime="20261031000000")
    out["timeline"][name] = {p["date"][:8]: p["value"] for p in d.get("timeline", [{}])[0].get("data", [])}
    a = doc(query=f"{q} {FC}", mode="timelinevolraw", startdatetime="20170101000000", enddatetime="20261031000000")
    out["factchecks"][name] = {p["date"][:8]: p["value"] for p in a.get("timeline", [{}])[0].get("data", []) if p["value"]}
    print(name, len(out["timeline"][name]), "days,", sum(out["factchecks"][name].values()), "fact-check-site articles", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "processed", "news_gdelt.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("done", flush=True)
