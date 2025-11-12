## AIoT HW03 — SMS Spam Classification (CRISP-DM)

This repository contains the code, data, notebooks, and a Streamlit demo for a lightweight SMS spam classification project created for the AIoT course (Hw03). The project follows the CRISP-DM process; below are concise sections describing each phase and how to run the demo.

Demo (Streamlit): https://aiothw03-6p6l9ebdlzqbjbjvaj9r8k.streamlit.app/

## 1) Business Understanding

- Objective: build an interpretable, reproducible SMS spam detector that can be trained locally or in Colab and demonstrated via a lightweight Streamlit UI.
- Success criteria: produce a model artifact and basic metrics (accuracy, precision, recall, ROC AUC); provide an interactive demo for reviewers to try predictions.

## 2) Data Understanding

- Primary dataset: `datasets/sms_spam_no_header.csv` (label, message). Labels are `ham` (not spam) and `spam`.
- Typical issues: noisy text, URLs, phone numbers, currency symbols, and inconsistent capitalization/encoding.

## 3) Data Preparation

- Preprocessing performed in notebooks:
  - normalize text (lowercase, trim)
  - remove or preserve stop words per model config
  - feature extraction using TF-IDF or CountVectorizer (n-grams)
- Notebooks: `notebooks/train_and_record.ipynb` (main + content model) and `notebooks/train_content_model.ipynb` (content-only training). Use the Streamlit UI to export training configs to `configs/content_train_config.json` for content-model training.

## 4) Modeling

- Main model: TF-IDF (or Count) + Logistic Regression (baseline). Saved as `models/spam_model.joblib` with vectorizer + classifier.
- Content sub-model: CountVectorizer tuned for content signals (URLs, phone numbers, token patterns) + Logistic Regression. Saved as `models/content_model.joblib` with metrics in `models/content_metrics.json`.

## 5) Evaluation

- Notebooks compute and persist standard metrics: accuracy, precision, recall, ROC AUC into `models/metrics.json` and `models/content_metrics.json`.
- Use the notebooks to inspect confusion matrices and examples before concluding a model is acceptable.

## 6) Deployment

- Streamlit demo (`src/demo/app.py`) is inference-only and reads artifacts from `models/`:
  - `models/spam_model.joblib` (+ `models/metrics.json`)
  - `models/content_model.joblib` (+ `models/content_metrics.json`)
- To deploy the demo (local):

```powershell
conda env create -f environment-company.yml
conda activate Company
pip install -r requirements.txt
streamlit run src/demo/app.py
```

- To train models (recommended in Colab):
  1. Open `notebooks/train_and_record.ipynb` or `notebooks/train_content_model.ipynb` in Colab.
  2. If you used the Streamlit exporter, upload `configs/content_train_config.json` to the Colab session or place it in the repo before running.
  3. Run cells to produce `models/*.joblib` and `models/*_metrics.json`.

## Quick file map
- `datasets/` — source CSV dataset (sms spam)
- `notebooks/` — Colab-friendly notebooks for training and recording metrics
- `src/demo/app.py` — Streamlit inference UI and config exporter
- `src/models/` — (optional) model code; Streamlit app is standalone and does not depend on this package at runtime
- `models/` — generated artifacts (joblib + metrics JSON)
- `configs/` — training config JSON exported from Streamlit
- `openspec/` — project specs and change proposals

## Contribution

- Before making major changes, create an OpenSpec proposal under `openspec/changes/` (see `openspec/AGENTS.md` and existing proposals for examples).
- Run tests and format code before submitting PR:

```powershell
pytest -q
black .
ruff check src tests
```

## License & Notes

- This is a course project. Verify any licensing requirements before reusing external data or models.

---
Note: I created `README.md` (assumption: you intended standard README filename). If you explicitly want `READMD.md` I can add that as well.
