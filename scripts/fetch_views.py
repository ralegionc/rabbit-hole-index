"""Fetch real English Wikipedia pageviews (agent=user) for conspiracy-theory articles.

Pass 1: one daily request per main article (monthly totals derived from it, plus the peak day).
Pass 2: monthly views for every redirect to each article, added to its monthly totals.
Every response is cached in cache/ so a throttled run can resume without refetching.
"""
import hashlib, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from collections import defaultdict

UA = {"User-Agent": "ConspiracyCuriosity/0.1 (personal research script)"}
START, END = "20150701", "20261031"
GAP = 1.5
ARTICLES = json.load(open("new_titles.json", encoding="utf-8")) if os.path.exists("new_titles.json") else [a["title"] for a in json.load(open("cases.json", encoding="utf-8"))]
os.makedirs("cache", exist_ok=True)
OUT = "views_new2.json" if os.path.exists("new_titles.json") else "views.json"

def get(url):
    path = os.path.join("cache", hashlib.sha1(url.encode()).hexdigest() + ".json")
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    for attempt in range(10):
        time.sleep(GAP)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                d = None
                break
            wait = int(e.headers.get("retry-after") or 30)
            print(f"  {e.code}, waiting {wait}s", flush=True)
            time.sleep(wait + 2)
    else:
        raise RuntimeError(url)
    json.dump(d, open(path, "w", encoding="utf-8"))
    return d

def redirects(title):
    out, cont = [], {}
    while True:
        q = {"action": "query", "titles": title, "prop": "redirects", "rdlimit": "max",
             "rdnamespace": "0", "format": "json", "formatversion": "2", **cont}
        d = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q))
        out += [r["title"] for r in d["query"]["pages"][0].get("redirects", [])]
        if "continue" not in d:
            return out
        cont = d["continue"]

def views(title, gran):
    t = urllib.parse.quote(title.replace(" ", "_"), safe="")
    d = get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/"
            f"all-access/user/{t}/{gran}/{START}/{END}")
    return [(i["timestamp"][:8], i["views"]) for i in d["items"]] if d else []

def main():
    with_redirects = "--redirects" in sys.argv
    result = {}
    for a in ARTICLES:
        daily = views(a, "daily")
        monthly = defaultdict(int)
        for ts, v in daily:
            monthly[ts[:6]] += v
        reds = redirects(a) if with_redirects else []
        for t in reds:
            for ts, v in views(t, "monthly"):
                monthly[ts[:6]] += v
        peak = max(daily, key=lambda x: x[1]) if daily else None
        result[a] = {"redirects": len(reds), "monthly": dict(sorted(monthly.items())),
                     "peak_day": peak, "total": sum(monthly.values())}
        print(f"{a}: {len(reds)} redirects, total {result[a]['total']:,}, peak day {peak}", flush=True)

    json.dump({"source": "Wikimedia pageviews API (English Wikipedia, all platforms, human readers only)",
               "range": [START, END], "fetched": time.strftime("%Y-%m-%d"),
               "with_redirects": with_redirects, "articles": result},
              open(OUT, "w", encoding="utf-8"))
    print("done", flush=True)

if __name__ == "__main__":
    main()