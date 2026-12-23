"""Find former titles (since 2015) of added articles whose views start late or look too low, and fetch those titles' monthly views."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ["x", "none"]
from fetch_new_cases import api, get, ROOT
import urllib.parse
T = ["Big Pharma conspiracy theories","Malaysia Airlines Flight 370 disappearance theories","Bilderberg Meeting","1961 Ndola Transair Sweden Douglas DC-6 crash","Polybius (urban legend)","ExxonMobil climate change denial","Opposition to water fluoridation","British Post Office scandal","Guatemala syphilis experiments","Shakil Afridi","Elvis Presley death conspiracy theories","Love jihad conspiracy theory","15-minute city","Climate change denial","High-frequency Active Auroral Research Program","Crypto AG","Satanic panic"]
out = {}
for a in T:
    mv, cont = [], {}
    while True:
        d = api(titles=a, prop="revisions", rvprop="timestamp|comment", rvlimit="max", rvend="2015-07-01T00:00:00Z", **cont)
        for r in d["query"]["pages"][0].get("revisions", []):
            m = re.search(r"moved page \[\[(.+?)\]\] to \[\[(.+?)\]\]", r.get("comment", ""))
            if m: mv.append((r["timestamp"][:10], m.group(1), m.group(2)))
        if "continue" not in d: break
        cont = d["continue"]
    old = {o for _, o, _ in mv if o != a and ":" not in o}
    out[a] = {}
    for o in sorted(old):
        d = get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{urllib.parse.quote(o.replace(' ', '_'), safe='')}/monthly/20150701/20261031")
        out[a][o] = {i["timestamp"][:6]: i["views"] for i in d["items"]} if d else {}
    print(a, mv, {o: sum(v.values()) for o, v in out[a].items()}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "processed", "moves_new3.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("done")
