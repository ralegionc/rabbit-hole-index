"""Monthly views per language (current titles, human readers) for cross-language analysis.
Reuses the langlink titles in data/processed/langs.json. Caches every response."""
import hashlib, json, os, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "data", "raw", "wikimedia_cache")
UA = {"User-Agent": "ConspiracyCuriosity/0.1 (personal research script)"}
START, END = "20150701", "20261031"

def get(url):
    path = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".json")
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    for _ in range(10):
        time.sleep(1.5)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = json.load(r); break
        except urllib.error.HTTPError as e:
            if e.code == 404: d = None; break
            w = int(e.headers.get("retry-after") or 30); print("  wait", w, flush=True); time.sleep(w + 2)
    else:
        raise RuntimeError(url)
    json.dump(d, open(path, "w", encoding="utf-8")); return d

L = json.load(open(os.path.join(ROOT, "data", "processed", "langs.json"), encoding="utf-8"))["articles"]
out = {}
for t, langs in L.items():
    out[t] = {}
    for lang, info in langs.items():
        enc = urllib.parse.quote(info["title"].replace(" ", "_"), safe="")
        d = get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/{enc}/monthly/{START}/{END}")
        out[t][lang] = {i["timestamp"][:6]: i["views"] for i in d["items"]} if d else {}
    print(t[:40], flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "processed", "langs_monthly.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("done", flush=True)
