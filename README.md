# ScoreWitness
Give an AI a sealed exam on your own cases before you buy it. Research prototype.

- `app/` the web page. The verdict compares a 95% range with a pass mark fixed first: exact (Clopper-Pearson) for accuracy, and the wider of bootstrap and Hanley-McNeil for AUC. If a `person` column shows repeated people, the range is widened. A small logistic model trained in the browser looks for differences between the seller's and buyer's cases; it does not affect the verdict.
- **Smart exam (`smart` in `app/engine.js`):** the buyer checks randomly ordered cases one at a time and stops when a betting test reaches 40 to 1. Known method, not ours: Waudby-Smith and Ramdas, *Estimating means of bounded random variables by betting*. Close recent work on language models: Hsu and Shekhar, 2026 (arXiv 2607.17409).
  - Guarantee: at most 2.5% chance of a wrong pass, or of a wrong fail, for the locked set of cases, if the human answers are right. It says nothing about future cases unless the set represents them. Accuracy only.
  - Checks: every order of a 14-case exam, worst error 1.10% (`node tests/smart_exact.js`). In 24 settings at the edge of the pass mark, 10,000 runs each, the worst wrong-verdict rate was 2.32% (`node tests/smart_sim.js`).
  - On the comment filter it stopped after a median of 147 of 860 tweets (90% of runs within 255).
  - Cost: against a fixed exam planned with the true gap already known, it needs about the same number of cases when the AI fails and up to 60% more when it passes. Its benefit is that the buyer does not need to know the gap first.
  - Wrong human answers matter: for an AI that is right 93% of the time and a 90% pass mark, 2% mistakes failed it in 4% of runs, and 5% mistakes in 80%.
  - Tried and rejected: letting a learned model choose the next case. Median 158 against 168 on one set, 79 against 75 on another.
- `ml/make_demo.py` trains the demo model and writes `app/demo.json`; `ml/bundle.py` makes a one-file copy.
- **Published AI exam:** `alt-profanity-check` 1.9.1 repeats a claimed 95.0% test accuracy. On all 860 OLID test tweets it scored 82.3% (95% range 79.6% to 84.8%), below a pass mark of 90% fixed first in `tests/published_exam_plan.txt`. On the 13,240 OLID training tweets it scored 76.5%. Always answering "not offensive" scores 72.1% on the test set. OLID uses a wider meaning of offensive, and people disagree on labels, so this shows a poor fit to these cases, not that the original claim was false. Rebuild with `ml/make_published.py`.
- **Error rates at the pass mark (`node tests/coverage.js`):** an earlier version used the bootstrap alone and wrongly passed borderline AIs far too often on small exams (up to 82% with 20 cases and a 99% mark). With the present rule the highest rate in 19 settings of 1,000 runs was 2.6%, against a 2.5% limit, which is within chance variation. The price is more "cannot tell" results.
- **Weak-spot finder:** learns rules on half the cases and confirms them on the other half. In simulations (`node tests/weak.js`) it gave false alarms 4 to 5% of the time and found a planted weak spot (35% wrong against 10%) in 82% of runs with 303 cases and 99% with 606.
- `node tests/test.js` runs the checks and simulations (about 40 seconds).

**Limits:** public data only; no real buyers yet. The verdict covers only the cases tested. Finding the same person needs a matching `person` code in both files; without it only exact copies are found. The difference-finder threshold was raised after a first run gave 12 false alarms in 200; a later run gave 2 in 100 on the same hospital's data.

**Data:** UCI Heart Disease (Janosi, Steinbrunn, Pfisterer, Detrano). OLID / OffensEval 2019 (Zampieri et al.); tweets are not included.
