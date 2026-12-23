"""Study 4b: daily timing of cross-language attention. For each English daily spike, find the peak day in each
other language within +/-10 days of the English peak (only if that language also rose >= 2x its own 28-day median).
Reports the lag distribution (positive = other language peaks later)."""
import json, os, statistics as st
from daily_common import P, ROOT, days, find_spikes
from collections import Counter

D = json.load(open(P("langs_daily.json"), encoding="utf-8")); DAYS = days()
LANGS = ["ar", "de", "fr", "es", "ru"]
lags, per = [], {l: [] for l in LANGS}
for t, L in D.items():
    if "en" not in L: continue
    en = [L["en"].get(d, 0) for d in DAYS]
    for i, j, base in find_spikes(en):
        for l in LANGS:
            if l not in L: continue
            s = [L[l].get(d, 0) for d in DAYS]
            if j - 28 < 0 or j + 10 >= len(s): continue
            b = st.median(s[j - 38:j - 10]) if j >= 38 else None
            if not b or b < 20: continue
            win = range(j - 10, j + 11)
            k = max(win, key=lambda x: s[x])
            if s[k] >= 2 * b:
                lags.append(k - j); per[l].append(k - j)
c = Counter(lags)
res = {"n_matched": len(lags), "same_day": c[0], "within_1_day": sum(v for k, v in c.items() if abs(k) <= 1),
       "later_2_10": sum(v for k, v in c.items() if k >= 2), "earlier_2_10": sum(v for k, v in c.items() if k <= -2),
       "median_lag": st.median(lags) if lags else None, "distribution": dict(sorted(c.items())),
       "by_language": {l: {"n": len(v), "median_lag": st.median(v) if v else None, "same_day_pct": round(sum(x == 0 for x in v) / len(v) * 100, 1) if v else None} for l, v in per.items()}}
json.dump(res, open(os.path.join(ROOT, "research", "results", "study4b.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
