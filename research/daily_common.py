"""Shared helpers for the daily studies (4b, 5, 6)."""
import datetime as dt, json, os, statistics as st

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda f: os.path.join(ROOT, "data", "processed", f)
CASES = json.load(open(P("cases_v3.json"), encoding="utf-8"))
for c in CASES: c["verdict"] = c.get("study_verdict", c["verdict"])  # studies keep the evidence-based label
NAME2TITLE = {c["name"]: c["title"] for c in CASES}
VERDICT = {c["name"]: c["verdict"] for c in CASES}

def days(a="20150701", b="20261031"):
    d0, d1 = dt.date(int(a[:4]), int(a[4:6]), int(a[6:])), dt.date(int(b[:4]), int(b[4:6]), int(b[6:]))
    return [(d0 + dt.timedelta(n)).strftime("%Y%m%d") for n in range((d1 - d0).days + 1)]

def find_spikes(series, mult=3.0, min_base=300, min_peak=2000, window=28, gap=30):
    """Day i is a spike if views >= mult x median of the previous `window` days. Returns peak indices (one per wave)."""
    out, i = [], window
    while i < len(series):
        base = st.median(series[i - window:i])
        if base >= min_base and series[i] >= mult * base and series[i] >= min_peak:
            j = max(range(i, min(i + 4, len(series))), key=lambda k: series[k])
            out.append((i, j, base)); i = j + gap
        else:
            i += 1
    return out

def half_life_days(series, j, base, cap=120):
    ex = series[j] - base
    for k in range(j + 1, min(len(series), j + cap)):
        if series[k] - base < ex / 2: return k - j
    return None
