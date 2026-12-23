"""Study 3b: expanded secrets dataset (24 page cases + extra cases verified against Wikipedia).
Adds a truncation-fair comparison: only secrets that began before 1990, so each had 36+ years to stay hidden."""
import json, os, statistics as st
from scipy.stats import mannwhitneyu, spearmanr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = json.load(open(os.path.join(ROOT, "research", "results", "study3.json"), encoding="utf-8"))["rows"]
extra = json.load(open(os.path.join(ROOT, "research", "secrets_extra_verified.json"), encoding="utf-8"))
rows = [{"name": r["name"], "start": r["start"], "out": r["out"], "via": r["via"], "source": "page"} for r in base]
rows += [{"name": r["name"], "start": r["start"], "out": r["out"], "via": r["via"], "source": "extra", "country": r.get("country")} for r in extra]
for r in rows: r["years"] = r["out"] - r["start"]
yrs = sorted(r["years"] for r in rows)
q = lambda xs, p: sorted(xs)[int(round(p * (len(xs) - 1)))]
leak = [r["years"] for r in rows if r["via"] in ("Leak or whistleblower", "Journalists or researchers")]
inst = [r["years"] for r in rows if r["via"] in ("Investigation", "Declassified", "Admitted")]
old = [r for r in rows if r["start"] < 1990]
share = lambda xs, n: round(sum(x <= n for x in xs) / len(xs) * 100, 1)
oy = [r["years"] for r in old]
u = mannwhitneyu(leak, inst)
res = {"n": len(rows), "n_extra": len(extra), "median": st.median(yrs), "q25": q(yrs, .25), "q75": q(yrs, .75), "max": yrs[-1],
       "leak_or_press": {"n": len(leak), "median": st.median(leak)}, "official_routes": {"n": len(inst), "median": st.median(inst)},
       "mannwhitney_press_vs_official": {"U": float(u.statistic), "p": round(float(u.pvalue), 4)},
       "pre1990": {"n": len(old), "median": st.median(oy), "out_within_5y_pct": share(oy, 5), "within_10y_pct": share(oy, 10),
                   "within_25y_pct": share(oy, 25), "over_40y_pct": round(100 - share(oy, 40), 1)},
       "spearman_start_vs_years_pre1990": {"rho": round(float(spearmanr([r["start"] for r in old], oy).statistic), 2),
                                           "p": round(float(spearmanr([r["start"] for r in old], oy).pvalue), 3)},
       "rows": sorted(rows, key=lambda r: r["years"])}
json.dump(res, open(os.path.join(ROOT, "research", "results", "study3b.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: v for k, v in res.items() if k != "rows"})
