"""Check each extra secret: does its Wikipedia article exist, and do both its start and exposure years appear in the text?
Cases that fail are reported, not silently kept."""
import json, os, sys, urllib.parse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "research"))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import hashlib, time, urllib.request
CACHE = os.path.join(ROOT, "data", "raw", "wikimedia_cache")
UA = {"User-Agent": "ConspiracyCuriosity/0.1 (personal research script)"}
def get(url):
    p = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".json")
    if os.path.exists(p): return json.load(open(p, encoding="utf-8"))
    for _ in range(10):
        time.sleep(1.5)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r: d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            time.sleep(int(e.headers.get("retry-after") or 30) + 2)
    else:
        raise RuntimeError(url)
    json.dump(d, open(p, "w", encoding="utf-8")); return d

S = json.load(open(os.path.join(ROOT, "research", "secrets_extra.json"), encoding="utf-8"))
ok, bad = [], []
for s in S:
    q = {"action": "query", "titles": s["title"], "prop": "extracts", "explaintext": "1", "redirects": "1", "format": "json", "formatversion": "2"}
    pg = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q))["query"]["pages"][0]
    text = pg.get("extract", "")
    has = (str(s["start"]) in text, str(s["out"]) in text)
    (ok if not pg.get("missing") and all(has) else bad).append(s)
    print(f"{'OK ' if all(has) else 'BAD'} {s['name']:38} start {s['start']} {has[0]}  out {s['out']} {has[1]}  ({len(text)} chars)")
json.dump(ok, open(os.path.join(ROOT, "research", "secrets_extra_verified.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ok), "verified,", len(bad), "failed")
