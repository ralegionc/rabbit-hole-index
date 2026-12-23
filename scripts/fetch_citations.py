"""Parse {{cite ...}} templates of the added articles; keep citations on strong primary/news/academic domains."""
import json, os, re, sys
from urllib.parse import urlparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_new_cases import api, ROOT
GOOD = re.compile(r"(\.gov|\.edu|\.mil|\.ac\.uk|gov\.uk|parliament|bbc\.|theguardian|nytimes|washingtonpost|apnews|reuters|npr\.org|pbs\.org|smithsonianmag|britannica|nature\.com|science\.org|nationalgeographic|snopes|politifact|factcheck|un\.org|undocs|nationalarchives|history\.com|ushmm|time\.com|theatlantic|newyorker|scientificamerican|latimes|cnn\.com|dw\.com|thelancet|bmj\.com|plos|nasa|bl\.uk|jstor|theconversation|texastribune|icij|spiegel|aljazeera|dawn\.com|indianexpress|thehindu|skepticalinquirer|csicop|who\.int|cbsnews|ieee|independent\.co|history\.state|insideclimatenews|bellingcat|ft\.com|economist|abc\.net|rnz|nzhistory|postofficehorizon)", re.I)
T = json.load(open(os.path.join(ROOT, "data", "raw", "new_titles.json"), encoding="utf-8")) + ["CIA fake vaccination campaign in Pakistan"]
out = {}
for i in range(0, len(T), 25):
    d = api(titles="|".join(T[i:i+25]), prop="revisions", rvprop="content", rvslots="main")
    for p in d["query"]["pages"]:
        if "revisions" not in p: continue
        w = p["revisions"][0]["slots"]["main"]["content"]; L = []
        for m in re.finditer(r"\{\{\s*[Cc]ite[^{}]*(?:\{\{[^{}]*\}\}[^{}]*)*\}\}", w):
            f = {k.strip().lower(): v.strip() for k, _, v in (x.partition("=") for x in m.group(0).strip("{}").split("|")[1:])}
            u = f.get("url", "")
            if u.startswith("http") and "archive.org" not in u and GOOD.search(urlparse(u).netloc) and f.get("url-status") not in ("dead", "usurped"):
                L.append([re.sub(r"[\[\]']", "", f.get("title", ""))[:95], f.get("date", f.get("year", ""))[-12:], u])
        out[p["title"]] = L
json.dump(out, open(os.path.join(ROOT, "data", "raw", "new_citations.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out))
