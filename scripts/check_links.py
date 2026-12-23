"""Check every source link in the added cases (12 at a time, different sites). Prints problems with page titles."""
import concurrent.futures as cf, re, sys, os, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import added_true, added_other
U = [(c[0], l, u) for c in added_true.CASES + added_other.CASES for l, u in c[12]]
def go(x):
    try:
        r = urllib.request.urlopen(urllib.request.Request(x[2], headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "en"}), timeout=15)
        b = r.read(200000).decode("utf-8", "replace"); m = re.search(r"<title[^>]*>(.*?)</title>", b, re.S | re.I)
        return r.status, r.geturl(), (m.group(1).strip()[:90] if m else "")
    except urllib.error.HTTPError as e: return e.code, "", ""
    except Exception as e: return type(e).__name__, "", ""
with cf.ThreadPoolExecutor(12) as ex:
    for x, (st, g, t) in zip(U, ex.map(go, U)): print(st, "|", x[0][:28], "|", x[1][:45], "|", t.replace("\n", " "), "|", "" if st == 200 else x[2])
