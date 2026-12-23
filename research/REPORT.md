# Who believes, who looks, and how secrets come out: six small studies of conspiracy theories

*November and December 2026. All data are real and public. Nothing was imputed or simulated. Every number below can be reproduced with the scripts in `research/`.*

## Summary

| Study | Question | Main finding |
|---|---|---|
| 1 | What predicts generic conspiracy belief? | Vocabulary, education, religion and age each matter when the others are held constant. Personality matters little. All the predictors together explain only 17% of the differences between people. |
| 2 | How fast does attention fade after a spike? | Very fast. In 83% of 108 spikes, the extra attention halved within a month. Attention to true and false theories faded at statistically indistinguishable rates. |
| 2b | Same, but by day, with a replication? | True stories lose readers faster in the first two days. The gap was found in the first 52 cases and repeated in 68 new ones (day one p = 0.04). It disappears when one-day bursts are left out, so it is mostly about how readers arrive. |
| 3 | How long did real secrets stay hidden? | A median of 18.5 years across 24 exposed secrets, ranging from 1 to 58 years. Secrets that started more recently came out faster, but that is partly built into the data. |
| 4 | Do spikes travel between languages? | Mostly at the same time, not in sequence. 67% of English spikes were matched in another language in the same month, against a 5–7% chance rate. Only 4% showed up 1–3 months later. |
| 3b | Does Study 3 hold with 51 secrets? | Median 14 years. Of secrets begun before 1990, 24% came out within 5 years and 20% took over 40. Press and leaks were faster than official routes (7 vs 19.5 years), but not significantly so (p = 0.17). |
| 4b | Same, but by day? | 38% of matched pairs peak on the same day, about eight times chance. There is a small tilt towards other languages following English. |
| 5 | Does news lead Wikipedia? | Neither leads. For 21 of 28 theories, news and Wikipedia correlate most strongly on the same day, and around spikes news is as likely to peak after as before. This points to shared triggering events. |
| 6 | How fast do fact-checks arrive, and do they help? | Only 19% of spikes got a dedicated fact-check within 30 days, after a median of 6 days. Spikes with quick fact-checks did not fade faster. |

---

## Study 1: What predicts belief?

**Data.** Open Source Psychometrics Project, Generic Conspiracist Beliefs Scale (Brotherton, French & Pickering, 2013), online sample from 2016. I dropped people who skipped an item, ticked a made-up vocabulary word as known, or gave an impossible age. Rows missing any predictor were dropped rather than filled in, leaving **n = 1,659**.

**Method.** Ordinary least squares regression with robust (HC3) standard errors.
- **Outcome:** each person's average rating across the 15 statements, from 1 (definitely not true) to 5 (definitely true).
- **Numeric predictors:** standardised, so each estimate is the change in score per one standard deviation.
- **Reference groups:** high school, agnostic, male, voted, native English speaker.

**Results** (estimate, 95% interval):

| Predictor | Effect on belief score |
|---|---|
| Vocabulary (+1 SD) | **−0.22** (−0.27 to −0.17) |
| Age (+1 SD) | **+0.16** (+0.10 to +0.22) |
| Openness (+1 SD) | **+0.11** (+0.06 to +0.16) |
| Agreeableness (+1 SD) | **−0.10** (−0.15 to −0.05) |
| Emotional stability (+1 SD) | **−0.07** (−0.12 to −0.02) |
| Extraversion, conscientiousness | about 0, not significant |
| Graduate degree vs high school | **−0.39** (−0.56 to −0.23) |
| University degree vs high school | **−0.18** (−0.30 to −0.06) |
| Less than high school vs high school | **−0.24** (−0.38 to −0.10) |
| Atheist vs agnostic | **−0.30** (−0.43 to −0.18) |
| Christian vs agnostic | **+0.14** (+0.02 to +0.27) |
| "Other" religion vs agnostic | **+0.55** (+0.40 to +0.71) |
| Muslim vs agnostic (n = 35) | +0.32 (−0.05 to +0.68), uncertain |
| Female vs male | **+0.13** (+0.03 to +0.23) |
| Didn't vote vs voted | **+0.13** (+0.03 to +0.23) |
| Non-native English speaker | −0.07, not significant |

R² = 0.174, so these factors explain about a sixth of the differences between people.

**What it means.**
- **Vocabulary is the strongest numeric predictor, even after controlling for education.** The vocabulary test probably captures something broader than schooling, such as general verbal reasoning or reading habits.
- **Age reverses once other factors are held constant.** In the simple averages on the page, age barely mattered. Here, older people score higher at the same education and vocabulary level.
- **Education isn't a straight line.** The "less than high school" group scores lower than high-school graduates. That group is mostly 13–17-year-olds still at school, so this is likely a life-stage effect rather than a schooling one.
- **Personality effects are real but small,** around a tenth of a point on a five-point scale.

**Limits.** The sample is self-selected and young (median age 23), and the data are cross-sectional, so these are associations, not causes. "Other religion" mixes many different groups.

---

## Study 2: How fast does attention fade?

**Data.** Monthly English Wikipedia page views from July 2015 to October 2026, human readers only, for 52 articles. Views under each article's former titles are included.

**Method.**
- **Spike:** a month with at least 3× the median of the previous 12 months, at least 5,000 views, and a baseline of at least 1,000 views per month. The baseline rule stops article launches and renames counting as spikes.
- **Half-life:** the number of months until views above the baseline fall below half of the peak's excess.
- **Comparison:** true vs false theories, using a Mann–Whitney test.

**Results.**
- **108 spikes found**, one still decaying at the end of the data.
- **Median half-life: 1 month.** In 83% of spikes, the extra attention halved within a single month.

| Group | Spikes | Median | Mean |
|---|---|---|---|
| True or partly true | 47 | 1 month | 3.1 months |
| No evidence or satire | 40 | 1 month | 3.7 months |
| Unresolved | 20 | 1 month | 1.9 months |

The difference between true and false theories was not significant (Mann–Whitney p = 0.30).

**What it means.** Interest in a theory is driven by news, and it fades on the same schedule whether the theory is true or false. Readership tells you what people are curious about this month, not what they believe or what is true. The exceptions are level shifts rather than slow fades. For example, Clinton body count stayed high after a rename in August 2019.

**Limits.** Monthly data can't show decay within a month. The spike threshold is a choice. A sensitivity check with stricter thresholds would make this more robust.

---

## Study 2b: The first days after a peak, with a replication

**Question.** Study 2 used monthly data, which is too coarse to see the first days. Do true and false theories differ there?

**Method.** Daily English views, using the spike rule of Study 4b. For each spike, I measured the share of the peak's extra views still present on each later day. Spikes from one article aren't independent, so the test compares one value per case: its median across at least two spikes. "False" means no evidence or proven fake. I found the pattern by looking at the original 52 cases, then tested it on the 68 cases added in December 2026, which had played no part in finding it.

**Results.** Median share of extra views left:

| Cases | True or partly (n) | False (n) | Day 1 | Day 2 | Day 7 |
|---|---|---|---|---|---|
| Original 52 | 24 | 16 | 39% vs 61%, p < 0.0001 | 15% vs 30%, p = 0.0003 | 6% vs 12%, p = 0.002 |
| 68 new (replication) | 20 | 27 | 27% vs 45%, p = 0.038 | 10% vs 17%, p = 0.031 | 4% vs 6%, p = 0.22 |
| 68 new, without one-day bursts | 19 | 26 | 55% vs 58%, p = 0.47 | 26% vs 29%, p = 0.21 | 10% vs 7%, p = 0.70 |

A one-day burst is a spike with under 25% of its extra views left on day 1.

**What it means.** The difference repeats for the first two days but not at a week. It comes from true stories having more one-day bursts. Those look like a link on a busy site, though this data can't show where readers came from. Once the bursts are removed there is no significant difference, which agrees with Study 2. This is not evidence that people are more attached to false theories.

**Limits.** The replication p-values are modest and not corrected for testing three days. The cases are a hand-picked list, not a random sample. Views under former titles are not included in the daily data for the new cases.

---

## Study 3: How long do secrets stay hidden?

**Data.** The 24 documented or partly true cases on the page, each with a start year and an exposure year verified from sources (listed in `data/processed/cases_v3.json`).

**Results.**
- **Median 18.5 years hidden.** Interquartile range 4–40, minimum 1 (Watergate, Business Plot), maximum 58 (Area 51).
- **Spread:** 7 came out within 5 years, and 10 took more than 30.
- **By how they came out:**

| Exposure route | Cases | Median years hidden |
|---|---|---|
| Leak or whistleblower | 7 | 6 |
| Journalists or researchers | 7 | 7 |
| Investigation | 6 | 24.5 |
| Official admission | 2 | 29.5 |
| Declassification | 2 | 38 |

  The difference between routes is not significant (Kruskal–Wallis p = 0.59), and the groups are small.
- **Recent secrets came out faster** (Spearman ρ = −0.59, p = 0.002).

**What it means, and two biases.**
- **Survivorship.** Only secrets that came out can be in the sample. Any still hidden would make the true durations longer. A proper survival model needs those censored cases, so these figures are lower bounds.
- **Built-in truncation.** A secret that started in 2014 can't have been hidden for 40 years yet. Part of the "recent secrets come out faster" result comes from this, not from anything about the modern world. A fair test would only compare secrets from periods long enough ago that everyone had the same chance to stay hidden.
- **Related work.** Grimes (2016, *PLOS ONE*, "On the Viability of Conspiratorial Beliefs") modelled how quickly large conspiracies should leak, using parameters estimated from real scandals. Our routes data point the same way: secrets that leaked or that journalists dug out surfaced in a median of 6–7 years, while those that waited for official investigations or declassification took decades.

**Next step.** Build a systematic list of 100+ secrets from a defined source, such as every program named in the Church Committee reports or a declassification archive. Record the number of people involved, then fit a survival model.

---

## Study 4: Do spikes travel between languages?

**Data.** Monthly views on Arabic, German, French, Spanish and Russian Wikipedia for the matching articles, found through Wikipedia's interlanguage links. Current titles only.

**Method.** For each English spike from Study 2, check whether the same article in each other language spiked (at least 2× its own 12-month median, baseline at least 100 views per month):
- in the same month
- 1–3 months later
- only before the English spike

For comparison, I calculated how often a random month counts as a spike in each language.

**Results** (263 English spike × language pairs):

| Outcome | Share |
|---|---|
| Same month | 176 (67%) |
| 1–3 months later | 11 (4%) |
| Only before | 8 (3%) |
| No matching spike | 76 (29%) |

Chance rate of a spike in any given month: Arabic 7.3%, French 6.5%, German 5.8%, Spanish 5.2%, Russian 5.2%.

| Language | Pairs checked | Same month |
|---|---|---|
| German | 64 | 75% |
| Russian | 52 | 65% |
| Spanish | 48 | 65% |
| Arabic | 38 | 66% |
| French | 61 | 62% |

**What it means.** When a theory spikes in English, other languages spike in the same month about ten times more often than chance. Very few follow a month or more later. At this resolution, attention looks like a reaction to the same global news at the same time, not ideas spreading from English to other languages.

**Limits.**
- Monthly data can't tell a spread over days or weeks from a simultaneous reaction. Daily data would be the next step.
- Renamed articles in other languages are not tracked.
- A language is not a country.

---

## Study 3b: More secrets, a fairer comparison

**Question.** Study 3 had only 24 secrets. Does its finding hold with more cases, once you allow for recent secrets having had less time to stay hidden?

**Data.** We added 32 candidate secrets from outside the page and checked each start year and exposure year against Wikipedia. Five failed that check and were dropped (CIA black sites, Sverdlovsk anthrax leak, Israel's nuclear weapons, Project Coast, Wells Fargo fake accounts). That leaves 27 new cases and 51 in total. Script: `research/verify_secrets.py`, `research/study3b_secrets.py`.

**Result.**
- Median time hidden: 14 years (middle half 4–35, longest 64: the Guatemala syphilis experiments).
- Exposed by the press or a leak: median 7 years (n = 31).
- Exposed by an official route (investigation, declassification or admission): median 19.5 years (n = 20).
- The difference between press/leak and official routes is not statistically significant (p = 0.17).

The fairer comparison uses only secrets that began before 1990 (n = 41). Every one of them had at least 36 years in which to stay hidden:

| Out within | Share |
|---|---|
| 5 years | 24% |
| 10 years | 37% |
| 25 years | 56% |
| More than 40 years | 20% |

Even among these, older secrets stayed hidden longer (ρ = −0.44, p = 0.004). Part of this may be real: modern leaks, the internet and freedom-of-information laws. Part may be selection: an old secret that came out quickly is less likely to be remembered as a "secret" at all.

**What it means.** Real conspiracies do come out, but not reliably fast. About a quarter surfaced within five years, and one in five took over forty. "It would have leaked by now" is a reasonable argument for a plot involving thousands of people and decades of time. It is not proof for a small or recent one.

**Limits.**
- This is not a random sample of secrets. By definition it only contains secrets that were eventually exposed, so the ones that never came out are missing.
- The start and exposure years depend on judgment, such as when a programme "began" and which event counts as exposure.

---

## Study 4b: Cross-language timing, by day

**Question.** Study 4 found that spikes happen in the same month across languages. With daily data, can we see attention spreading over days?

**Method.** We found each English daily spike: at least 3× the trailing 28-day median. For each other language (Arabic, German, French, Spanish, Russian), we found its peak day within ±10 days of the English peak. A peak counted only if that language was also at least 2× its own baseline. The data are daily views 2015–2026, current article titles only. Script: `research/fetch_lang_daily.py`, `research/study4b_daily_languages.py`.

**Result.** There were 1,282 matched English–other-language pairs, and the median lag was 0 days.

| Timing of the other language's peak | Pairs | Share |
|---|---|---|
| Same day | 485 | 38% |
| Within ±1 day | 647 | 50% |
| 2–10 days later | 393 | 31% |
| 2–10 days earlier | 242 | 19% |

If the peak day were random within the 21-day window, the same day would get about 4.8%. The observed 38% is roughly eight times that. The same-day share is similar for every language: German 41%, Spanish 37%, French 37%, Russian 36%, Arabic 36%.

**What it means.** Most of the time, every language reacts on the same day, which points to a shared trigger such as a news event, a documentary or a death. There is a small tilt towards other languages lagging English (393 later vs 242 earlier). This is consistent with a minority of stories reaching English first and spreading out from there over a few days.

**Limits.**
- Views under former article titles are not added for the daily data.
- Smaller languages have noisier baselines.
- A matched peak shows timing, not causation.

---

## Study 5: Does news lead Wikipedia, or the other way round?

**Question.** When a theory gets attention, does news coverage come first and readers follow? Or do people start looking it up before the press writes about it?

**Data.**
- News: GDELT DOC 2.0 `timelinevol`, the daily share of all monitored online news articles worldwide that match a query for each of 28 theories, 2017-01 to 2026-10.
- Wikipedia: daily English pageviews for the matching articles.
- Script: `research/fetch_news.py`, `research/study5_6_news.py`.

**Method.** We used two approaches.
1. Correlation of day-to-day changes. We took the log-change in news share and in Wikipedia views and correlated them at lags from −7 to +7 days. Then we recorded the lag with the strongest correlation for each theory.
2. Around each Wikipedia spike. For each daily spike in English views, we found which day news coverage peaked within ±7 days.

**Result.**
- In the change correlations, the strongest lag was 0 days for 21 of 28 theories. Three peaked at +1 day (Wikipedia a day after news) and one at −1 day. The remaining three were scattered at 3–7 days. The typical same-day correlation is weak (median r = 0.08), because day-to-day noise is large.
- Around 363 Wikipedia spikes, news peaked first in 143 cases (39%), on the same day in 86 (24%), and after in 134 (37%). The median offset is 0 days. With a 15-day window, chance alone would put about 7% on the same day.

**What it means.** News and Wikipedia attention move together and peak on the same day far more often than chance. Neither one consistently leads. This fits the picture from Study 4b: an event, such as a court case, documentary, death or viral post, drives both at once, rather than journalists creating the interest or following it.

**Limits.**
- GDELT measures mainstream online news, not social media. Reddit, YouTube and TikTok, where many theories actually spread, need paid or authenticated access and are not included.
- Query wording is a judgment call. Some short queries pick up unrelated stories, for example "Roswell" matches local news from two towns called Roswell.
- When the ±7-day window is flat, the argmax picks the earliest day, which slightly inflates "news first".

---

## Study 6: How fast do fact-checks arrive, and do they help?

**Question.** After a theory spikes, how long until fact-checkers publish on it? Do spikes that get a quick fact-check fade faster?

**Data.** GDELT `timelinevolraw`, the daily count of matching articles on fact-checking domains, using two definitions:
- **Strict:** Snopes, PolitiFact, FactCheck.org and AFP Fact Check, which are dedicated fact-check sites.
- **Broad:** the strict sites plus Reuters and AP. Both run fact-check desks, but they also publish ordinary news on the same domains, so this definition over-counts.

GDELT's article-list mode only searches the last three months, whatever dates are requested. So we can count matching articles per day, but we cannot read their titles to confirm that each one is a fact-check.

**Method.** We used the same daily English Wikipedia spikes as Study 5 (371 spikes across 28 theories). For each spike we recorded:
- the days from spike start to the first fact-check-site article, if one appeared within 30 days;
- whether one appeared in the 30 days before the spike, which means the theory was already fact-checked;
- the spike's half-life in days.

We then compared spikes fact-checked within 3 days against spikes with no fact-check before or after. Script: `research/fetch_factchecks_strict.py`, `research/study5_6_news.py`.

**Result.**

| | Strict (fact-check sites) | Broad (+ Reuters, AP) |
|---|---|---|
| Spikes with a fact-check within 30 days | 72 of 371 (19%) | 132 of 371 (36%) |
| Median days to first fact-check | 6 | 4.5 |
| Fact-checked within 3 days | 23 | 60 |
| Half-life, fast fact-check | 2 days (n = 23) | 2 days (n = 59) |
| Half-life, no fact-check | 1 day (n = 283) | 1 day (n = 222) |
| Difference (Mann–Whitney) | p = 0.06 | p = 0.08 |

**What it means.**
- Most attention spikes never get a fact-check at all. When one does arrive, it usually comes about a week after the spike starts, and Study 2 shows that most of the attention has already faded by then.
- Spikes that were fact-checked quickly did not fade faster. If anything they lasted slightly longer, though not significantly.
- The likely reason is selection rather than fact-checks backfiring. Fact-checkers pick the biggest, most newsworthy stories, and those stories hold attention longer anyway.
- This design cannot show whether fact-checks change what people believe. It only shows that they rarely arrive while the attention is still there.

**Limits.**
- Article counts are matched by keyword. An article that only mentions a theory in passing still counts as a "fact-check".
- Several theories have almost no fact-check-site coverage: Birds Aren't Real, UFO crash retrieval, MKUltra, COINTELPRO and Dead Internet. Some of these are true, so there was nothing to debunk.
- GDELT's coverage of individual sites varies over time.
- This is observational data, so quick fact-checks were not randomly assigned.

---

## Data and code

| File | Purpose |
|---|---|
| `research/study1_predictors.py` | Regression (statsmodels) |
| `research/study2_decay.py` | Spike detection and half-life |
| `research/study2b_curve.py`, `research/study2c_replicate.py` | Daily fade curve and its replication on 68 new cases |
| `research/study3_secrets.py` | Secret durations |
| `research/fetch_lang_monthly.py`, `research/study4_languages.py` | Cross-language spread |
| `research/secrets_extra.json`, `research/verify_secrets.py`, `research/study3b_secrets.py` | Expanded secrets dataset |
| `research/fetch_lang_daily.py`, `research/daily_common.py`, `research/study4b_daily_languages.py` | Daily cross-language timing |
| `research/gdelt.py`, `research/fetch_news.py`, `research/fetch_factchecks_strict.py`, `research/study5_6_news.py` | News and fact-check timing |
| `research/results/*.json` | All outputs |

Sources: Wikimedia REST pageviews API; GDELT DOC 2.0 API; Open Source Psychometrics Project GCBS data; case evidence as cited in `data/processed/cases_v3.json`, `scripts/added_true.py` and `scripts/added_other.py`.
