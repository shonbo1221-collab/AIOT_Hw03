# Project Context

## Purpose
This repository contains materials, code, and specs for an SMS spam classification project used in the AIoT course homework (Hw03). The primary goal is to build, evaluate, and (optionally) serve lightweight machine learning models that detect spam SMS messages, plus provide reproducible experiments and clear specifications for changes.

## Tech Stack
- Language: Python 3.8+ (project targets 3.9+)
- Data tooling: pandas, numpy
- ML: scikit-learn (baseline models), joblib for model serialization
- Experimentation / notebooks: Jupyter / JupyterLab
- Testing: pytest
- Linting & formatting: black, isort, flake8 (or ruff)
- Optional: FastAPI (for model serving) and uvicorn for the REST prediction API

Notes: The `datasets/` folder contains `sms_spam_no_header.csv` which is the main dataset for experiments.

## Project Conventions

### Code Style
- Use Black for formatting (line length 88 by default). Run `black .` before commits.
- Use type hints for public functions. Keep functions small and focused.
- Import ordering by `isort` and static checks by `flake8` or `ruff`.

### Architecture Patterns
- Repo layout:
	- `data/` (optional scripts for dataset manipulation)
	- `notebooks/` for experiments and exploratory work
	- `src/` for production-ready modules (data loading, preprocessing, model, utils)
	- `models/` for serialized artifacts (git-ignored)
	- `tests/` for unit and small integration tests
- Keep training code separate from serving code. Model training is deterministic where possible (seeded).

### Testing Strategy
- Unit tests for core transformations and helpers in `tests/` using `pytest`.
- Small integration tests to ensure training pipeline runs on a tiny sample dataset.
- Model behavior tests: smoke check that model predictions are in expected shape/range for known inputs.

### Git Workflow
- Branching: feature branches named `feature/<short-desc>` or `change/<change-id>` for OpenSpec changes.
- Commits: Use short, clear commit messages. Prefer conventional-style messages (prefix with `feat:`, `fix:`, `chore:`) but keep them human readable.
- Pull requests: Link PR to OpenSpec change by referencing `openspec/changes/<change-id>` when relevant.

## Domain Context
- Dataset: SMS messages where the target is `spam` vs `ham` (non-spam). Preprocessing often includes tokenization, lowercasing, basic normalization, and TF-IDF or CountVectorizer features.
- Typical model choices: logistic regression, Naive Bayes, or small ensembles. The goal is high precision for spam while keeping recall reasonable.
- Privacy: message data may contain sensitive text. Do not commit raw personal data to VCS; prefer anonymized/synthetic examples in tests.

## Important Constraints
- Small dataset size: expect modest model complexity; avoid very large models.
- Reproducibility: experiments should be runnable locally without cloud resources.
- No external paid services required for core work.

## External Dependencies
- `pandas`, `numpy`, `scikit-learn`, `joblib`, `pytest`, `black`, `isort`, `flake8`/`ruff`.
- Optional: `fastapi`, `uvicorn` for serving; add them only when implementing serving feature.

## Contribution Guidelines (brief)
- Before implementing a non-trivial change, create an OpenSpec proposal under `openspec/changes/`.
- For code changes, open a feature branch and a PR. Link the PR to the corresponding OpenSpec change directory.
- Run tests and linter locally before submitting a PR.

## Quick Commands
- Run tests: `pytest -q`
- Format: `black .`
- Lint: `flake8 src tests` (or `ruff check src tests`)
