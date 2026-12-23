"""Replication of Study 2b on the 68 cases added later (never used in 2b). Same spike rule, same per-case test.
Daily views come from the response cache written by scripts/fetch_new_views.py.
Two versions: all spikes, and leaving out one-day flashes (day-1 excess under 25% of peak), which look like front-page links."""
import json, os, sys, statistics as st, urllib.parse, hashlib
from scipy.stats import mannwhitneyu
from daily_common import ROOT, P, CASES, days, find_spikes
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import added_true, added_other
DAYS = days(); CACHE = os.path.join(ROOT, "data", "raw", "wikimedia_cache")
def daily_new(t):
    u = f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{urllib.parse.quote(t.replace(' ', '_'), safe='')}/daily/20150701/20261031"
    d = json.load(open(os.path.join(CACHE, hashlib.sha1(u.encode()).hexdigest() + ".json"), encoding="utf-8"))
    m = {i["timestamp"][:8]: i["views"] for i in d["items"]}; return [m.get(x, 0) for x in DAYS]
grp = lambda v: "true" if v in ("documented", "partly") else "false" if v in ("noevidence", "fabricated") else None
new = [(c[0], grp(c[2]), daily_new(c[0])) for c in added_true.CASES + added_other.CASES]
D = json.load(open(P("langs_daily.json"), encoding="utf-8"))
old = [(c["title"], grp(c["verdict"]), [D[c["title"]]["en"].get(x, 0) for x in DAYS]) for c in CASES if "en" in D.get(c["title"], {})]
def run(data, drop):
    per = {"true": [], "false": []}; curves = {"true": [], "false": []}; ns = {"true": 0, "false": 0}
    for t, g, s in data:
        if not g: continue
        cs = [[max(0, (s[j+k] - b) / (s[j] - b)) * 100 for k in range(31)] for i, j, b in find_spikes(s) if j + 30 < len(s)]
        if drop: cs = [c for c in cs if c[1] >= 25]
        curves[g] += cs; ns[g] += len(cs)
        if len(cs) >= 2: per[g].append([st.median(c[d] for c in cs) for d in range(31)])
    out = {"spikes": ns, "cases": {k: len(v) for k, v in per.items()}, "curve": {k: [round(st.median(c[d] for c in v), 1) for d in range(31)] for k, v in curves.items()}}
    for d in (1, 2, 7):
        a, b = [x[d] for x in per["true"]], [x[d] for x in per["false"]]
        out[f"day{d}"] = {"true": round(st.median(a), 1), "false": round(st.median(b), 1), "p": round(float(mannwhitneyu(a, b).pvalue), 4)}
    return out
res = {f"{n}_{'noflash' if dr else 'all'}": run(x, dr) for n, x in (("original52", old), ("new68", new), ("combined120", old + new)) for dr in (0, 1)}
json.dump(res, open(os.path.join(ROOT, "research", "results", "study2c.json"), "w"), indent=1)
for k, v in res.items(): print(k, v["spikes"], v["cases"], v["day1"], v["day2"], v["day7"])
