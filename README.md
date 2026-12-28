# ScoreWitness
Give an AI a sealed exam on your own cases before you buy it. Research prototype.

- `app/` the web page. The verdict is a 95% bootstrap interval against a pass mark fixed first. A small logistic model trained in the browser looks for differences between the seller's and buyer's cases; it does not affect the verdict.
- `ml/make_demo.py` trains the demo model and writes `app/demo.json`; `ml/bundle.py` makes a one-file copy.
- **Published AI exam:** `alt-profanity-check` 1.9.1 repeats a claimed 95.0% test accuracy. On all 860 OLID test tweets it scored 82.3% (95% range 79.8% to 84.9%), below a pass mark of 90% fixed first in `tests/published_exam_plan.txt`. On the 13,240 OLID training tweets it scored 76.5%. Always answering "not offensive" scores 72.1% on the test set. OLID uses a wider meaning of offensive, and people disagree on labels, so this shows a poor fit to these cases, not that the original claim was false. Rebuild with `ml/make_published.py`.
- **Weak-spot finder:** learns rules on half the cases and confirms them on the other half. In simulations (`node tests/weak.js`) it gave false alarms 4 to 5% of the time and found a planted weak spot (35% wrong against 10%) in 82% of runs with 303 cases and 99% with 606.
- `node tests/test.js` runs the checks and simulations (about 40 seconds).

**Limits:** public data only; no real buyers yet. The verdict covers only the cases tested. Finding the same person needs a matching `person` code in both files; without it only exact copies are found. The difference-finder threshold was raised after a first run gave 12 false alarms in 200; a later run gave 2 in 100 on the same hospital's data.

**Data:** UCI Heart Disease (Janosi, Steinbrunn, Pfisterer, Detrano). OLID / OffensEval 2019 (Zampieri et al.); tweets are not included.
