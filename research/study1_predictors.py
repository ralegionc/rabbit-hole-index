"""Study 1: what predicts generic conspiracy belief? OLS on the GCBS open data, robust (HC3) errors.
Same cleaning as the page: complete items, no fake-word ticks, age 13-90. Real data only; rows with
missing predictors are dropped (listwise), never imputed."""
import json, os
import numpy as np, pandas as pd, statsmodels.formula.api as smf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(ROOT, "data", "raw", "gcbs", "data.csv"))
Q = [f"Q{i}" for i in range(1, 16)]
d = d[(d[Q] > 0).all(axis=1) & (d[["VCL6", "VCL9", "VCL12"]] == 0).all(axis=1) & d.age.between(13, 90)].copy()
d["score"] = d[Q].mean(axis=1)

r = lambda c: 8 - d[c]
tipi_ok = (d[[f"TIPI{i}" for i in range(1, 11)]] > 0).all(axis=1)
d["extraversion"] = (d.TIPI1 + r("TIPI6")) / 2
d["agreeableness"] = (d.TIPI7 + r("TIPI2")) / 2
d["conscientiousness"] = (d.TIPI3 + r("TIPI8")) / 2
d["stability"] = (d.TIPI9 + r("TIPI4")) / 2
d["openness"] = (d.TIPI5 + r("TIPI10")) / 2
d["vocab"] = d[[f"VCL{i}" for i in [1, 2, 3, 4, 5, 7, 8, 10, 11, 13, 14, 15, 16]]].sum(axis=1)

edu = {1: "1 Less than high school", 2: "2 High school", 3: "3 University", 4: "4 Graduate"}
rel = {1: "Agnostic", 2: "Atheist", 4: "Christian", 5: "Christian", 6: "Christian", 7: "Christian", 10: "Muslim", 12: "Other"}
d["education"] = d.education.map(edu)
d["religion"] = d.religion.map(rel)
d["gender"] = d.gender.map({1: "Male", 2: "Female", 3: "Other"})
d["voted"] = d.voted.map({1: "Yes", 2: "No"})
d["english_native"] = d.engnat.map({1: "Yes", 2: "No"})
d = d[tipi_ok].dropna(subset=["education", "religion", "gender", "voted", "english_native"])

num = ["age", "vocab", "extraversion", "agreeableness", "conscientiousness", "stability", "openness"]
z = d.copy()
for c in num:
    z[c] = (d[c] - d[c].mean()) / d[c].std()
f = ("score ~ age + vocab + extraversion + agreeableness + conscientiousness + stability + openness"
     " + C(education, Treatment('2 High school')) + C(religion, Treatment('Agnostic'))"
     " + C(gender, Treatment('Male')) + C(voted, Treatment('Yes')) + C(english_native, Treatment('Yes'))")
m = smf.ols(f, data=z).fit(cov_type="HC3")
print(m.summary().tables[1])
print("n =", int(m.nobs), "R2 =", round(m.rsquared, 3), "adj R2 =", round(m.rsquared_adj, 3))

rows = []
for name, b in m.params.items():
    if name == "Intercept": continue
    lo, hi = m.conf_int().loc[name]
    label = (name.replace("C(education, Treatment('2 High school'))[T.", "Education: ")
                 .replace("C(religion, Treatment('Agnostic'))[T.", "Religion: ")
                 .replace("C(gender, Treatment('Male'))[T.", "Gender: ")
                 .replace("C(voted, Treatment('Yes'))[T.", "Voted: ")
                 .replace("C(english_native, Treatment('Yes'))[T.", "English native: ").rstrip("]"))
    rows.append({"term": label, "b": round(b, 3), "lo": round(lo, 3), "hi": round(hi, 3), "p": float(m.pvalues[name])})
out = {"n": int(m.nobs), "r2": round(m.rsquared, 3), "adj_r2": round(m.rsquared_adj, 3),
       "note": "OLS, HC3 robust SEs. Outcome = mean of 15 GCBS items (1-5). Numeric predictors standardised (per 1 SD). "
               "Reference groups: high school, agnostic, male, voted, native English speaker.",
       "terms": rows}
os.makedirs(os.path.join(ROOT, "research", "results"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "research", "results", "study1.json"), "w"), indent=1)
