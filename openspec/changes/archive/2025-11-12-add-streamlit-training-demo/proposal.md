# Change: Add Streamlit training & demo UI (ARCHIVED)

This archive contains the proposal original for `add-streamlit-training-demo`. The change has been archived on 2025-11-12.

--- Original proposal below ---

# Change: Add Streamlit training & demo UI

## Why
Course deliverables and maintainers benefit from a single-click local demo that trains the model, shows metrics, and lets reviewers try predictions interactively. Streamlit provides a minimal way to produce a reproducible visual demo without adding heavy infrastructure.

## What Changes
- Add a training pipeline entry point and specification for saving a serialized model artifact.
- Add a lightweight Streamlit demo application at `src/demo/app.py` that can train on the included dataset, display metrics, and provide an input box for live predictions.
- Provide a conda `environment-company.yml` (env name: `Company`) and a `requirements.txt` for convenience.
- Add OpenSpec spec delta for `training` capability.

Note: The Streamlit app will NOT run training. Training will be provided as a Colab-compatible Jupyter notebook (`notebooks/train_and_record.ipynb`) that trains the model, writes the serialized model to `models/spam_model.joblib`, and saves training metrics to `models/metrics.json`. Streamlit will load those artifacts for inference and display metrics.

**BREAKING**: None. Additive feature only.

## Impact
- Affected specs: `training` (new capability)
- Affected code: `src/demo/app.py`, `environment-company.yml`, `requirements.txt`, `models/` (artifact output)
- Tests: add a small smoke test to verify training runs on a tiny subset

## Rollout / Migration
1. Validate the proposal and spec delta with `openspec validate add-streamlit-training-demo --strict`.
2. Implement code and local env files (done in change files).
3. Run local tests and demo in `Company` conda environment.
4. Merge after review; consider adding Streamlit to base requirements only after approval.
