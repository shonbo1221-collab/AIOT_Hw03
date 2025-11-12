# Change: Add SMS content sub-model and Streamlit configuration UI

## Why
Certain spam signals are content-specific (URLs, phone numbers, currency symbols, short token patterns). Adding a content-focused sub-model provides a lightweight complementary signal to the existing text model and helps explore ensemble opportunities. Streamlit should provide a configuration UI that reviewers can use to tweak training parameters and export a JSON config for Colab/Notebook training.

## What Changes
- Add a new `content` sub-model with its own training pipeline producing `models/content_model.joblib` and `models/content_metrics.json`.
- Add Streamlit UI controls to configure content-model training parameters and export a JSON config file (no training in Streamlit).
- Provide a Colab-friendly notebook `notebooks/train_content_model.ipynb` that consumes the exported config and trains the content sub-model.

**BREAKING**: None. Additive feature only.

## Impact
- Affected specs: `training` (new sub-capability: content-model)
- Affected code: new module `src/models/content_model.py`, updated `src/demo/app.py`, new notebook `notebooks/train_content_model.ipynb`
- Tests: smoke test to train content model on a small subset and verify artifacts exist

## Rollout / Migration
1. Validate proposal and spec deltas. 2. Use Streamlit UI to generate config JSON or modify config manually for notebook runs. 3. Train in Colab or locally with the notebook to create `models/content_model.joblib` and `models/content_metrics.json`.
