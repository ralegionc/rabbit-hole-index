"""Views for the added cases. Mode 'en': daily English views -> monthly totals + busiest day. Mode 'langs': totals in 7 languages.
Resumable: every response is cached. Titles come from data/raw/new_titles.json."""
import json, os, sys, urllib.parse
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_new_cases import get, api, ROOT
S, E = "20150701", "20261031"
T = json.load(open(os.path.join(ROOT, "data", "raw", "new_titles.json"), encoding="utf-8"))
OUT = lambda f: os.path.join(ROOT, "data", "processed", f)
def pv(lang, t, gran):
    d = get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/{urllib.parse.quote(t.replace(' ', '_'), safe='')}/{gran}/{S}/{E}")
    return [(i["timestamp"][:8], i["views"]) for i in d["items"]] if d else []
if sys.argv[1] == "en":
    facts = {}
    for i in range(0, len(T), 20):
        cont = {}
        while True:
            d = api(titles="|".join(T[i:i+20]), redirects=1, prop="extracts", exintro=1, explaintext=1, exlimit=20, **cont)
            for p in d["query"]["pages"]:
                if p.get("missing"): print("MISSING", p["title"], flush=True)
                if p.get("extract"): facts[p["title"]] = p["extract"]
            for r in d["query"].get("redirects", []): print("REDIRECT", r, flush=True)
            if "continue" not in d: break
            cont = d["continue"]
    json.dump(facts, open(os.path.join(ROOT, "data", "raw", "new_intros.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("intros", len(facts), flush=True)
    res = {}
    for t in T:
        daily, m = pv("en", t, "daily"), defaultdict(int)
        for d, v in daily: m[d[:6]] += v
        res[t] = {"redirects": 0, "monthly": dict(sorted(m.items())), "peak_day": max(daily, key=lambda x: x[1]) if daily else None, "total": sum(m.values())}
        print(t, res[t]["total"], daily[0][0] if daily else None, res[t]["peak_day"], flush=True)
    json.dump({"source": "Wikimedia pageviews API (English Wikipedia, all platforms, human readers only)", "range": [S, E], "fetched": "2026-12-23", "articles": res}, open(OUT("views_new3.json"), "w", encoding="utf-8"), ensure_ascii=False)
else:
    LG = ["en", "ar", "ur", "de", "fr", "es", "ru"]; links = {t: {"en": t} for t in T}
    for i in range(0, len(T), 40):
        cont = {}
        while True:
            d = api(titles="|".join(T[i:i+40]), prop="langlinks", lllimit="max", **cont)
            for p in d["query"]["pages"]:
                for l in p.get("langlinks", []):
                    if l["lang"] in LG and p["title"] in links: links[p["title"]][l["lang"]] = l["title"]
            if "continue" not in d: break
            cont = d["continue"]
    res = {}
    for t in T:
        res[t] = {l: {"title": lt, "total": sum(v for _, v in pv(l, lt, "monthly"))} for l, lt in links[t].items()}
        print(t, {k: v["total"] for k, v in res[t].items()}, flush=True)
    json.dump({"articles": res}, open(OUT("langs_new3.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("done", flush=True)
