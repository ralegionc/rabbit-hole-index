"""Study 4: do English attention spikes show up in other languages, and when?
For each English spike from Study 2, check the same article in ar/de/fr/es/ru: is there a month at least 2x
that language's own 12-month median baseline (baseline >= 100 views) at lag 0, 1, 2 or 3 months?
Also: does a spike in the other language appear 1-3 months BEFORE the English one (to check direction)?
Current titles only in other languages; renames there are not tracked (a limit noted in the report)."""
import json, os, statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LM = json.load(open(os.path.join(ROOT, "data", "processed", "langs_monthly.json"), encoding="utf-8"))
S2 = json.load(open(os.path.join(ROOT, "research", "results", "study2.json"), encoding="utf-8"))
cases = {c["name"]: c["title"] for c in json.load(open(os.path.join(ROOT, "data", "processed", "cases_v3.json"), encoding="utf-8"))}
cases.update({"Area 51": "Area 51", "1953 Iran coup": "1953 Iranian coup d'état", "Katyn massacre": "Katyn massacre",
              "Project SHAD": "Project SHAD", "Operation Gladio": "Operation Gladio"})

M = []; y, m = 2015, 7
while (y, m) <= (2026, 10):
    M.append(f"{y}{m:02d}"); m += 1
    if m > 12: m, y = 1, y + 1

def spike_at(series, i):
    if i < 12 or i >= len(series): return None
    base = st.median(series[i - 12:i])
    if base < 100: return None
    return series[i] >= 2 * base

LANGS = ["ar", "de", "fr", "es", "ru"]
tally = {l: {"checked": 0, "lag": {0: 0, 1: 0, 2: 0, 3: 0}, "none": 0, "before": 0} for l in LANGS}
for sp in S2["spikes"]:
    t = cases.get(sp["case"])
    if not t or t not in LM: continue
    i = M.index(sp["month"])
    for l in LANGS:
        if l not in LM[t]: continue
        s = [LM[t][l].get(k, 0) for k in M]
        if spike_at(s, i) is None: continue
        tally[l]["checked"] += 1
        hit = next((lag for lag in range(4) if spike_at(s, i + lag)), None)
        if hit is None: tally[l]["none"] += 1
        else: tally[l]["lag"][hit] += 1
        if hit is None and any(spike_at(s, i - k) for k in (1, 2, 3)): tally[l]["before"] += 1

tot = {"checked": sum(v["checked"] for v in tally.values()), "same_month": sum(v["lag"][0] for v in tally.values()),
       "later_1_3": sum(v["lag"][1] + v["lag"][2] + v["lag"][3] for v in tally.values()),
       "none": sum(v["none"] for v in tally.values()), "only_before": sum(v["before"] for v in tally.values())}
# Chance rate: share of all article-months (any month, same rules) that count as a spike in that language
base = {}
for l in LANGS:
    n = k = 0
    for t in LM:
        if l not in LM[t]: continue
        s = [LM[t][l].get(x, 0) for x in M]
        for i in range(12, len(s)):
            r = spike_at(s, i)
            if r is None: continue
            n += 1; k += r
    base[l] = round(k / n * 100, 1) if n else None
res = {"by_language": tally, "total": tot, "chance_rate_pct_any_month": base}
json.dump(res, open(os.path.join(ROOT, "research", "results", "study4.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
