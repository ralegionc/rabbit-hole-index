"""Study 2: how fast does attention fade after a spike?
Spike = a month at least 3x the median of the previous 12 months (baseline >= 1,000/month so article launches
and renames are not counted as spikes; peak >= 5,000 views), the first month of a run.
Half-life = months until excess views (above that baseline) fall below half of the peak excess.
Spikes whose decay runs past the data's end are counted as censored, not dropped silently."""
import json, os, statistics as st
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda f: os.path.join(ROOT, "data", "processed", f)
V = {}
for f in ["views.json", "views_new.json", "views_new2.json"]:
    V.update(json.load(open(P(f), encoding="utf-8"))["articles"])
cases = json.load(open(P("cases_v3.json"), encoding="utf-8"))

def months():
    out, y, m = [], 2015, 7
    while (y, m) <= (2026, 10):
        out.append(f"{y}{m:02d}"); m += 1
        if m > 12: m, y = 1, y + 1
    return out
M = months()

spikes = []
for c in cases:
    s = [V[c["title"]]["monthly"].get(k, 0) for k in M]
    i = 12
    while i < len(s):
        base = st.median(s[i - 12:i])
        if base >= 1000 and s[i] >= 3 * base and s[i] >= 5000:
            j = i  # peak = highest month within the next 2
            for k in range(i, min(i + 3, len(s))):
                if s[k] > s[j]: j = k
            excess = s[j] - base
            h, censored = None, True
            for k in range(j + 1, len(s)):
                if s[k] - base < excess / 2:
                    h, censored = k - j, False; break
            spikes.append({"case": c["name"], "verdict": c.get("study_verdict", c["verdict"]), "month": M[j], "ratio": round(s[j] / base, 1),
                           "half_life": h if h is not None else len(s) - 1 - j, "censored": censored})
            i = j + 6  # don't count the same wave twice
        else:
            i += 1

true_like = [x for x in spikes if x["verdict"] in ("documented", "partly") and not x["censored"]]
false_like = [x for x in spikes if x["verdict"] in ("noevidence", "satire") and not x["censored"]]
unres = [x for x in spikes if x["verdict"] == "unresolved" and not x["censored"]]
hl = lambda xs: [x["half_life"] for x in xs]
res = {
    "n_spikes": len(spikes), "n_censored": sum(x["censored"] for x in spikes),
    "median_half_life_all": st.median(hl([x for x in spikes if not x["censored"]])),
    "share_gone_in_1_month": round(sum(1 for x in spikes if not x["censored"] and x["half_life"] == 1) / sum(1 for x in spikes if not x["censored"]) * 100, 1),
    "groups": {g: {"n": len(xs), "median": st.median(hl(xs)) if xs else None, "mean": round(st.mean(hl(xs)), 2) if xs else None}
               for g, xs in [("true or partly true", true_like), ("no evidence or satire", false_like), ("unresolved", unres)]},
}
u = mannwhitneyu(hl(true_like), hl(false_like), alternative="two-sided")
res["mannwhitney_true_vs_false"] = {"U": float(u.statistic), "p": round(float(u.pvalue), 3)}
res["spikes"] = spikes
os.makedirs(os.path.join(ROOT, "research", "results"), exist_ok=True)
json.dump(res, open(os.path.join(ROOT, "research", "results", "study2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: v for k, v in res.items() if k != "spikes"})
for x in sorted(spikes, key=lambda x: -x["ratio"])[:12]: print(x)
