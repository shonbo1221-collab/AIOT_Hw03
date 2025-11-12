## 1. Implementation
- [ ] 1.1 Create `openspec/changes/add-rest-api-predictions/specs/serving/spec.md` with ADDED requirements
- [ ] 1.2 Add `src/serving/api.py` implementing a minimal FastAPI endpoint (optional; behind a feature flag)
- [ ] 1.3 Add tests `tests/test_serving_api.py` mocking model serialization and endpoint responses
- [ ] 1.4 Add an example client `examples/predict_client.py`

## 2. Validation
- [ ] 2.1 Run `openspec validate add-rest-api-predictions --strict`
- [ ] 2.2 Run tests and linters

## 3. Docs
- [ ] 3.1 Update `README.md` with example usage for local serving
