"""Sealed exam on a published filter. Plan fixed first: tests/published_exam_plan.txt
Needs: pip install alt-profanity-check==1.9.1 pandas. Usage: python ml/make_published.py OLID_DIR
Writes answers and scores only. Tweets are not included in this repository."""
import csv, json, sys, numpy as np, pandas as pd
from profanity_check import predict_prob
d = pd.read_csv(sys.argv[1] + "/testset-levela.tsv", sep="\t", quoting=csv.QUOTE_NONE).merge(pd.read_csv(sys.argv[1] + "/labels-levela.csv"), on="id")
y = (d.label == "OFF").astype(int); p = np.round(predict_prob(d.tweet.tolist()), 4)
json.dump({"name": "Comment filter, 95% claimed", "claim": .95, "metric": "accuracy", "answers": y.tolist(), "scores": p.tolist()}, open("app/published.json", "w"), separators=(",", ":"))
print(len(y), "cases, accuracy", round(((p >= .5) == y).mean(), 4))
