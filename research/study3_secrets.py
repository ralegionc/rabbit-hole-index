"""Study 3: how long did real secrets stay hidden, and what exposed them?
Uses the 24 documented / partly-true cases with exposure dates. Descriptive only: with no
still-hidden cases in the sample, a proper survival model can't be fitted (see report)."""
import json, os, statistics as st
from scipy.stats import spearmanr, kruskal

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cases = json.load(open(os.path.join(ROOT, "data", "processed", "cases_v3.json"), encoding="utf-8"))
VIA = {"MKUltra": "Investigation", "COINTELPRO": "Leak or whistleblower", "Tuskegee Syphilis Study": "Leak or whistleblower",
       "Operation Northwoods": "Declassified", "Gulf of Tonkin incident": "Declassified", "Operation Paperclip": "Journalists or researchers",
       "Roswell incident": "Investigation", "Business Plot": "Leak or whistleblower", "Operation Mockingbird": "Investigation",
       "PRISM": "Leak or whistleblower", "Watergate scandal": "Journalists or researchers", "Iran–Contra affair": "Journalists or researchers",
       "Nayirah testimony": "Journalists or researchers", "Operation Denver": "Admitted", "Operation Sea-Spray": "Investigation",
       "Volkswagen emissions scandal": "Journalists or researchers", "Operation Snow White": "Investigation",
       "Pentagon Papers": "Leak or whistleblower", "Facebook–Cambridge Analytica data scandal": "Leak or whistleblower",
       "Area 51": "Journalists or researchers", "1953 Iranian coup d'état": "Leak or whistleblower", "Katyn massacre": "Admitted",
       "Project SHAD": "Journalists or researchers", "Operation Gladio": "Investigation"}
rows = [{"name": c["name"], "start": c["exposed"]["start"], "out": c["exposed"]["year"],
         "years": c["exposed"]["year"] - c["exposed"]["start"], "via": VIA[c["title"]], "verdict": c["verdict"]}
        for c in cases if c.get("exposed")]
yrs = sorted(r["years"] for r in rows)
q = lambda p: yrs[int(round(p * (len(yrs) - 1)))]
groups = {}
for r in rows: groups.setdefault(r["via"], []).append(r["years"])
rho = spearmanr([r["start"] for r in rows], [r["years"] for r in rows])
kw = kruskal(*[v for v in groups.values() if len(v) >= 2])
res = {"n": len(rows), "median": st.median(yrs), "q25": q(.25), "q75": q(.75), "min": yrs[0], "max": yrs[-1],
       "within_5": sum(y <= 5 for y in yrs), "over_30": sum(y > 30 for y in yrs),
       "by_route": {k: {"n": len(v), "median": st.median(v)} for k, v in sorted(groups.items(), key=lambda kv: st.median(kv[1]))},
       "kruskal_routes": {"H": round(float(kw.statistic), 2), "p": round(float(kw.pvalue), 3)},
       "spearman_start_vs_years": {"rho": round(float(rho.statistic), 2), "p": round(float(rho.pvalue), 3)},
       "rows": sorted(rows, key=lambda r: r["years"])}
json.dump(res, open(os.path.join(ROOT, "research", "results", "study3.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({k: v for k, v in res.items() if k != "rows"})
