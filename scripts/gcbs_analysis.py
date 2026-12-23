"""Analyze the open GCBS dataset (openpsychometrics.org, 2016 online sample). Real responses only; no imputation."""
import json
import numpy as np, pandas as pd

d = pd.read_csv("gcbs_raw/data/data.csv")
Q = [f"Q{i}" for i in range(1, 16)]
n_raw = len(d)

# Cleaning: drop anyone with a skipped item (0), who claimed to know a fake word, or with an impossible age.
steps = {}
d = d[(d[Q] > 0).all(axis=1)]; steps["skipped a belief item"] = n_raw - len(d); n1 = len(d)
d = d[(d[["VCL6", "VCL9", "VCL12"]] == 0).all(axis=1)]; steps["claimed to know a made-up word"] = n1 - len(d); n2 = len(d)
d = d[(d.age >= 13) & (d.age <= 90)]; steps["impossible age"] = n2 - len(d)
n = len(d)

FACETS = {"Government wrongdoing": [1, 6, 11], "Secret global rulers": [2, 7, 12],
          "Alien cover-up": [3, 8, 13], "Personal health & safety": [4, 9, 14], "Hidden information": [5, 10, 15]}
facet_of = {i: f for f, items in FACETS.items() for i in items}
d["score"] = d[Q].mean(axis=1)
for f, items in FACETS.items():
    d[f] = d[[f"Q{i}" for i in items]].mean(axis=1)

# Item-level: share answering 4 (probably true) or 5 (definitely true)
items = [{"q": i, "facet": facet_of[i], "agree": round(float((d[f"Q{i}"] >= 4).mean() * 100), 1),
          "mean": round(float(d[f"Q{i}"].mean()), 2),
          "dist": [int((d[f"Q{i}"] == k).sum()) for k in range(1, 6)]} for i in range(1, 16)]

# How beliefs go together
corr = d[Q].corr().round(2).values.tolist()
fcorr = d[list(FACETS)].corr().round(2)
eig = np.sort(np.linalg.eigvalsh(d[Q].corr().values))[::-1]
alpha_k = len(Q); iv = d[Q].var(ddof=1).sum(); tv = d[Q].sum(axis=1).var(ddof=1)
alpha = alpha_k / (alpha_k - 1) * (1 - iv / tv)
# Share of people who agree with at least one item, and with a majority
agree_count = (d[Q] >= 4).sum(axis=1)

def group(col, labels, min_n=30):
    out = []
    for code, lab in labels.items():
        s = d.loc[d[col].isin(code if isinstance(code, tuple) else (code,)), "score"]
        if len(s) >= min_n:
            out.append({"label": lab, "n": int(len(s)), "mean": round(float(s.mean()), 2),
                        "ci": round(float(1.96 * s.std(ddof=1) / np.sqrt(len(s))), 2)})
    return out

d["age_band"] = pd.cut(d.age, [12, 17, 24, 34, 49, 90], labels=["13–17", "18–24", "25–34", "35–49", "50+"])
age = [{"label": str(b), "n": int(len(s)), "mean": round(float(s.mean()), 2),
        "ci": round(float(1.96 * s.std(ddof=1) / np.sqrt(len(s))), 2)}
       for b, s in d.groupby("age_band", observed=True)["score"]]

groups = {
    "Education": group("education", {1: "Less than high school", 2: "High school", 3: "University degree", 4: "Graduate degree"}),
    "Age": age,
    "Gender": group("gender", {1: "Male", 2: "Female", 3: "Other"}),
    "Religion": group("religion", {1: "Agnostic", 2: "Atheist", (4, 5, 6, 7): "Christian", 10: "Muslim", 12: "Other religion"}),
    "Voted in past year": group("voted", {1: "Yes", 2: "No"}),
}

# Big Five from TIPI (reverse-keyed items: 6,2,8,10,4 -> 8 - x)
r = lambda c: 8 - d[c]
big5 = {"Extraversion": (d.TIPI1 + r("TIPI6")) / 2, "Agreeableness": (d.TIPI7 + r("TIPI2")) / 2,
        "Conscientiousness": (d.TIPI3 + r("TIPI8")) / 2, "Emotional stability": (d.TIPI9 + r("TIPI4")) / 2,
        "Openness": (d.TIPI5 + r("TIPI10")) / 2}
valid_tipi = (d[[f"TIPI{i}" for i in range(1, 11)]] > 0).all(axis=1)
real_words = [f"VCL{i}" for i in [1, 2, 3, 4, 5, 7, 8, 10, 11, 13, 14, 15, 16]]
d["vocab"] = d[real_words].sum(axis=1)
traits = []
for k, v in big5.items():
    rr = np.corrcoef(v[valid_tipi], d.loc[valid_tipi, "score"])[0, 1]
    traits.append({"trait": k, "r": round(float(rr), 2), "n": int(valid_tipi.sum())})
traits.append({"trait": "Vocabulary (words known, of 13)", "r": round(float(np.corrcoef(d.vocab, d.score)[0, 1]), 2), "n": n})

out = {
    "source": "Open Source Psychometrics Project, GCBS online sample (2016)",
    "n_raw": n_raw, "n": n, "dropped": steps,
    "median_age": float(d.age.median()),
    "mean_score": round(float(d.score.mean()), 2),
    "alpha": round(float(alpha), 2),
    "first_factor_share": round(float(eig[0] / eig.sum() * 100), 1),
    "eigen": [round(float(e), 2) for e in eig[:5]],
    "pct_agree_any": round(float((agree_count >= 1).mean() * 100), 1),
    "pct_agree_majority": round(float((agree_count >= 8).mean() * 100), 1),
    "pct_agree_none": round(float((agree_count == 0).mean() * 100), 1),
    "agree_count_hist": [int((agree_count == k).sum()) for k in range(16)],
    "items": items, "corr": corr,
    "facets": list(FACETS), "facet_corr": fcorr.values.tolist(),
    "facet_means": {f: round(float(d[f].mean()), 2) for f in FACETS},
    "groups": groups, "traits": traits,
}
json.dump(out, open("gcbs_results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in out.items() if k not in ("corr", "items")}, ensure_ascii=False, indent=1))
for it in items: print(it["q"], it["facet"], it["agree"], it["mean"])
lo = min((corr[i][j], i + 1, j + 1) for i in range(15) for j in range(i + 1, 15))
hi = max((corr[i][j], i + 1, j + 1) for i in range(15) for j in range(i + 1, 15))
print("lowest pair", lo, "highest pair", hi)
