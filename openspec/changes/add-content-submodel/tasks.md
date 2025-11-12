## 1. Implementation
- [ ] 1.1 Create `src/models/content_model.py` with `train`, `save`, `load`, and `predict` helpers. Persist model as `models/content_model.joblib` and metrics as `models/content_metrics.json`.
- [ ] 1.2 Update the Streamlit demo at `src/demo/app.py` to add a "Content model" section in the sidebar with adjustable params (ngram_range, max_features, classifier max_iter) and a button to export a JSON config to `configs/content_train_config.json`.
 - [x] 1.2 Update the Streamlit demo at `src/demo/app.py` to add a "Content model" section in the sidebar with adjustable params (ngram_range, max_features, classifier max_iter) and a button to export a JSON config to `configs/content_train_config.json`.
- [ ] 1.3 Add `notebooks/train_content_model.ipynb` (Colab-ready) that reads `configs/content_train_config.json` (if present), trains the content model, and writes artifacts to `models/`.

Note: 1.2 is implemented as exporting a config and showing content metrics in the UI; the exporter writes to `configs/content_train_config.json`.
- [ ] 1.4 Add tests `tests/test_content_model_smoke.py` to run training on a tiny slice and assert model + metrics are produced.

## 2. Validation
- [ ] 2.1 Run `openspec validate add-content-submodel --strict`.
- [ ] 2.2 Run tests locally in `Company` env.

## 3. Docs
- [ ] 3.1 Update `README.md` with content model training instructions and how to use the Streamlit config exporter.
