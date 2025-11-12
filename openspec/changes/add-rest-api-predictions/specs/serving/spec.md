## ADDED Requirements

### Requirement: REST prediction API for SMS spam model
The system SHALL expose a REST endpoint that accepts a single SMS message and returns a JSON payload containing at least a spam probability score and a binary label (`spam`/`ham`).

#### Scenario: Successful prediction
- **WHEN** a client POSTs valid JSON `{ "message": "Free entry to win" }` to the prediction endpoint
- **THEN** the server responds with HTTP 200 and JSON containing `{ "probability": <0.0-1.0>, "label": "spam" | "ham" }`

#### Scenario: Missing message field
- **WHEN** a client POSTs JSON without the `message` field
- **THEN** the server responds with HTTP 400 and a helpful error message

#### Scenario: Model not loaded
- **WHEN** the server is started without a serialized model available
- **THEN** the server responds with HTTP 503 for prediction attempts and returns an informative message describing how to load a model
