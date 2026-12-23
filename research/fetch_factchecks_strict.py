"""Study 6 robustness: daily article counts on dedicated fact-check sites only
(Reuters and AP publish general news too, so the main fetch over-counts 'fact-checks')."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gdelt import doc, ROOT
P = os.path.join(ROOT, "data", "processed", "news_gdelt.json")
N = json.load(open(P, encoding="utf-8"))
FC = "(domain:snopes.com OR domain:politifact.com OR domain:factcheck.org OR domain:factcheck.afp.com)"
N.setdefault("factchecks_strict", {})
for name, q in N["queries"].items():
    a = doc(query=f"{q} {FC}", mode="timelinevolraw", startdatetime="20170101000000", enddatetime="20261031000000")
    N["factchecks_strict"][name] = {p["date"][:8]: p["value"] for p in a.get("timeline", [{}])[0].get("data", []) if p["value"]}
    print(name, sum(N["factchecks_strict"][name].values()), flush=True)
json.dump(N, open(P, "w", encoding="utf-8"), ensure_ascii=False)
print("done", flush=True)
