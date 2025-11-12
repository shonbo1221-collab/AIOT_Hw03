import os
from pathlib import Path

import pandas as pd

from src.models.content_model import train_content_model, CONTENT_MODEL_PATH, CONTENT_METRICS_PATH


def test_train_content_model_smoke(tmp_path):
    # small sample
    data = [
        ["ham", "I'm going to the store"],
        ["spam", "Win money now! Call 0900"] ,
        ["ham", "See you later"],
        ["spam", "Free entry to win cash!"],
    ]
    df = pd.DataFrame(data, columns=["label", "message"])

    # ensure output dir is present
    model_dir = Path("models")
    model_dir.mkdir(exist_ok=True)

    cfg, metrics = train_content_model(df)

    assert CONTENT_MODEL_PATH.exists()
    assert CONTENT_METRICS_PATH.exists()
    assert "accuracy" in metrics
