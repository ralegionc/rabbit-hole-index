"""Average shape of an attention spike: median share of the peak's extra views left on each day after the peak
(English Wikipedia, daily), for true/partly-true cases vs no-evidence cases. Spikes need 30 following days."""
import json, os, statistics as st
from scipy.stats import mannwhitneyu
from daily_common import P, ROOT, CASES, days, find_spikes
D = json.load(open(P("langs_daily.json"), encoding="utf-8")); DAYS = days()
V = {c["title"]: c["verdict"] for c in CASES}
G = {"true": [], "false": [], "all": []}
PER = {"true": {}, "false": {}}
for t, L in D.items():
    if "en" not in L: continue
    s = [L["en"].get(d, 0) for d in DAYS]
    for i, j, base in find_spikes(s):
        if j + 30 >= len(s): continue
        c = [max(0, (s[j + k] - base) / (s[j] - base)) * 100 for k in range(31)]
        G["all"].append(c)
        v = V.get(t)
        if v in ("documented", "partly"): G["true"].append(c); PER["true"].setdefault(t, []).append(c)
        elif v == "noevidence": G["false"].append(c); PER["false"].setdefault(t, []).append(c)
res = {k: {"n": len(v), "median": [round(st.median(x[d] for x in v), 1) for d in range(31)]} for k, v in G.items()}
# Spikes from one article are not independent, so test one value per case (its median across its spikes; min 2 spikes).
res["per_case"] = {}
for d in (1, 2, 7):
    a, b = ([st.median(c[d] for c in x) for x in PER[k].values() if len(x) >= 2] for k in ("true", "false"))
    res["per_case"][f"day{d}"] = {"n_true": len(a), "n_false": len(b), "median_true": round(st.median(a), 1), "median_false": round(st.median(b), 1),
                                 "p": round(float(mannwhitneyu(a, b).pvalue), 4)}
print(res["per_case"])
json.dump(res, open(os.path.join(ROOT, "research", "results", "study2b.json"), "w"), indent=1)
for k, v in res.items():
    if k != "per_case": print(k, v["n"], v["median"][:8], v["median"][14], v["median"][30])
