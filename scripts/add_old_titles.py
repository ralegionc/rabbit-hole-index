"""Add monthly views of each article's former titles (real renames since July 2015, vandalism moves skipped)."""
import json
from fetch_views import views

OLD = {
    "QAnon": ["Qanon"],
    "Pizzagate conspiracy theory": ["Pizzagate (conspiracy theory)", "Draft:Pizzagate (conspiracy theory)", "Draft:Pizzagate"],
    "Reptilian conspiracy theory": ["Reptilian humanoid", "Reptilians"],
    "New World Order conspiracy theory": ["New World Order (conspiracy theory)"],
    "Great Replacement conspiracy theory": ["Great Replacement", "The Great Replacement", "The Great Replacement conspiracy theory"],
    "MKUltra": ["Project MKUltra"],
    "Tuskegee Syphilis Study": ["Tuskegee syphilis experiment", "U.S. Public Health Service Syphilis Study at Tuskegee"],
}
v = json.load(open("views.json", encoding="utf-8"))
for art, olds in OLD.items():
    rec = v["articles"][art]
    before = rec["total"]
    for t in olds:
        for ts, n in views(t, "monthly"):
            rec["monthly"][ts[:6]] = rec["monthly"].get(ts[:6], 0) + n
    rec["monthly"] = dict(sorted(rec["monthly"].items()))
    rec["total"] = sum(rec["monthly"].values())
    rec["old_titles"] = olds
    print(f"{art}: {before:,} -> {rec['total']:,}", flush=True)
v["with_old_titles"] = True
json.dump(v, open("views.json", "w", encoding="utf-8"))
print("done", flush=True)
