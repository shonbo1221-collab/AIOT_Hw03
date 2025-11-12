## ADDED Requirements

### Requirement: Content sub-model for SMS spam detection
The system SHALL provide a content-focused sub-model that analyses SMS message content for signals such as URLs, phone numbers, currency symbols, and n-gram patterns, producing a binary spam probability.

#### Scenario: Train content sub-model
- **WHEN** the content-training notebook is executed with valid config parameters
- **THEN** it trains a model, writes `models/content_model.joblib`, and writes `models/content_metrics.json` containing at least `accuracy`, `precision`, `recall`, and `roc_auc`.

#### Scenario: Streamlit export config
- **WHEN** a reviewer uses the Streamlit UI to set content-model parameters and clicks Export
- **THEN** the UI writes a config JSON to `configs/content_train_config.json` which can be consumed by the content training notebook.
