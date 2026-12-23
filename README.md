# Rabbit Hole Index

An interactive page covering 120 conspiracy theories, from documented secret programs to claims with no evidence and plots that someone provably invented. For each one it shows:

- what believers point to and what the evidence shows, with sources
- English Wikipedia readership from July 2015 to October 2026, plus six other languages
- real poll numbers, with the pollster and year
- for the true ones, how the secret finally came out

It also has:

- **Real or invented?**, a ten-question guessing game
- a cover-up calculator based on Grimes (2016)
- a timeline, a family tree of related theories, and five tests for judging a claim
- charts from the studies in [`research/REPORT.md`](research/REPORT.md)
- an analysis of a 1,827-person belief survey and a take-the-test quiz

To see it, download the repository and open `site/rabbit-hole-index.html` in a browser.

## Rebuild the page

```
python scripts/build.py
```

This writes `site/rabbit-hole-index.html` from `site/template.html` and the files in `data/processed/`.

## Layout

| Path | What it is |
|---|---|
| `data/processed/cases_v3.json` | Text of the first 52 cases: claims, evidence, sources, polls, spike notes, verdicts |
| `scripts/added_true.py`, `scripts/added_other.py` | Text of the 68 cases added in December 2026 |
| `scripts/page_extra.py` | Game questions, family tree, and topic and place tags for the first 52 cases |
| `data/processed/views*.json` | Monthly Wikipedia page views per case, with former titles added in |
| `data/processed/moves_new3.json` | Monthly views under former titles for the added cases |
| `data/processed/langs*.json` | Total views in en, ar, ur, de, fr, es and ru |
| `data/processed/gcbs_results.json` | Survey analysis output, used by the psychology section and the quiz |
| `data/raw/gcbs/` | Open survey data: Generic Conspiracist Beliefs Scale, openpsychometrics.org, 2016 |
| `data/raw/wikimedia_cache/` | Cached API responses, so re-runs don't hit Wikimedia again (not committed to git) |
| `scripts/` | Download and analysis scripts. Run them from a folder that contains the data files they expect. |
| `research/` | Study scripts, results and the write-up |
| `scripts/check_links.py` | Checks every source link of the added cases |
| `site/template.html` | Page design and code. The build injects the data. |

## Data sources

- **Page views:** Wikimedia REST pageviews API. Only human readers are counted (`agent=user`). Wikimedia rate-limits unauthenticated clients, so the scripts pause between requests and cache every response.
- **Survey:** Brotherton, French & Pickering (2013), GCBS. 2,495 raw responses; 1,827 remain after dropping anyone who skipped an item, ticked a made-up vocabulary word as known, or gave an impossible age.
- **Polls and evidence:** linked individually on each case.

## Limits

- A page view shows curiosity, not belief.
- Totals are lower bounds, because visits through redirects other than former titles are not counted.
- The survey is a self-selected online sample, so it shows how beliefs relate to each other, not how common they are in any country.
- Verdicts summarize the public record as of December 2026. One exception: 9/11 inside job is labelled "Unresolved" by the owner's choice; `study_verdict` in its case data keeps it as "no evidence" in the studies.
- The list is hand-picked, so counts by verdict or decade describe this list, not conspiracy theories in general.

## Licence

The code is under the MIT licence. Wikipedia text in `data/raw/` is under CC BY-SA 4.0. The survey data comes from openpsychometrics.org.
