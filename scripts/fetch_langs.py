"""Readership of each case in other Wikipedia languages (current titles only, human readers, same date range).

Uses the English article's interlanguage links to find the matching article in each language.
English is fetched the same way (current title only) so every language is measured alike.
"""
import json, sys, time, urllib.parse
sys.path.insert(0, ".")
from fetch_views import get, START, END

LANGS = ["en", "ar", "ur", "de", "fr", "es", "ru"]
titles = json.load(open("all_titles.json", encoding="utf-8"))

links = {t: {"en": t} for t in titles}
for i in range(0, len(titles), 40):
    batch = titles[i:i + 40]; cont = {}
    while True:
        q = {"action": "query", "titles": "|".join(batch), "prop": "langlinks", "lllimit": "max",
             "format": "json", "formatversion": "2", **cont}
        d = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q))
        for p in d["query"]["pages"]:
            for ll in p.get("langlinks", []):
                if ll["lang"] in LANGS and p["title"] in links:
                    links[p["title"]][ll["lang"]] = ll["title"]
        if "continue" not in d:
            break
        cont = d["continue"]

out = {}
for t in titles:
    out[t] = {}
    for lang, lt in links[t].items():
        enc = urllib.parse.quote(lt.replace(" ", "_"), safe="")
        d = get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/"
                f"all-access/user/{enc}/monthly/{START}/{END}")
        total = sum(i["views"] for i in d["items"]) if d else 0
        out[t][lang] = {"title": lt, "total": total}
    print(t, {k: v["total"] for k, v in out[t].items()}, flush=True)

json.dump({"langs": LANGS, "range": [START, END], "fetched": time.strftime("%Y-%m-%d"), "articles": out},
          open("langs.json", "w", encoding="utf-8"), ensure_ascii=False)
print("done", flush=True)
