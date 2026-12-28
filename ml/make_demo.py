"""Train the demo model on one hospital and write three sealed exams for others.
Data: UCI Heart Disease (Janosi, Steinbrunn, Pfisterer, Detrano 1988). Usage: python ml/make_demo.py DIR_WITH_processed.*.data"""
import json, sys, numpy as np, pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
C = "age sex cp trestbps chol fbs restecg thalach exang oldpeak slope ca thal num".split(); F = C[:10]
NICE = dict(zip(F, ["age", "male", "chest_pain_type", "resting_blood_pressure", "cholesterol", "high_fasting_sugar", "resting_ecg_code", "max_heart_rate", "exercise_angina", "st_depression"]))
def load(s):
    d = pd.read_csv(f"{sys.argv[1]}/processed.{s}.data", header=None, names=C, na_values=["?", "-9", "-9.0"]).apply(pd.to_numeric, errors="coerce")
    d = d[d.num.notna()]; d[["chol", "trestbps"]] = d[["chol", "trestbps"]].replace(0, np.nan); return d[F], (d.num > 0).astype(int).values
X, y = load("cleveland"); m = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), LogisticRegression(max_iter=1000))
claim = cross_val_score(m, X, y, cv=RepeatedStratifiedKFold(n_splits=10, n_repeats=10, random_state=0), scoring="roc_auc").mean(); m.fit(X, y)
rows = lambda d: [[None if pd.isna(v) else round(float(v), 2) for v in r] for r in d.values]
out = {"claim": round(claim, 3), "columns": [NICE[f] for f in F], "seller": rows(X), "exams": {}}
for k, n in (("hungarian", "Budapest, Hungary"), ("va", "Long Beach VA, USA"), ("switzerland", "Zurich and Basel, Switzerland")):
    Z, t = load(k); out["exams"][k] = {"name": n, "rows": rows(Z), "answers": t.tolist(), "scores": np.round(m.predict_proba(Z)[:, 1], 4).tolist()}
json.dump(out, open("app/demo.json", "w"), separators=(",", ":")); print("claim", out["claim"], {k: len(v["answers"]) for k, v in out["exams"].items()})
