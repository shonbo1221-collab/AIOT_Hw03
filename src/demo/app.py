import os
from pathlib import Path

import joblib
import json
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn import metrics

# Make this module standalone: implement content model helpers that load the
# persisted joblib artifact directly from `models/` so `app.py` does not depend
# on `src.models.*` internal imports at runtime.
def load_content_model_local():
    if not CONTENT_MODEL_PATH.exists():
        return None
    try:
        return joblib.load(CONTENT_MODEL_PATH)
    except Exception:
        return None


def predict_content_local(message: str):
    data = load_content_model_local()
    if data is None:
        raise FileNotFoundError("Content model not found. Train via notebook to produce content_model.joblib")
    vect = data.get("vectorizer")
    clf = data.get("clf")
    X = vect.transform([message])
    proba = float(clf.predict_proba(X)[0, 1])
    label = "spam" if proba >= 0.5 else "ham"
    return {"probability": proba, "label": label}


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "datasets" / "sms_spam_no_header.csv"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)
MODEL_PATH = MODEL_DIR / "spam_model.joblib"
METRICS_PATH = MODEL_DIR / "metrics.json"
CONTENT_MODEL_PATH = MODEL_DIR / "content_model.joblib"
CONTENT_METRICS_PATH = MODEL_DIR / "content_metrics.json"


@st.cache_data
def load_data(nrows=None):
    # file has no header, columns are: label, message
    df = pd.read_csv(DATA_PATH, header=None, names=["label", "message"], nrows=nrows)
    df["label"] = df["label"].str.strip().str.lower()
    return df


def load_model():
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)


def load_metrics():
    if not METRICS_PATH.exists():
        return None
    with open(METRICS_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def predict_message(message: str):
    data = load_model()
    if data is None:
        raise FileNotFoundError("Model not trained. Run the training notebook to create model artifact.")
    vect = data["vectorizer"]
    clf = data["clf"]
    X = vect.transform([message])
    proba = float(clf.predict_proba(X)[0, 1])
    label = "spam" if proba >= 0.5 else "ham"
    return {"probability": proba, "label": label}


def main():
    st.title("SMS Spam Classifier — Training & Demo")

    st.markdown("This demo trains a simple Logistic Regression model on the included SMS dataset and provides a demo prediction UI.")

    with st.expander("Dataset preview"):
        df = load_data(nrows=2000)
        st.write(df.head())
        st.write(f"Total rows (preview): {len(df)}")

    # Streamlit will NOT run training. Training should be run separately (see `notebooks/train_and_record.ipynb`).
    st.info("This demo only performs inference and displays previously recorded training metrics. Use the training notebook to produce `models/spam_model.joblib` and `models/metrics.json`.")

    col1, col2 = st.columns(2)
    with col1:
        metrics_data = load_metrics()
        if metrics_data:
            st.subheader("Recorded training metrics")
            st.json(metrics_data)
        else:
            st.warning("No recorded training metrics found in models/metrics.json.")

    # Content model metrics
    content_metrics = None
    content_model = load_content_model_local()
    if (ROOT / "models" / "content_metrics.json").exists():
        try:
            with open(ROOT / "models" / "content_metrics.json", "r", encoding="utf-8") as fh:
                content_metrics = json.load(fh)
        except Exception:
            content_metrics = None

    if content_metrics:
        st.subheader("Content model metrics")
        st.json(content_metrics)
    elif content_model:
        st.info("Content model found but no metrics file present.")
    else:
        st.warning("No content model found. Use the content training notebook to create content model artifacts.")

    # Sidebar: content model config exporter
    with st.sidebar.expander("Content model settings"):
        st.write("Adjust content sub-model training parameters and export a JSON config for Colab.")
        ngram_min = st.number_input("ngram_min", min_value=1, max_value=3, value=1)
        ngram_max = st.number_input("ngram_max", min_value=1, max_value=4, value=2)
        max_features = st.number_input("max_features", min_value=100, max_value=20000, value=2000, step=100)
        stop_words = st.selectbox("stop_words", options=["english", "none"], index=0)
        max_iter = st.number_input("max_iter", min_value=100, max_value=5000, value=1000, step=100)

        if stop_words == "none":
            stop_words_value = None
        else:
            stop_words_value = stop_words

        if st.button("Export content training config"):
            cfg = {
                "ngram_min": int(ngram_min),
                "ngram_max": int(ngram_max),
                "max_features": int(max_features),
                "stop_words": stop_words_value,
                "max_iter": int(max_iter),
            }
            cfg_dir = ROOT / "configs"
            cfg_dir.mkdir(parents=True, exist_ok=True)
            cfg_path = cfg_dir / "content_train_config.json"
            with open(cfg_path, "w", encoding="utf-8") as fh:
                json.dump(cfg, fh, indent=2)
            st.success(f"Exported config to {cfg_path}")

    with col2:
        if MODEL_PATH.exists():
            st.success(f"Model found: {MODEL_PATH}")
        else:
            st.warning("No trained model found. Run the training notebook in Colab or locally to generate model artifacts.")

    st.markdown("---")
    st.header("Live demo")
    message = st.text_area("Enter an SMS message for prediction", value="Free entry in 2 a wkly comp to win")
    if st.button("Predict"):
        try:
            res = predict_message(message)
            st.write("Probability spam:", res["probability"])
            st.write("Label:", res["label"])
        except FileNotFoundError as e:
            st.error(str(e))


if __name__ == "__main__":
    main()
