# ScoreWitness
Give an AI a sealed exam on your own cases before you buy it. Research prototype.

- `app/` the web page. The verdict is a 95% bootstrap interval against a pass mark fixed first. A small logistic model trained in the browser looks for differences between the seller's and buyer's cases; it does not affect the verdict.
- `ml/make_demo.py` trains the demo model and writes `app/demo.json`; `ml/bundle.py` makes a one-file copy.
- `node tests/test.js` runs the checks and simulations (about 40 seconds).

**Limits:** public data and a model we trained ourselves; no real buyers yet. The verdict covers only the cases tested. Finding the same person needs a matching `person` code in both files; without it only exact copies are found. The difference-finder threshold was raised after a first run gave 12 false alarms in 200; a later run gave 2 in 100 on the same hospital's data.

**Data:** UCI Heart Disease (Janosi, Steinbrunn, Pfisterer, Detrano).
