## ADDED Requirements

### Requirement: Training pipeline and serialized model artifact
The system SHALL provide a training pipeline that can be executed locally to produce a serialized model artifact suitable for predictions.

#### Scenario: Successful training
- **WHEN** the training pipeline is executed with the provided dataset
- **THEN** it completes successfully and writes a model artifact to `models/spam_model.joblib` and reports basic metrics (accuracy, precision, recall, ROC AUC).

#### Scenario: Training smoke run
- **WHEN** a smoke training run is executed on a small subset of the dataset (for CI/local validation)
- **THEN** it runs to completion within reasonable time and produces a model artifact for testing purposes.

### Requirement: Streamlit demo
The system SHALL provide a Streamlit-based demo that can train the model locally, show the training metrics, and accept a single message for prediction returning `{ "probability": <0-1>, "label": "spam"|"ham" }`.

#### Scenario: Demo prediction
- **WHEN** a user inputs a message in the demo UI and requests prediction
- **THEN** the UI displays probability and label using the most recently saved model artifact
