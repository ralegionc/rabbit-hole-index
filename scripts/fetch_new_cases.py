"""Resolve candidate Wikipedia titles (following redirects) and save intro text, external links and creation date.
Output: data/raw/new_case_facts.json"""
import json, os, time, urllib.error, urllib.parse, urllib.request, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "data", "raw", "wikimedia_cache")
UA = {"User-Agent": "ConspiracyCuriosity/0.1 (personal research script)"}
def get(url):
    p = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".json")
    if os.path.exists(p): return json.load(open(p, encoding="utf-8"))
    for _ in range(10):
        time.sleep(1.2)
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)); break
        except urllib.error.HTTPError as e:
            if e.code == 404: d = None; break
            time.sleep(int(e.headers.get("retry-after") or 30) + 2)
        except urllib.error.URLError: time.sleep(10)
    else: raise RuntimeError(url)
    json.dump(d, open(p, "w", encoding="utf-8")); return d
api = lambda **q: get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "formatversion": "2", **q}))
if __name__ == "__main__":
    out = {}
    for t in json.load(open(os.path.join(ROOT, "data", "raw", "new_candidates.json"), encoding="utf-8")):
        p = api(titles=t, redirects=1, prop="extracts|revisions", exintro=1, explaintext=1, rvlimit=1, rvdir="newer", rvprop="timestamp")["query"]["pages"][0]
        if p.get("missing"): print("MISSING", t, flush=True); continue
        links = api(titles=p["title"], prop="extlinks", ellimit="max")["query"]["pages"][0].get("extlinks", [])
        out[p["title"]] = {"asked": t, "intro": p.get("extract", ""), "created": p["revisions"][0]["timestamp"][:10], "links": [l.get("url") or l.get("*") for l in links]}
        print("ok", t, "->", p["title"], out[p["title"]]["created"], len(links), flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "raw", "new_case_facts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
