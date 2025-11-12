## Context
We want a minimal local demo that requires no external services. The dataset is small and training time is short with a simple linear model.

## Goals
- Fast developer feedback loop
- Minimal dependencies
- Reproducible results locally

## Decisions
- Model: Logistic Regression with CountVectorizer (ngrams 1-2) — simple, fast, interpretable.
- Persistence: use `joblib` to dump a dict {"vectorizer", "clf"} to `models/spam_model.joblib`.
- UI: Streamlit app at `src/demo/app.py` to both run training and provide demo predictions.

## Risks / Trade-offs
- Streamlit adds a UI dependency; keep it optional and only include in env when demo is desired.
- Training in the UI can be slow on very large datasets; acceptable here due to small dataset.
