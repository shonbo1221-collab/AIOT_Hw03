import json
from pathlib import Path
from typing import Dict, Any, Tuple

import joblib
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn import metrics


ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)
CONTENT_MODEL_PATH = MODEL_DIR / "content_model.joblib"
CONTENT_METRICS_PATH = MODEL_DIR / "content_metrics.json"


def _default_params() -> Dict[str, Any]:
    return {
        "ngram_min": 1,
        "ngram_max": 2,
        "max_features": 2000,
        "stop_words": "english",
        "max_iter": 1000,
    }


def train_content_model(df: pd.DataFrame, params: Dict[str, Any] = None) -> Tuple[Dict[str, Any], Dict[str, float]]:
    """Train a content-focused logistic regression model.

    Args:
        df: DataFrame with columns ['label', 'message'] where label is 'spam'/'ham'.
        params: dict of training params. If None, defaults are used.

    Returns:
        tuple(config_used, metrics_report)
    """
    if params is None:
        params = _default_params()

    cfg = _default_params()
    cfg.update(params)

    X = df["message"].astype(str)
    y = (df["label"].str.strip().str.lower() == "spam").astype(int)

    # vectorizer focusing on content patterns (ngrams)
    vect = CountVectorizer(
        lowercase=True,
        stop_words=cfg.get("stop_words"),
        ngram_range=(int(cfg.get("ngram_min", 1)), int(cfg.get("ngram_max", 2))),
        max_features=int(cfg.get("max_features", 2000)),
        token_pattern=r"(?u)\b\w+\b",
    )

    X_vec = vect.fit_transform(X)

    clf = LogisticRegression(max_iter=int(cfg.get("max_iter", 1000)))
    clf.fit(X_vec, y)

    ypred = clf.predict(X_vec)
    yproba = clf.predict_proba(X_vec)[:, 1]

    metrics_report = {
        "accuracy": float(metrics.accuracy_score(y, ypred)),
        "precision": float(metrics.precision_score(y, ypred, zero_division=0)),
        "recall": float(metrics.recall_score(y, ypred, zero_division=0)),
        "roc_auc": float(metrics.roc_auc_score(y, yproba)),
    }

    # persist both vectorizer and classifier together
    joblib.dump({"vectorizer": vect, "clf": clf}, CONTENT_MODEL_PATH)
    with open(CONTENT_METRICS_PATH, "w", encoding="utf-8") as fh:
        json.dump(metrics_report, fh, indent=2)

    return cfg, metrics_report


def load_content_model():
    if not CONTENT_MODEL_PATH.exists():
        return None
    return joblib.load(CONTENT_MODEL_PATH)


def predict_content(message: str) -> Dict[str, Any]:
    data = load_content_model()
    if data is None:
        raise FileNotFoundError("Content model not found. Train via notebook to produce content_model.joblib")
    vect = data["vectorizer"]
    clf = data["clf"]
    X = vect.transform([message])
    proba = float(clf.predict_proba(X)[0, 1])
    label = "spam" if proba >= 0.5 else "ham"
    return {"probability": proba, "label": label}
