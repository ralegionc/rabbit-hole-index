"""Study 5: does news coverage lead or follow Wikipedia attention? (daily, 2017-01 to 2026-10)
Study 6: how fast do fact-checks appear after an attention spike, and do spikes with a fast fact-check fade faster?
English Wikipedia daily views = current title (langs_daily.json); news = GDELT share of coverage."""
import json, os, statistics as st
import numpy as np
from scipy.stats import mannwhitneyu
from daily_common import P, ROOT, days, find_spikes, half_life_days, NAME2TITLE, VERDICT

D = json.load(open(P("langs_daily.json"), encoding="utf-8"))
N = json.load(open(P("news_gdelt.json"), encoding="utf-8"))
DAYS = [d for d in days() if d >= "20170101"]
IDX = {d: i for i, d in enumerate(DAYS)}

# ---- Study 5: cross-correlation of day-to-day changes, lags -7..+7 ----
best_lags, rows5, peak_lags = [], [], []
for name, tl in N["timeline"].items():
    t = NAME2TITLE.get(name, name)
    if t not in D or "en" not in D[t] or not tl: continue
    w = np.array([D[t]["en"].get(d, 0) for d in DAYS], float)
    n = np.array([tl.get(d, 0) for d in DAYS], float)
    if (n > 0).sum() < 200: continue
    dw, dn = np.diff(np.log1p(w)), np.diff(np.log1p(n * 1000))
    cc = {}
    for lag in range(-7, 8):  # positive lag = Wikipedia moves AFTER news
        a, b = (dn[:-lag], dw[lag:]) if lag > 0 else (dn[-lag:], dw[:len(dw) + lag]) if lag < 0 else (dn, dw)
        cc[lag] = float(np.corrcoef(a, b)[0, 1])
    bl = max(cc, key=cc.get); best_lags.append(bl)
    rows5.append({"case": name, "best_lag": bl, "r_at_best": round(cc[bl], 3), "r_at_0": round(cc[0], 3)})
    # spike-based: for each Wikipedia spike, day of the news peak within +/-7 days
    for i, j, base in find_spikes(list(w), min_base=200, min_peak=1000):
        if 7 <= j < len(n) - 7 and n[j - 7:j + 8].max() > 0:
            peak_lags.append(int(np.argmax(n[j - 7:j + 8])) - 7)  # negative = news peaked first
res5 = {"n_theories": len(rows5), "best_lag_counts": {str(k): best_lags.count(k) for k in sorted(set(best_lags))},
        "median_best_lag": st.median(best_lags) if best_lags else None,
        "spike_news_peak_offset": {"n": len(peak_lags), "news_first": sum(x < 0 for x in peak_lags),
                                   "same_day": sum(x == 0 for x in peak_lags), "news_after": sum(x > 0 for x in peak_lags),
                                   "median": st.median(peak_lags) if peak_lags else None},
        "theories": rows5}

# ---- Study 6: fact-check timing ----
def study6(key):
    rows6 = []
    for name, arts in N.get(key, {}).items():
        t = NAME2TITLE.get(name, name)
        if t not in D or "en" not in D[t]: continue
        fc = sorted(IDX[d] for d, v in arts.items() if v and d in IDX)
        w = [D[t]["en"].get(d, 0) for d in DAYS]
        for i, j, base in find_spikes(w, min_base=200, min_peak=1000):
            after = [k - i for k in fc if 0 <= k - i <= 30]
            before = [i - k for k in fc if 0 < i - k <= 30]
            rows6.append({"case": name, "verdict": VERDICT.get(name), "spike_start": DAYS[i],
                          "first_factcheck_days": min(after) if after else None, "factcheck_in_prior_30d": bool(before),
                          "half_life_days": half_life_days(w, j, base)})
    with_fc = [r for r in rows6 if r["first_factcheck_days"] is not None]
    fast = [r["half_life_days"] for r in with_fc if r["first_factcheck_days"] <= 3 and r["half_life_days"]]
    none = [r["half_life_days"] for r in rows6 if r["first_factcheck_days"] is None and not r["factcheck_in_prior_30d"] and r["half_life_days"]]
    res = {"n_spikes": len(rows6), "with_factcheck_within_30d": len(with_fc),
           "median_days_to_first_factcheck": st.median([r["first_factcheck_days"] for r in with_fc]) if with_fc else None,
           "within_3_days": sum(r["first_factcheck_days"] <= 3 for r in with_fc),
           "half_life_fast_factcheck": {"n": len(fast), "median": st.median(fast) if fast else None},
           "half_life_no_factcheck": {"n": len(none), "median": st.median(none) if none else None}}
    if len(fast) >= 5 and len(none) >= 5:
        u = mannwhitneyu(fast, none); res["mannwhitney"] = {"U": float(u.statistic), "p": round(float(u.pvalue), 3)}
    res["spikes"] = rows6
    return res
res6 = {"broad_incl_reuters_ap": study6("factchecks"), "strict_factcheck_sites": study6("factchecks_strict")}
json.dump(res5, open(os.path.join(ROOT, "research", "results", "study5.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(res6, open(os.path.join(ROOT, "research", "results", "study6.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("STUDY 5", {k: v for k, v in res5.items() if k != "theories"})
for k, r in res6.items(): print("STUDY 6", k, {x: v for x, v in r.items() if x != "spikes"})
