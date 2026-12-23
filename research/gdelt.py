"""Tiny GDELT DOC 2.0 client: one request every 6+ seconds (their stated limit is 1 per 5 s), cached, with backoff."""
import hashlib, json, os, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "data", "raw", "gdelt_cache"); os.makedirs(CACHE, exist_ok=True)
UA = {"User-Agent": "ConspiracyCuriosity/0.1 (personal research script)"}
_last = [0.0]

def doc(**params):
    url = "https://api.gdeltproject.org/api/v2/doc/doc?" + urllib.parse.urlencode({"format": "json", **params})
    path = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".json")
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    for attempt in range(12):
        wait = 12 - (time.time() - _last[0])
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                body = r.read().decode("utf-8", "replace")
            d = json.loads(body) if body.strip().startswith("{") else {"_raw": body[:300]}
            json.dump(d, open(path, "w", encoding="utf-8")); return d
        except urllib.error.HTTPError as e:
            time.sleep(min(300, 60 * (attempt + 1)))
        except (urllib.error.URLError, TimeoutError):
            time.sleep(15)
    raise RuntimeError(url)

if __name__ == "__main__":
    d = doc(query="chemtrails", mode="timelinevol", startdatetime="20170101000000", enddatetime="20261031000000")
    t = d.get("timeline", [{}])[0].get("data", [])
    print(len(t), t[:2], t[-2:] if t else d)
