# Change: Add REST prediction API for SMS spam model

## Why
We want a small, well-documented way to serve model predictions locally for testing and demo purposes. This enables reproducible manual evaluations, quick integration tests, and a simple demo interface for course deliverables.

## What Changes
- Add a `serving` capability specifying a REST prediction API that accepts a message and returns a spam probability and label.
- Add a lightweight FastAPI-based implementation (optional) behind a feature flag.
- Add tests and a simple example client for calling the endpoint.

**BREAKING**: None. This is an additive feature.

## Impact
- Affected specs: `serving` (new capability)
- Affected code: new module under `src/serving/` (e.g. `src/serving/api.py`), optional dependency `fastapi`, `uvicorn` for local runs
- Tests: new tests under `tests/` that mock the model and exercise the endpoint

## Rollout / Migration
1. Add the OpenSpec proposal and spec delta (this change).
2. Implement the API behind an opt-in dependency (do not add `fastapi` to base requirements until approved).
3. Validate with `openspec validate add-rest-api-predictions --strict` and create PR linking this change.
4. After review, merge and optionally add `fastapi` to project requirements.
