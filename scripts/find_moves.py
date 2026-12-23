"""List every page move (rename) since July 2015 for each article, from its revision comments."""
import json, re, urllib.parse
from fetch_views import get, ARTICLES
import sys
OUTM = "moves_new2.json"

moves = {}
for a in ARTICLES:
    q = {"action": "query", "titles": a, "prop": "revisions", "rvprop": "timestamp|comment",
         "rvlimit": "max", "rvend": "2015-07-01T00:00:00Z", "format": "json", "formatversion": "2"}
    found, cont = [], {}
    while True:
        d = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({**q, **cont}))
        for r in d["query"]["pages"][0].get("revisions", []):
            m = re.search(r"moved page \[\[(.+?)\]\] to \[\[(.+?)\]\]", r.get("comment", ""))
            if m:
                found.append((r["timestamp"][:10], m.group(1), m.group(2)))
        if "continue" not in d:
            break
        cont = d["continue"]
    moves[a] = found
    print(a, found, flush=True)
json.dump(moves, open(OUTM, "w", encoding="utf-8"), indent=1)
