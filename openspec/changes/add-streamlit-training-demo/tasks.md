## 1. Implementation
- [ ] 1.1 Add conda env file `environment-company.yml` and `requirements.txt` for local dev using env name `Company`.
- [ ] 1.2 Add `src/demo/app.py` — Streamlit app that can train & demo predictions.
- [ ] 1.3 Add a small training utility function so `src/demo/app.py` can train and persist the model to `models/spam_model.joblib`.
- [ ] 1.4 Add tests: `tests/test_training_smoke.py` that runs training on a small slice and asserts model file is created.

- [ ] 1.2 Add `src/demo/app.py` — Streamlit app for inference and display of recorded training metrics (not for running training).
- [ ] 1.3 Create Colab-friendly Jupyter notebook `notebooks/train_and_record.ipynb` that trains the model, writes `models/spam_model.joblib`, and saves `models/metrics.json`.
- [ ] 1.4 Add tests: `tests/test_training_smoke.py` that runs the notebook logic (or a small helper) on a small slice and asserts model file is created.

## 2. Validation
- [ ] 2.1 Run `openspec validate add-streamlit-training-demo --strict`
- [ ] 2.2 Run `pytest -q` locally in the `Company` env

## 3. Docs
- [ ] 3.1 Update `README.md` with instructions: create conda env, run Streamlit demo (`streamlit run src/demo/app.py`).
